from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path
from statistics import pstdev
from typing import Any


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Evaluate tiny per-target calibration by selecting the best policy "
            "from a candidate pool using a small calibration split."
        )
    )
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for summary outputs. Defaults to the input file parent.",
    )
    parser.add_argument(
        "--calibration-sizes",
        default="4,8,16,32",
        help="Comma-separated calibration set sizes per environment.",
    )
    parser.add_argument(
        "--seeds",
        default="0,1,2",
        help="Comma-separated RNG seeds for calibration split repetition.",
    )
    parser.add_argument(
        "--policies",
        default="",
        help="Optional comma-separated policy allowlist. Defaults to all policies in the file.",
    )
    parser.add_argument(
        "--title",
        default="Target Calibration Report",
        help="Report title.",
    )
    return parser.parse_args()


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            raw = line.strip()
            if not raw:
                continue
            rows.append(json.loads(raw))
    return rows


def _mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return float(sum(values) / len(values))


def _std(values: list[float]) -> float:
    if len(values) <= 1:
        return 0.0
    return float(pstdev(values))


def _policy_sort_key(item: tuple[str, dict[str, float]]) -> tuple[float, float, float, str]:
    name, metrics = item
    return (
        -metrics["mean_utility"],
        metrics["mean_regret"],
        -metrics["oracle_match_rate"],
        name,
    )


def _score_rows(rows: list[dict[str, Any]]) -> dict[str, float]:
    return {
        "mean_utility": _mean([float(row["utility"]) for row in rows]),
        "mean_regret": _mean([float(row["regret"]) for row in rows]),
        "mean_accuracy": _mean([float(row["accuracy"]) for row in rows]),
        "mean_cost": _mean([float(row["cost"]) for row in rows]),
        "oracle_match_rate": _mean([1.0 if row["oracle_match"] else 0.0 for row in rows]),
        "fallback_rate": _mean([1.0 if row["fallback"] else 0.0 for row in rows]),
        "count": float(len(rows)),
    }


def _weighted_average(metrics_list: list[dict[str, float]]) -> dict[str, float]:
    total = sum(item["count"] for item in metrics_list)
    if total <= 0:
        return {
            "mean_utility": 0.0,
            "mean_regret": 0.0,
            "mean_accuracy": 0.0,
            "mean_cost": 0.0,
            "oracle_match_rate": 0.0,
            "fallback_rate": 0.0,
            "count": 0.0,
        }
    return {
        key: sum(item[key] * item["count"] for item in metrics_list) / total
        for key in (
            "mean_utility",
            "mean_regret",
            "mean_accuracy",
            "mean_cost",
            "oracle_match_rate",
            "fallback_rate",
            "count",
        )
    }


def _best_policy(rows_by_policy: dict[str, list[dict[str, Any]]]) -> tuple[str, dict[str, float]]:
    metrics_by_policy = {
        policy: _score_rows(policy_rows) for policy, policy_rows in rows_by_policy.items()
    }
    return sorted(metrics_by_policy.items(), key=_policy_sort_key)[0]


def _parse_int_list(raw: str) -> list[int]:
    return [int(item.strip()) for item in raw.split(",") if item.strip()]


def main() -> int:
    args = _parse_args()
    input_path = args.input.resolve()
    output_dir = (args.output_dir or input_path.parent).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    rows = _read_jsonl(input_path)
    if not rows:
        print("No rows found.")
        return 1

    requested_policies = {item.strip() for item in args.policies.split(",") if item.strip()}
    if requested_policies:
        rows = [row for row in rows if str(row["policy"]) in requested_policies]
        if not rows:
            print("No rows left after policy filtering.")
            return 1

    by_environment_policy_example: dict[str, dict[str, dict[str, dict[str, Any]]]] = defaultdict(
        lambda: defaultdict(dict)
    )
    all_by_policy: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        environment = str(row["environment"])
        policy = str(row["policy"])
        example_id = str(row["example_id"])
        by_environment_policy_example[environment][policy][example_id] = row
        all_by_policy[policy].append(row)

    candidate_policies = sorted(all_by_policy.keys())
    calibration_sizes = _parse_int_list(args.calibration_sizes)
    seeds = _parse_int_list(args.seeds)

    best_unified_policy, best_unified_metrics = _best_policy(all_by_policy)

    full_env_best: dict[str, dict[str, Any]] = {}
    full_env_metrics: list[dict[str, float]] = []
    for environment, policy_map in sorted(by_environment_policy_example.items()):
        rows_by_policy = {policy: list(example_map.values()) for policy, example_map in policy_map.items()}
        best_policy, best_metrics = _best_policy(rows_by_policy)
        full_env_best[environment] = {"policy": best_policy, **best_metrics}
        full_env_metrics.append(best_metrics)
    full_target_oracle = _weighted_average(full_env_metrics)

    calibration_results: dict[str, dict[str, Any]] = {}
    for calibration_size in calibration_sizes:
        seed_summaries: list[dict[str, float]] = []
        per_seed_details: list[dict[str, Any]] = []
        for seed in seeds:
            rng = random.Random(seed)
            eval_metrics_per_env: list[dict[str, float]] = []
            selected_policies: dict[str, str] = {}
            skipped = False
            for environment, policy_map in sorted(by_environment_policy_example.items()):
                example_ids = sorted(set().union(*[set(example_map.keys()) for example_map in policy_map.values()]))
                if calibration_size >= len(example_ids):
                    skipped = True
                    break
                shuffled_ids = example_ids[:]
                rng.shuffle(shuffled_ids)
                calibration_ids = set(shuffled_ids[:calibration_size])
                eval_ids = set(shuffled_ids[calibration_size:])

                calibration_rows_by_policy: dict[str, list[dict[str, Any]]] = {}
                eval_rows_by_policy: dict[str, list[dict[str, Any]]] = {}
                for policy, example_map in policy_map.items():
                    calibration_rows_by_policy[policy] = [
                        row for ex_id, row in example_map.items() if ex_id in calibration_ids
                    ]
                    eval_rows_by_policy[policy] = [
                        row for ex_id, row in example_map.items() if ex_id in eval_ids
                    ]

                best_policy, _best_cal_metrics = _best_policy(calibration_rows_by_policy)
                selected_policies[environment] = best_policy
                eval_metrics_per_env.append(_score_rows(eval_rows_by_policy[best_policy]))

            if skipped:
                continue

            aggregate_eval = _weighted_average(eval_metrics_per_env)
            seed_summaries.append(aggregate_eval)
            per_seed_details.append(
                {
                    "seed": seed,
                    "selected_policies": selected_policies,
                    **aggregate_eval,
                }
            )

        if not seed_summaries:
            continue

        averaged = {
            key: _mean([summary[key] for summary in seed_summaries])
            for key in (
                "mean_utility",
                "mean_regret",
                "mean_accuracy",
                "mean_cost",
                "oracle_match_rate",
                "fallback_rate",
                "count",
            )
        }
        stds = {
            key: _std([summary[key] for summary in seed_summaries])
            for key in (
                "mean_utility",
                "mean_regret",
                "mean_accuracy",
                "mean_cost",
                "oracle_match_rate",
                "fallback_rate",
            )
        }
        calibration_results[str(calibration_size)] = {
            "mean_over_seeds": averaged,
            "std_over_seeds": stds,
            "seed_details": per_seed_details,
            "utility_gain_vs_best_unified": averaged["mean_utility"] - best_unified_metrics["mean_utility"],
            "regret_reduction_vs_best_unified": best_unified_metrics["mean_regret"] - averaged["mean_regret"],
            "remaining_utility_gap_to_oracle_split": full_target_oracle["mean_utility"] - averaged["mean_utility"],
            "remaining_regret_gap_to_oracle_split": averaged["mean_regret"] - full_target_oracle["mean_regret"],
        }

    summary = {
        "input": str(input_path),
        "title": args.title,
        "candidate_policies": candidate_policies,
        "best_unified_policy": {"policy": best_unified_policy, **best_unified_metrics},
        "target_wise_oracle_split": full_target_oracle,
        "full_target_best_policies": full_env_best,
        "calibration_results": calibration_results,
    }

    (output_dir / "target_calibration_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    lines = [
        f"# {args.title}",
        "",
        f"- Input: `{input_path}`",
        f"- Candidate policies: `{', '.join(candidate_policies)}`",
        "",
        "## Best Unified Policy",
        "",
        "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
        (
            f"| {best_unified_policy} | "
            f"{best_unified_metrics['mean_utility']:.3f} | "
            f"{best_unified_metrics['mean_regret']:.3f} | "
            f"{best_unified_metrics['mean_accuracy']:.3f} | "
            f"{best_unified_metrics['mean_cost']:.1f} | "
            f"{best_unified_metrics['oracle_match_rate']:.3f} |"
        ),
        "",
        "## Full Target-Wise Oracle Split",
        "",
        "| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |",
        "| ---: | ---: | ---: | ---: | ---: |",
        (
            f"| {full_target_oracle['mean_utility']:.3f} | "
            f"{full_target_oracle['mean_regret']:.3f} | "
            f"{full_target_oracle['mean_accuracy']:.3f} | "
            f"{full_target_oracle['mean_cost']:.1f} | "
            f"{full_target_oracle['oracle_match_rate']:.3f} |"
        ),
        "",
        "## Per-Environment Best Policies",
        "",
        "| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for environment, metrics in full_env_best.items():
        lines.append(
            f"| {environment} | {metrics['policy']} | "
            f"{metrics['mean_utility']:.3f} | "
            f"{metrics['mean_regret']:.3f} | "
            f"{metrics['mean_accuracy']:.3f} | "
            f"{metrics['mean_cost']:.1f} | "
            f"{metrics['oracle_match_rate']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Calibration Sweep",
            "",
            "| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |",
            "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for k in sorted(calibration_results, key=lambda x: int(x)):
        result = calibration_results[k]
        metrics = result["mean_over_seeds"]
        stds = result["std_over_seeds"]
        lines.append(
            f"| {k} | "
            f"{metrics['mean_utility']:.3f} | "
            f"{stds['mean_utility']:.3f} | "
            f"{metrics['mean_regret']:.3f} | "
            f"{stds['mean_regret']:.3f} | "
            f"{result['utility_gain_vs_best_unified']:.3f} | "
            f"{result['regret_reduction_vs_best_unified']:.3f} | "
            f"{result['remaining_utility_gap_to_oracle_split']:.3f} | "
            f"{result['remaining_regret_gap_to_oracle_split']:.3f} |"
        )

    (output_dir / "target_calibration_report.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("target calibration analysis complete")
    print(f"- input: {input_path}")
    print(f"- output_dir: {output_dir}")
    print(
        f"- best_unified: {best_unified_policy} "
        f"utility={best_unified_metrics['mean_utility']:.3f} "
        f"regret={best_unified_metrics['mean_regret']:.3f}"
    )
    for k in sorted(calibration_results, key=lambda x: int(x)):
        result = calibration_results[k]
        metrics = result["mean_over_seeds"]
        stds = result["std_over_seeds"]
        print(
            f"- k={k}: utility={metrics['mean_utility']:.3f} "
            f"+/-{stds['mean_utility']:.3f} "
            f"regret={metrics['mean_regret']:.3f} "
            f"+/-{stds['mean_regret']:.3f} "
            f"gain={result['utility_gain_vs_best_unified']:.3f} "
            f"regret_reduction={result['regret_reduction_vs_best_unified']:.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
