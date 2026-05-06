from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path
from statistics import pstdev
from typing import Any

from eco_thinker.policies import (
    SPRTCalibrationSelector,
    StructureAwarePolicyRow,
    StructureAwareSequentialCalibrationSelector,
    StructureAwareTinyCalibrationSelector,
)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Evaluate Structure-Aware Tiny Calibration on source_target_predictions "
            "artifacts using leave-one-environment-out target calibration."
        )
    )
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for summary outputs. Defaults to the input parent.",
    )
    parser.add_argument(
        "--calibration-sizes",
        default="4,8,16,32",
        help="Comma-separated calibration set sizes per environment.",
    )
    parser.add_argument(
        "--seeds",
        default="0,1,2",
        help="Comma-separated RNG seeds.",
    )
    parser.add_argument(
        "--low-policy",
        default="always_b0",
        help="Low-side fixed policy.",
    )
    parser.add_argument(
        "--mid-policy",
        default="always_b1",
        help="Mid-side fixed policy.",
    )
    parser.add_argument(
        "--ridge-alpha",
        type=float,
        default=1.0,
        help="Ridge coefficient for the tiny target-type prior.",
    )
    parser.add_argument(
        "--prior-weight",
        type=float,
        default=0.05,
        help="Weight for the source-aware prior margin.",
    )
    parser.add_argument(
        "--title",
        default="Structure-Aware Tiny Calibration Report",
        help="Report title.",
    )
    parser.add_argument(
        "--mode",
        choices=("tiny", "sequential", "sprt"),
        default="tiny",
        help=(
            "Calibration mode. tiny preserves the old behavior; sequential enables "
            "heuristic early stopping; sprt uses Wald's SPRT for optimal stopping."
        ),
    )
    parser.add_argument(
        "--sprt-delta",
        type=float,
        default=0.02,
        help="Minimum detectable effect size (utility gap) for SPRT mode.",
    )
    parser.add_argument(
        "--sprt-alpha",
        type=float,
        default=0.05,
        help="Type I error rate for SPRT mode (false b1-capture alarm).",
    )
    parser.add_argument(
        "--sprt-beta",
        type=float,
        default=0.10,
        help="Type II error rate for SPRT mode (missed b1-capture).",
    )
    parser.add_argument(
        "--proxy-name",
        default="utility",
        help=(
            "Proxy score used during calibration. Supported values include utility, "
            "accuracy, negative_regret, negative_cost, budget_agreement, "
            "best_enabled_budget_correct, catastrophic_underthinking, "
            "prompt_complexity_agreement, b2_vote_agreement, and b2_vote_margin."
        ),
    )
    parser.add_argument(
        "--min-k",
        type=int,
        default=4,
        help="Minimum calibration size when --mode sequential is used.",
    )
    parser.add_argument(
        "--step",
        type=int,
        default=4,
        help="Step size for sequential calibration.",
    )
    parser.add_argument(
        "--margin-threshold",
        type=float,
        default=0.0,
        help="Absolute margin threshold for early stopping in sequential mode. Set <= 0 to disable.",
    )
    parser.add_argument(
        "--confidence-threshold",
        type=float,
        default=0.0,
        help="Confidence threshold for early stopping in sequential mode. Set <= 0 to disable.",
    )
    return parser.parse_args()


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def _mean(values: list[float]) -> float:
    return float(sum(values) / len(values)) if values else 0.0


def _std(values: list[float]) -> float:
    return float(pstdev(values)) if len(values) > 1 else 0.0


def _parse_int_list(raw: str) -> list[int]:
    return [int(item.strip()) for item in raw.split(",") if item.strip()]


def _score_rows(rows: list[StructureAwarePolicyRow]) -> dict[str, float]:
    return {
        "mean_utility": _mean([row.utility for row in rows]),
        "mean_regret": _mean([row.regret for row in rows]),
        "mean_accuracy": _mean([row.accuracy for row in rows]),
        "mean_cost": _mean([row.cost for row in rows]),
        "oracle_match_rate": _mean(
            [1.0 if row.selected_budget == row.oracle_budget else 0.0 for row in rows]
        ),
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
            "count",
        )
    }


def _policy_sort_key(item: tuple[str, dict[str, float]]) -> tuple[float, float, float, str]:
    name, metrics = item
    return (
        -metrics["mean_utility"],
        metrics["mean_regret"],
        -metrics["oracle_match_rate"],
        name,
    )


def _best_policy(rows_by_policy: dict[str, list[StructureAwarePolicyRow]]) -> tuple[str, dict[str, float]]:
    metrics_by_policy = {
        policy: _score_rows(policy_rows) for policy, policy_rows in rows_by_policy.items()
    }
    return sorted(metrics_by_policy.items(), key=_policy_sort_key)[0]


def _group_rows(
    rows: list[StructureAwarePolicyRow],
) -> dict[str, dict[str, dict[str, StructureAwarePolicyRow]]]:
    grouped: dict[str, dict[str, dict[str, StructureAwarePolicyRow]]] = defaultdict(
        lambda: defaultdict(dict)
    )
    for row in rows:
        grouped[row.environment][row.policy][row.example_id] = row
    return grouped


def main() -> int:
    args = _parse_args()
    input_path = args.input.resolve()
    output_dir = (args.output_dir or input_path.parent).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_rows = _read_jsonl(input_path)
    rows = [
        StructureAwarePolicyRow.from_json_row(row)
        for row in raw_rows
        if str(row.get("policy")) in {args.low_policy, args.mid_policy}
    ]
    if not rows:
        print("No rows left after policy filtering.")
        return 1

    grouped = _group_rows(rows)
    environments = sorted(grouped.keys())
    calibration_sizes = _parse_int_list(args.calibration_sizes)
    seeds = _parse_int_list(args.seeds)

    all_by_policy: dict[str, list[StructureAwarePolicyRow]] = defaultdict(list)
    for row in rows:
        all_by_policy[row.policy].append(row)
    best_unified_policy, best_unified_metrics = _best_policy(all_by_policy)

    full_env_best: dict[str, dict[str, Any]] = {}
    full_env_metrics: list[dict[str, float]] = []
    for environment in environments:
        policy_rows = {
            policy: list(example_map.values())
            for policy, example_map in grouped[environment].items()
        }
        best_policy, best_metrics = _best_policy(policy_rows)
        full_env_best[environment] = {"policy": best_policy, **best_metrics}
        full_env_metrics.append(best_metrics)
    full_target_oracle = _weighted_average(full_env_metrics)

    calibration_results: dict[str, dict[str, Any]] = {}
    for calibration_size in calibration_sizes:
        seed_summaries: list[dict[str, float]] = []
        selection_counter: Counter[str] = Counter()
        target_type_counter: Counter[str] = Counter()
        stop_reason_counter: Counter[str] = Counter()
        used_k_counter: Counter[int] = Counter()
        per_seed_details: list[dict[str, Any]] = []
        for seed in seeds:
            rng = random.Random(seed)
            eval_metrics_per_env: list[dict[str, float]] = []
            env_details: dict[str, Any] = {}
            skipped = False
            for environment in environments:
                policy_map = grouped[environment]
                example_ids = sorted(
                    set(policy_map.get(args.low_policy, {}).keys())
                    & set(policy_map.get(args.mid_policy, {}).keys())
                )
                if calibration_size >= len(example_ids):
                    skipped = True
                    break

                train_rows = [row for row in rows if row.environment != environment]
                if args.mode == "sprt":
                    selector_cls = SPRTCalibrationSelector
                elif args.mode == "sequential":
                    selector_cls = StructureAwareSequentialCalibrationSelector
                else:
                    selector_cls = StructureAwareTinyCalibrationSelector
                selector = selector_cls.fit(
                    train_rows,
                    low_policy=args.low_policy,
                    mid_policy=args.mid_policy,
                    ridge_alpha=args.ridge_alpha,
                    prior_weight=args.prior_weight,
                )

                shuffled_ids = example_ids[:]
                rng.shuffle(shuffled_ids)
                calibration_order = shuffled_ids[:calibration_size]
                eval_ids = set(shuffled_ids[calibration_size:])

                calibration_rows_by_policy = {
                    args.low_policy: [
                        policy_map[args.low_policy][example_id]
                        for example_id in calibration_order
                        if example_id in policy_map.get(args.low_policy, {})
                    ],
                    args.mid_policy: [
                        policy_map[args.mid_policy][example_id]
                        for example_id in calibration_order
                        if example_id in policy_map.get(args.mid_policy, {})
                    ],
                }
                if args.mode == "sequential":
                    selection = selector.select_policy(
                        calibration_rows_by_policy,
                        min_k=args.min_k,
                        max_k=calibration_size,
                        step=args.step,
                        margin_threshold=args.margin_threshold,
                        confidence_threshold=args.confidence_threshold,
                        proxy_name=args.proxy_name,
                    )
                elif args.mode == "sprt":
                    selection = selector.select_policy(
                        calibration_rows_by_policy,
                        delta=args.sprt_delta,
                        alpha=args.sprt_alpha,
                        beta=args.sprt_beta,
                        max_k=calibration_size,
                        proxy_name=args.proxy_name,
                    )
                else:
                    selection = selector.select_policy(
                        calibration_rows_by_policy,
                        proxy_name=args.proxy_name,
                    )
                eval_rows = [
                    row
                    for example_id, row in policy_map.get(selection.selected_policy, {}).items()
                    if example_id in eval_ids
                ]
                eval_metrics = _score_rows(eval_rows)
                eval_metrics_per_env.append(eval_metrics)
                selection_counter[selection.selected_policy] += 1
                target_type_counter[selection.predicted_target_type] += 1
                stop_reason_counter[selection.stop_reason or "tiny"] += 1
                used_k_counter[selection.used_k] += 1
                env_details[environment] = {
                    "selected_policy": selection.selected_policy,
                    "predicted_target_type": selection.predicted_target_type,
                    "used_k": selection.used_k,
                    "stop_reason": selection.stop_reason,
                    "proxy_name": selection.proxy_name,
                    "capture_probability": selection.capture_probability,
                    "calibration_delta": selection.calibration_delta,
                    "prior_margin": selection.prior_margin,
                    "combined_margin": selection.combined_margin,
                    "confidence": selection.confidence,
                    "margin": selection.margin,
                    "note": selection.note,
                    **eval_metrics,
                }

            if skipped:
                continue

            aggregate_eval = _weighted_average(eval_metrics_per_env)
            seed_summaries.append(aggregate_eval)
            per_seed_details.append(
                {
                    "seed": seed,
                    "environment_details": env_details,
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
            )
        }
        utility_gap = full_target_oracle["mean_utility"] - averaged["mean_utility"]
        regret_gap = averaged["mean_regret"] - full_target_oracle["mean_regret"]
        full_utility_gap = max(
            1e-9,
            full_target_oracle["mean_utility"] - best_unified_metrics["mean_utility"],
        )
        full_regret_gap = max(
            1e-9,
            best_unified_metrics["mean_regret"] - full_target_oracle["mean_regret"],
        )
        calibration_results[str(calibration_size)] = {
            "mean_over_seeds": averaged,
            "std_over_seeds": stds,
            "seed_details": per_seed_details,
            "utility_gain_vs_best_unified": averaged["mean_utility"] - best_unified_metrics["mean_utility"],
            "regret_reduction_vs_best_unified": best_unified_metrics["mean_regret"] - averaged["mean_regret"],
            "remaining_utility_gap_to_oracle_split": utility_gap,
            "remaining_regret_gap_to_oracle_split": regret_gap,
            "utility_recovery_fraction": max(0.0, min(1.0, 1.0 - utility_gap / full_utility_gap)),
            "regret_recovery_fraction": max(0.0, min(1.0, 1.0 - regret_gap / full_regret_gap)),
            "selection_counts": dict(selection_counter),
            "predicted_target_type_counts": dict(target_type_counter),
            "stop_reason_counts": dict(stop_reason_counter),
            "used_k_counts": dict(used_k_counter),
            "mode": args.mode,
            "proxy_name": args.proxy_name,
        }

    summary = {
        "input": str(input_path),
        "title": args.title,
        "mode": args.mode,
        "proxy_name": args.proxy_name,
        "min_k": args.min_k,
        "step": args.step,
        "margin_threshold": args.margin_threshold,
        "confidence_threshold": args.confidence_threshold,
        "low_policy": args.low_policy,
        "mid_policy": args.mid_policy,
        "best_unified_policy": {"policy": best_unified_policy, **best_unified_metrics},
        "target_wise_oracle_split": full_target_oracle,
        "full_target_best_policies": full_env_best,
        "calibration_results": calibration_results,
    }
    (output_dir / "structure_aware_calibration_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    lines = [
        f"# {args.title}",
        "",
        f"- Input: `{input_path}`",
        f"- Mode: `{args.mode}`",
        f"- Proxy: `{args.proxy_name}`",
        f"- Policy pool: `{args.low_policy}`, `{args.mid_policy}`",
        f"- Protocol: `leave-one-environment-out` source-aware prior + target calibration",
        f"- Seeds: `{', '.join(str(seed) for seed in seeds)}`",
        "",
        "## Unified vs Oracle",
        "",
        "| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
        (
            f"| Best unified ({best_unified_policy}) | "
            f"{best_unified_metrics['mean_utility']:.3f} | "
            f"{best_unified_metrics['mean_regret']:.3f} | "
            f"{best_unified_metrics['mean_accuracy']:.3f} | "
            f"{best_unified_metrics['mean_cost']:.1f} | "
            f"{best_unified_metrics['oracle_match_rate']:.3f} |"
        ),
        (
            f"| Target-wise oracle split | "
            f"{full_target_oracle['mean_utility']:.3f} | "
            f"{full_target_oracle['mean_regret']:.3f} | "
            f"{full_target_oracle['mean_accuracy']:.3f} | "
            f"{full_target_oracle['mean_cost']:.1f} | "
            f"{full_target_oracle['oracle_match_rate']:.3f} |"
        ),
        "",
        "## Calibration Sweep",
        "",
        "| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for calibration_size in sorted(calibration_results, key=lambda item: int(item)):
        result = calibration_results[calibration_size]
        metrics = result["mean_over_seeds"]
        lines.append(
            f"| {calibration_size} | "
            f"{metrics['mean_utility']:.3f} | "
            f"{metrics['mean_regret']:.3f} | "
            f"{result['utility_gain_vs_best_unified']:.3f} | "
            f"{result['regret_reduction_vs_best_unified']:.3f} | "
            f"{result['utility_recovery_fraction']:.3f} | "
            f"{result['regret_recovery_fraction']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Per-Environment Oracle Pool-2 Best Policies",
            "",
            "| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |",
            "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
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
            "## Selection Behavior",
            "",
            "| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |",
            "| ---: | --- | --- | --- | --- |",
        ]
    )
    for calibration_size in sorted(calibration_results, key=lambda item: int(item)):
        result = calibration_results[calibration_size]
        lines.append(
            f"| {calibration_size} | `{result['selection_counts']}` | "
            f"`{result['predicted_target_type_counts']}` | "
            f"`{result['stop_reason_counts']}` | "
            f"`{result['used_k_counts']}` |"
        )

    (output_dir / "structure_aware_calibration_report.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )
    print(f"wrote structure-aware calibration outputs to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
