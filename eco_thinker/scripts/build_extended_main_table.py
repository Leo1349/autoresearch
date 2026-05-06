from __future__ import annotations

import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any


MAIN_METHODS = {
    "Direct": "always_b0",
    "Short-CoT": "always_b1",
    "High-Compute": "always_b2",
    "BEST-Route-BO1": "best_route_bo1_b0_b1_b2",
    "Lewis-Lim Confidence-CoT": "lewis_lim_confidence_cot_b0_b1",
    "Difficulty Router": "difficulty_router_b0_b1_b2",
    "Confidence / Early-stop": "confidence_early_stop_b0_b1_b2",
    "Unified Value Transfer": "delta_support_guard_b0_b1",
}
APPENDIX_METHODS = {
    "Prompt Rule": "prompt_style_rule_b0_b1",
    "Delta Ridge": "delta_ridge_b0_b1",
    "Delta Threshold": "delta_threshold_b0_b1",
    "Source-Aware Two-Stage": "source_composition_two_stage_b0_b1",
    "Value Ridge": "value_ridge_b0_b1_b2",
    "Value+Risk Fallback": "value_risk_fallback",
}
DATASET_DISPLAY_NAMES = {
    "gsm8k": "GSM8K",
    "math500": "MATH-500",
    "strategyqa": "StrategyQA",
    "commonsenseqa": "CommonsenseQA",
    "bbh4": "BBH-4",
}
TARGET_LABELED_METHODS = {
    "Target-Only Best Fixed Budget": ("always_b0", "always_b1", "always_b2"),
}


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the extended benchmark main table from case manifests."
    )
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--k-shot", type=int, default=8)
    parser.add_argument("--seeds", default="0,1,2,3,4,5,6,7,8,9")
    parser.add_argument(
        "--include-target-labeled-baselines",
        action="store_true",
        help="Also evaluate target-labeled fixed-budget selection baselines using the same k-shot split.",
    )
    return parser.parse_args()


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def _mean(values: list[float]) -> float:
    return float(mean(values)) if values else 0.0


def _safe_rate(numerator: int, denominator: int) -> float:
    if denominator <= 0:
        return 0.0
    return float(numerator / denominator)


def _policy_metrics(rows: list[dict[str, Any]]) -> dict[str, float]:
    fallback_total = 0
    fallback_ok = 0
    capture_total = 0
    capture_ok = 0
    for row in rows:
        oracle = str(row["oracle_budget"]).strip().lower()
        selected = str(row["selected_budget"]).strip().lower()
        if oracle == "b0":
            fallback_total += 1
            if selected == "b0":
                fallback_ok += 1
        else:
            capture_total += 1
            if selected != "b0":
                capture_ok += 1
    return {
        "utility": _mean([float(row["utility"]) for row in rows]),
        "regret": _mean([float(row["regret"]) for row in rows]),
        "fallback_safe": _safe_rate(fallback_ok, fallback_total),
        "capture_rate": _safe_rate(capture_ok, capture_total),
        "count": float(len(rows)),
    }


def _simulate_k_shot_best_constant(
    rows_by_policy: dict[str, list[dict[str, Any]]],
    *,
    candidate_policies: tuple[str, ...],
    k_shot: int,
    seeds: list[int],
) -> dict[str, float]:
    per_policy_examples: dict[str, dict[str, dict[str, Any]]] = {}
    for policy, rows in rows_by_policy.items():
        if policy in candidate_policies:
            per_policy_examples[policy] = {str(row["example_id"]): row for row in rows}
    if len(per_policy_examples) != len(candidate_policies):
        missing = sorted(set(candidate_policies) - set(per_policy_examples))
        raise ValueError(f"Missing candidate policies for k-shot constant baseline: {missing}")

    example_ids = sorted(set().union(*[set(items.keys()) for items in per_policy_examples.values()]))
    if len(example_ids) <= k_shot:
        raise ValueError(f"Need more than k={k_shot} target examples, found {len(example_ids)}")

    seed_metrics: list[dict[str, float]] = []
    for seed in seeds:
        rng = random.Random(seed)
        shuffled = example_ids[:]
        rng.shuffle(shuffled)
        calibration_ids = set(shuffled[:k_shot])
        eval_ids = set(shuffled[k_shot:])

        best_policy = None
        best_score = None
        for policy in candidate_policies:
            calibration_rows = [per_policy_examples[policy][example_id] for example_id in calibration_ids]
            metrics = _policy_metrics(calibration_rows)
            score = (metrics["utility"], -metrics["regret"])
            if best_score is None or score > best_score:
                best_score = score
                best_policy = policy
        assert best_policy is not None
        eval_rows = [per_policy_examples[best_policy][example_id] for example_id in eval_ids]
        seed_metrics.append(_policy_metrics(eval_rows))

    return {
        "utility": _mean([item["utility"] for item in seed_metrics]),
        "regret": _mean([item["regret"] for item in seed_metrics]),
        "fallback_safe": _mean([item["fallback_safe"] for item in seed_metrics]),
        "capture_rate": _mean([item["capture_rate"] for item in seed_metrics]),
        "count": _mean([item["count"] for item in seed_metrics]),
    }


def _simulate_pool2_calibration(
    rows_by_policy: dict[str, list[dict[str, Any]]],
    *,
    k_shot: int,
    seeds: list[int],
) -> dict[str, float]:
    return _simulate_k_shot_best_constant(
        rows_by_policy,
        candidate_policies=("always_b0", "always_b1"),
        k_shot=k_shot,
        seeds=seeds,
    )


def _format_metrics(metrics: dict[str, float]) -> str:
    return (
        f"{metrics['utility']:.3f} / {metrics['regret']:.3f} / "
        f"{metrics['fallback_safe']:.3f} / {metrics['capture_rate']:.3f}"
    )


def main() -> int:
    args = _parse_args()
    manifest = _read_json(args.manifest.resolve())
    cases: list[dict[str, Any]] = list(manifest["cases"])
    seeds = [int(item.strip()) for item in args.seeds.split(",") if item.strip()]
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    aggregated: dict[tuple[str, str], dict[str, dict[str, float]]] = {}
    appendix_metrics: dict[tuple[str, str], dict[str, dict[str, float]]] = {}
    model_display_by_alias: dict[str, str] = {}

    for case in cases:
        predictions_path = Path(case["source_target_predictions"])
        rows = _read_jsonl(predictions_path)
        rows_by_policy: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in rows:
            rows_by_policy[str(row["policy"])].append(row)

        case_key = (str(case["dataset"]), str(case["model_alias"]))
        model_display_by_alias[str(case["model_alias"])] = str(
            case.get("model_display_name") or case["model_alias"]
        )
        per_case: dict[str, dict[str, float]] = {}
        for display_name, policy_name in MAIN_METHODS.items():
            if policy_name in rows_by_policy:
                per_case[display_name] = _policy_metrics(rows_by_policy[policy_name])
        if args.include_target_labeled_baselines:
            for display_name, candidate_policies in TARGET_LABELED_METHODS.items():
                per_case[display_name] = _simulate_k_shot_best_constant(
                    rows_by_policy,
                    candidate_policies=candidate_policies,
                    k_shot=args.k_shot,
                    seeds=seeds,
                )
        per_case["Ours: Tiny Calibration"] = _simulate_pool2_calibration(
            rows_by_policy,
            k_shot=args.k_shot,
            seeds=seeds,
        )
        aggregated[case_key] = per_case

        appendix_case: dict[str, dict[str, float]] = {}
        for display_name, policy_name in APPENDIX_METHODS.items():
            if policy_name in rows_by_policy:
                appendix_case[display_name] = _policy_metrics(rows_by_policy[policy_name])
        appendix_metrics[case_key] = appendix_case

    dataset_order: list[str] = []
    model_order: list[str] = []
    for dataset, model_alias in aggregated:
        if dataset not in dataset_order:
            dataset_order.append(dataset)
        if model_alias not in model_order:
            model_order.append(model_alias)

    markdown_lines = [
        "# Extended Benchmark Main Table",
        "",
        "- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`",
        f"- Tiny calibration uses `k={args.k_shot}` target examples and seeds `{','.join(str(seed) for seed in seeds)}`.",
        (
            "- Target-labeled fixed-budget baselines use the exact same calibration split, "
            "but choose among a larger fixed budget menu."
            if args.include_target_labeled_baselines
            else ""
        ),
        "",
        "| Dataset | Method | " + " | ".join(model_display_by_alias.get(alias, alias) for alias in model_order) + " |",
        "| --- | --- | " + " | ".join("---" for _ in model_order) + " |",
    ]
    markdown_lines = [line for line in markdown_lines if line]
    csv_rows: list[list[str]] = [["dataset", "method", *[model_display_by_alias.get(alias, alias) for alias in model_order]]]
    for dataset in dataset_order:
        method_order = list(MAIN_METHODS.keys())
        if args.include_target_labeled_baselines:
            method_order += list(TARGET_LABELED_METHODS.keys())
        method_order += ["Ours: Tiny Calibration"]
        for method_name in method_order:
            row_cells = [DATASET_DISPLAY_NAMES.get(dataset, dataset), method_name]
            for model_alias in model_order:
                metrics = aggregated.get((dataset, model_alias), {}).get(method_name)
                row_cells.append(_format_metrics(metrics) if metrics else "")
            markdown_lines.append("| " + " | ".join(row_cells) + " |")
            csv_rows.append(row_cells)

    appendix_lines = [
        "# Extended Benchmark Appendix Baselines",
        "",
        "| Dataset | Method | " + " | ".join(model_display_by_alias.get(alias, alias) for alias in model_order) + " |",
        "| --- | --- | " + " | ".join("---" for _ in model_order) + " |",
    ]
    appendix_rows: list[list[str]] = [["dataset", "method", *[model_display_by_alias.get(alias, alias) for alias in model_order]]]
    appendix_order = list(APPENDIX_METHODS.keys())
    for dataset in dataset_order:
        for method_name in appendix_order:
            row_cells = [DATASET_DISPLAY_NAMES.get(dataset, dataset), method_name]
            for model_alias in model_order:
                metrics = appendix_metrics.get((dataset, model_alias), {}).get(method_name)
                row_cells.append(_format_metrics(metrics) if metrics else "")
            appendix_lines.append("| " + " | ".join(row_cells) + " |")
            appendix_rows.append(row_cells)

    (output_dir / "extended_main_table.md").write_text("\n".join(markdown_lines) + "\n", encoding="utf-8")
    with (output_dir / "extended_main_table.csv").open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle).writerows(csv_rows)
    (output_dir / "extended_appendix_table.md").write_text("\n".join(appendix_lines) + "\n", encoding="utf-8")
    with (output_dir / "extended_appendix_table.csv").open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle).writerows(appendix_rows)
    (output_dir / "extended_main_table.json").write_text(
        json.dumps(
            {
                "manifest": str(args.manifest.resolve()),
                "k_shot": args.k_shot,
                "seeds": seeds,
                "cases": {
                    f"{dataset}::{model_alias}": metrics
                    for (dataset, model_alias), metrics in aggregated.items()
                },
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote main table to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
