from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path
from statistics import pstdev
from typing import Any


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Analyze target-calibration selection behavior and per-target penalty recovery "
            "from a source_target_predictions.jsonl file."
        )
    )
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for summary outputs. Defaults to input parent / selection_behavior.",
    )
    parser.add_argument(
        "--calibration-sizes",
        default="8,32",
        help="Comma-separated calibration sizes per target environment.",
    )
    parser.add_argument(
        "--seeds",
        default="0,1,2",
        help="Comma-separated RNG seeds for repeated calibration splits.",
    )
    parser.add_argument(
        "--policies",
        default="",
        help="Optional comma-separated policy allowlist. Defaults to all policies in the file.",
    )
    parser.add_argument(
        "--title",
        default="Calibration Selection Behavior Report",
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


def _parse_int_list(raw: str) -> list[int]:
    return [int(item.strip()) for item in raw.split(",") if item.strip()]


def _mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return float(sum(values) / len(values))


def _std(values: list[float]) -> float:
    if len(values) <= 1:
        return 0.0
    return float(pstdev(values))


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


def _policy_sort_key(item: tuple[str, dict[str, float]]) -> tuple[float, float, float, str]:
    name, metrics = item
    return (
        -metrics["mean_utility"],
        metrics["mean_regret"],
        -metrics["oracle_match_rate"],
        name,
    )


def _best_policy(rows_by_policy: dict[str, list[dict[str, Any]]]) -> tuple[str, dict[str, float]]:
    metrics_by_policy = {
        policy: _score_rows(policy_rows) for policy, policy_rows in rows_by_policy.items()
    }
    return sorted(metrics_by_policy.items(), key=_policy_sort_key)[0]


def _metric_mean_std(metrics_list: list[dict[str, float]]) -> dict[str, dict[str, float]]:
    keys = (
        "mean_utility",
        "mean_regret",
        "mean_accuracy",
        "mean_cost",
        "oracle_match_rate",
        "fallback_rate",
        "count",
    )
    mean_metrics = {key: _mean([item[key] for item in metrics_list]) for key in keys}
    std_metrics = {
        key: _std([item[key] for item in metrics_list])
        for key in keys
        if key != "count"
    }
    return {
        "mean": mean_metrics,
        "std": std_metrics,
    }


def main() -> int:
    args = _parse_args()
    input_path = args.input.resolve()
    output_dir = (args.output_dir or input_path.parent / "selection_behavior").resolve()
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

    calibration_sizes = _parse_int_list(args.calibration_sizes)
    seeds = _parse_int_list(args.seeds)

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
    best_unified_policy, best_unified_metrics = _best_policy(all_by_policy)

    per_environment_reference: dict[str, dict[str, Any]] = {}
    for environment, policy_map in sorted(by_environment_policy_example.items()):
        rows_by_policy = {policy: list(example_map.values()) for policy, example_map in policy_map.items()}
        env_best_policy, env_best_metrics = _best_policy(rows_by_policy)
        per_environment_reference[environment] = {
            "best_unified_policy": best_unified_policy,
            "best_unified_metrics": _score_rows(rows_by_policy[best_unified_policy]),
            "oracle_policy": env_best_policy,
            "oracle_metrics": env_best_metrics,
        }

    calibration_results: dict[str, Any] = {}
    for calibration_size in calibration_sizes:
        selection_counts: dict[str, Counter[str]] = defaultdict(Counter)
        per_environment_seed_metrics: dict[str, list[dict[str, float]]] = defaultdict(list)
        seed_details: list[dict[str, Any]] = []

        for seed in seeds:
            rng = random.Random(seed)
            per_seed_detail: dict[str, Any] = {"seed": seed, "environments": {}}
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

                selected_policy, _ = _best_policy(calibration_rows_by_policy)
                selection_counts[environment][selected_policy] += 1
                selected_metrics = _score_rows(eval_rows_by_policy[selected_policy])
                per_environment_seed_metrics[environment].append(selected_metrics)
                reference = per_environment_reference[environment]
                per_seed_detail["environments"][environment] = {
                    "selected_policy": selected_policy,
                    "selected_metrics": selected_metrics,
                    "best_unified_metrics": reference["best_unified_metrics"],
                    "oracle_metrics": reference["oracle_metrics"],
                }

            if skipped:
                continue
            seed_details.append(per_seed_detail)

        if not seed_details:
            continue

        env_behavior_summary: dict[str, Any] = {}
        for environment, metrics_list in sorted(per_environment_seed_metrics.items()):
            stats = _metric_mean_std(metrics_list)
            reference = per_environment_reference[environment]
            selected_freq = {
                policy: selection_counts[environment][policy] / len(seed_details)
                for policy in candidate_policies
                if selection_counts[environment][policy] > 0
            }
            mean_metrics = stats["mean"]
            env_behavior_summary[environment] = {
                "selection_frequency": selected_freq,
                "mean_metrics": mean_metrics,
                "std_metrics": stats["std"],
                "best_unified_policy": reference["best_unified_policy"],
                "best_unified_metrics": reference["best_unified_metrics"],
                "oracle_policy": reference["oracle_policy"],
                "oracle_metrics": reference["oracle_metrics"],
                "utility_gain_vs_best_unified": mean_metrics["mean_utility"]
                - reference["best_unified_metrics"]["mean_utility"],
                "regret_reduction_vs_best_unified": reference["best_unified_metrics"]["mean_regret"]
                - mean_metrics["mean_regret"],
                "remaining_utility_gap_to_oracle": reference["oracle_metrics"]["mean_utility"]
                - mean_metrics["mean_utility"],
                "remaining_regret_gap_to_oracle": mean_metrics["mean_regret"]
                - reference["oracle_metrics"]["mean_regret"],
            }

        calibration_results[str(calibration_size)] = {
            "num_seeds": len(seed_details),
            "candidate_policies": candidate_policies,
            "per_environment": env_behavior_summary,
            "seed_details": seed_details,
        }

    summary = {
        "input": str(input_path),
        "title": args.title,
        "candidate_policies": candidate_policies,
        "best_unified_policy": {
            "policy": best_unified_policy,
            **best_unified_metrics,
        },
        "per_environment_reference": per_environment_reference,
        "calibration_results": calibration_results,
    }

    json_path = output_dir / "selection_behavior_summary.json"
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        f"# {args.title}",
        "",
        f"- Input: `{input_path}`",
        f"- Candidate policies: `{', '.join(candidate_policies)}`",
        f"- Best unified policy: `{best_unified_policy}`",
        "",
    ]

    for calibration_size in calibration_sizes:
        result = calibration_results.get(str(calibration_size))
        if not result:
            continue
        lines.extend(
            [
                f"## k = {calibration_size}",
                "",
                "| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |",
                "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
            ]
        )
        for environment, metrics in result["per_environment"].items():
            selection_bits = ", ".join(
                f"{policy}:{freq:.2f}"
                for policy, freq in sorted(
                    metrics["selection_frequency"].items(),
                    key=lambda item: (-item[1], item[0]),
                )
            )
            cal_metrics = metrics["mean_metrics"]
            unified_metrics = metrics["best_unified_metrics"]
            oracle_metrics = metrics["oracle_metrics"]
            lines.append(
                f"| {environment} | {selection_bits} | "
                f"{cal_metrics['mean_utility']:.3f} | "
                f"{cal_metrics['mean_regret']:.3f} | "
                f"{unified_metrics['mean_utility']:.3f} | "
                f"{unified_metrics['mean_regret']:.3f} | "
                f"{oracle_metrics['mean_utility']:.3f} | "
                f"{oracle_metrics['mean_regret']:.3f} | "
                f"{metrics['utility_gain_vs_best_unified']:.3f} | "
                f"{metrics['regret_reduction_vs_best_unified']:.3f} | "
                f"{metrics['remaining_regret_gap_to_oracle']:.3f} |"
            )
        lines.append("")

    md_path = output_dir / "selection_behavior_report.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("calibration selection behavior analysis complete")
    print(f"- input: {input_path}")
    print(f"- output_dir: {output_dir}")
    print(f"- best_unified: {best_unified_policy}")
    for calibration_size in calibration_sizes:
        result = calibration_results.get(str(calibration_size))
        if not result:
            continue
        print(f"- k={calibration_size}: analyzed {len(result['per_environment'])} environments")
        for environment, metrics in result["per_environment"].items():
            top_selection = sorted(
                metrics["selection_frequency"].items(),
                key=lambda item: (-item[1], item[0]),
            )[0]
            print(
                f"  - {environment}: top_policy={top_selection[0]} freq={top_selection[1]:.2f} "
                f"util_gain={metrics['utility_gain_vs_best_unified']:.3f} "
                f"regret_reduction={metrics['regret_reduction_vs_best_unified']:.3f}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
