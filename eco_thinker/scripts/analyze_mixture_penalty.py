from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Analyze source-target prediction files and quantify the gap between "
            "the best unified policy and a target-wise oracle split."
        )
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Path to source_target_predictions.jsonl",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for summary outputs. Defaults to the input file parent.",
    )
    parser.add_argument(
        "--title",
        default="Mixture Penalty Report",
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


def _pick_best_policy(metrics_by_policy: dict[str, dict[str, float]]) -> tuple[str, dict[str, float]]:
    return sorted(metrics_by_policy.items(), key=_policy_sort_key)[0]


def _weighted_average(rows: list[dict[str, float]]) -> dict[str, float]:
    total = sum(item["count"] for item in rows)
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
        key: sum(item[key] * item["count"] for item in rows) / total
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


def main() -> int:
    args = _parse_args()
    input_path = args.input.resolve()
    output_dir = (args.output_dir or input_path.parent).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    rows = _read_jsonl(input_path)
    if not rows:
        print("No rows found.")
        return 1

    by_policy: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_environment_policy: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    for row in rows:
        by_policy[str(row["policy"])].append(row)
        by_environment_policy[str(row["environment"])][str(row["policy"])].append(row)

    overall_by_policy = {
        policy: _score_rows(policy_rows) for policy, policy_rows in by_policy.items()
    }
    best_unified_policy, best_unified_metrics = _pick_best_policy(overall_by_policy)

    environment_best_rows: list[dict[str, float]] = []
    per_environment_best: dict[str, dict[str, Any]] = {}
    for environment, policy_map in sorted(by_environment_policy.items()):
        env_policy_metrics = {
            policy: _score_rows(policy_rows) for policy, policy_rows in policy_map.items()
        }
        best_policy, best_metrics = _pick_best_policy(env_policy_metrics)
        per_environment_best[environment] = {
            "policy": best_policy,
            **best_metrics,
        }
        environment_best_rows.append(best_metrics)

    oracle_split_metrics = _weighted_average(environment_best_rows)
    mixture_penalty = {
        "utility_gap": oracle_split_metrics["mean_utility"] - best_unified_metrics["mean_utility"],
        "regret_gap": best_unified_metrics["mean_regret"] - oracle_split_metrics["mean_regret"],
        "accuracy_gap": oracle_split_metrics["mean_accuracy"] - best_unified_metrics["mean_accuracy"],
        "cost_gap": oracle_split_metrics["mean_cost"] - best_unified_metrics["mean_cost"],
    }

    summary = {
        "input": str(input_path),
        "title": args.title,
        "best_unified_policy": {
            "policy": best_unified_policy,
            **best_unified_metrics,
        },
        "target_wise_oracle_split": oracle_split_metrics,
        "mixture_penalty": mixture_penalty,
        "per_environment_best": per_environment_best,
    }

    json_path = output_dir / "mixture_penalty_summary.json"
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        f"# {args.title}",
        "",
        f"- Input: `{input_path}`",
        "",
        "## Best Unified Policy",
        "",
        "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        (
            f"| {best_unified_policy} | "
            f"{best_unified_metrics['mean_utility']:.3f} | "
            f"{best_unified_metrics['mean_regret']:.3f} | "
            f"{best_unified_metrics['mean_accuracy']:.3f} | "
            f"{best_unified_metrics['mean_cost']:.1f} | "
            f"{best_unified_metrics['oracle_match_rate']:.3f} | "
            f"{best_unified_metrics['fallback_rate']:.3f} |"
        ),
        "",
        "## Target-Wise Oracle Split",
        "",
        "| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |",
        "| ---: | ---: | ---: | ---: | ---: | ---: |",
        (
            f"| {oracle_split_metrics['mean_utility']:.3f} | "
            f"{oracle_split_metrics['mean_regret']:.3f} | "
            f"{oracle_split_metrics['mean_accuracy']:.3f} | "
            f"{oracle_split_metrics['mean_cost']:.1f} | "
            f"{oracle_split_metrics['oracle_match_rate']:.3f} | "
            f"{oracle_split_metrics['fallback_rate']:.3f} |"
        ),
        "",
        "## Mixture Penalty",
        "",
        "| Utility Gap | Regret Gap | Accuracy Gap | Cost Gap |",
        "| ---: | ---: | ---: | ---: |",
        (
            f"| {mixture_penalty['utility_gap']:.3f} | "
            f"{mixture_penalty['regret_gap']:.3f} | "
            f"{mixture_penalty['accuracy_gap']:.3f} | "
            f"{mixture_penalty['cost_gap']:.1f} |"
        ),
        "",
        "## Per-Environment Best Policies",
        "",
        "| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]

    for environment, metrics in per_environment_best.items():
        lines.append(
            f"| {environment} | {metrics['policy']} | "
            f"{metrics['mean_utility']:.3f} | "
            f"{metrics['mean_regret']:.3f} | "
            f"{metrics['mean_accuracy']:.3f} | "
            f"{metrics['mean_cost']:.1f} | "
            f"{metrics['oracle_match_rate']:.3f} |"
        )

    md_path = output_dir / "mixture_penalty_report.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("mixture penalty analysis complete")
    print(f"- input: {input_path}")
    print(f"- output_dir: {output_dir}")
    print(
        f"- best_unified: {best_unified_policy} "
        f"utility={best_unified_metrics['mean_utility']:.3f} "
        f"regret={best_unified_metrics['mean_regret']:.3f}"
    )
    print(
        f"- oracle_split: utility={oracle_split_metrics['mean_utility']:.3f} "
        f"regret={oracle_split_metrics['mean_regret']:.3f}"
    )
    print(
        f"- mixture_penalty: utility_gap={mixture_penalty['utility_gap']:.3f} "
        f"regret_gap={mixture_penalty['regret_gap']:.3f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
