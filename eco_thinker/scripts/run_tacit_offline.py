from __future__ import annotations

import argparse
import glob
from pathlib import Path

from eco_thinker.analysis.tacit_active import (
    evaluate_leave_one_environment,
    prediction_markdown,
    simulate_active_sweep,
    simulation_markdown,
)
from eco_thinker.analysis.tacit_features import (
    environment_fingerprints,
    filter_rows_by_environments,
    fingerprint_markdown,
    inventory_label_rows,
    inventory_markdown,
    inventory_prediction_rows,
    iter_example_fingerprints,
    label_rows_from_fixed_policy_predictions,
    load_jsonl,
    read_csv,
    write_csv,
    write_json,
    write_jsonl,
)


MIXED_PREDICTIONS = (
    "research/router_baselines/"
    "2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/"
    "source_target_predictions.jsonl"
)
MIXED_LABEL_GLOB = "research/local_validation/merged_labels_2026-03-30/*.labels.jsonl"
HOLDOUT_PREDICTIONS = (
    "research/router_baselines/"
    "2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/"
    "source_target_predictions.jsonl"
)
HOLDOUT_LABEL_GLOB = (
    "research/local_validation/logprob_holdout_smoke_2026-04-21_legacy_v2/labels/*.labels.jsonl"
)


def main() -> None:
    args = _parse_args()
    if args.preset == "main":
        _run_preset_main(args)
        return

    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    prediction_rows = _load_predictions(args.predictions)
    label_rows = _load_labels(args.label_glob)
    label_rows = _merge_prediction_traces(label_rows, prediction_rows)
    environments = {str(row.get("environment")) for row in prediction_rows} if prediction_rows else None
    if environments:
        label_rows = filter_rows_by_environments(label_rows, environments)

    if args.mode == "inventory":
        _run_inventory(output_dir, label_rows, prediction_rows)
    elif args.mode == "fingerprints":
        _run_fingerprints(output_dir, label_rows, args.lambda_value)
    elif args.mode == "predict-target-type":
        fingerprint_rows = read_csv(args.fingerprints)
        _run_prediction(output_dir, fingerprint_rows)
    elif args.mode == "active-anchors":
        _run_active(output_dir, label_rows, args, conservative=False)
    elif args.mode == "risk-control":
        _run_active(output_dir, label_rows, args, conservative=True)
    elif args.mode == "all":
        _run_all(output_dir, label_rows, prediction_rows, args)
    else:
        raise ValueError(f"unknown mode: {args.mode}")


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run offline TACIT analyses.")
    parser.add_argument("--mode", default="all")
    parser.add_argument("--preset", default=None)
    parser.add_argument("--predictions", type=Path, default=None)
    parser.add_argument("--label-glob", default=None)
    parser.add_argument("--fingerprints", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=Path("research/local_validation/tacit_2026-05-19"))
    parser.add_argument("--lambda-value", type=float, default=0.001)
    parser.add_argument("--k-values", default="1,2,4,8")
    parser.add_argument("--seeds", default="0,1,2,3,4,5,6,7,8,9")
    return parser.parse_args()


def _run_preset_main(args: argparse.Namespace) -> None:
    root = args.output_dir
    root.mkdir(parents=True, exist_ok=True)
    summaries: list[tuple[str, dict]] = []
    for name, predictions, label_glob in (
        ("mixed_main", MIXED_PREDICTIONS, MIXED_LABEL_GLOB),
        ("holdout", HOLDOUT_PREDICTIONS, HOLDOUT_LABEL_GLOB),
    ):
        out = root / name
        out.mkdir(parents=True, exist_ok=True)
        prediction_rows = _load_predictions(Path(predictions))
        label_rows = _merge_prediction_traces(_load_labels(label_glob), prediction_rows)
        label_rows = filter_rows_by_environments(
            label_rows,
            {str(row.get("environment")) for row in prediction_rows},
        )
        result = _run_all(out, label_rows, prediction_rows, args)
        summaries.append((name, result))
    _write_summary(root, summaries)


def _run_all(
    output_dir: Path,
    label_rows: list[dict],
    prediction_rows: list[dict],
    args: argparse.Namespace,
) -> dict:
    _run_inventory(output_dir, label_rows, prediction_rows)
    env_rows = _run_fingerprints(output_dir, label_rows, args.lambda_value)
    prediction_rows_out = _run_prediction(output_dir, env_rows)
    active_rows = _run_active(output_dir, label_rows, args, conservative=False)
    risk_rows = _run_active(output_dir, label_rows, args, conservative=True)
    return {
        "environment_count": len(env_rows),
        "prediction_rows": prediction_rows_out,
        "active_rows": active_rows,
        "risk_rows": risk_rows,
    }


def _run_inventory(output_dir: Path, label_rows: list[dict], prediction_rows: list[dict]) -> None:
    label_inventory = inventory_label_rows(label_rows, budgets=("b0", "b1"))
    prediction_inventory = inventory_prediction_rows(prediction_rows) if prediction_rows else None
    write_json(output_dir / "artifact_inventory.json", {
        "labels": label_inventory,
        "predictions": prediction_inventory,
    })
    (output_dir / "artifact_inventory.md").write_text(
        inventory_markdown(label_inventory, prediction_inventory),
        encoding="utf-8",
    )


def _run_fingerprints(output_dir: Path, label_rows: list[dict], lambda_value: float) -> list[dict]:
    example_rows = iter_example_fingerprints(label_rows, lambda_value=lambda_value)
    env_rows = environment_fingerprints(example_rows)
    write_jsonl(output_dir / "example_fingerprints.jsonl", example_rows)
    write_csv(output_dir / "environment_fingerprints.csv", env_rows)
    (output_dir / "fingerprint_report.md").write_text(
        fingerprint_markdown(env_rows),
        encoding="utf-8",
    )
    return env_rows


def _run_prediction(output_dir: Path, fingerprint_rows: list[dict]) -> list[dict]:
    rows = evaluate_leave_one_environment(fingerprint_rows)
    write_csv(output_dir / "target_type_prediction.csv", rows)
    (output_dir / "target_type_prediction.md").write_text(
        prediction_markdown(rows),
        encoding="utf-8",
    )
    return rows


def _run_active(
    output_dir: Path,
    label_rows: list[dict],
    args: argparse.Namespace,
    *,
    conservative: bool,
) -> list[dict]:
    k_values = _parse_ints(args.k_values)
    seeds = _parse_ints(args.seeds)
    rows = simulate_active_sweep(
        [row for row in label_rows if _has_b0_b1_utility(row)],
        k_values=k_values,
        seeds=seeds,
        conservative=conservative,
    )
    filename = "risk_control_results.csv" if conservative else "active_anchor_results.csv"
    report = "risk_control_report.md" if conservative else "active_anchor_report.md"
    title = "TACIT Risk-Control Results" if conservative else "TACIT Active Anchor Results"
    write_csv(output_dir / filename, rows)
    (output_dir / report).write_text(simulation_markdown(rows, title), encoding="utf-8")
    return rows


def _write_summary(root: Path, summaries: list[tuple[str, dict]]) -> None:
    lines = ["# TACIT Local Summary", ""]
    labels: list[str] = []
    for name, summary in summaries:
        pred_ok = _fingerprint_beats_scalar(summary["prediction_rows"])
        active_ok = _has_active_signal(summary["active_rows"])
        risk_ok = _has_risk_signal(summary["risk_rows"])
        if pred_ok and active_ok and risk_ok:
            status = "TACIT-positive"
        elif pred_ok:
            status = "TACIT-diagnostic-only"
        else:
            status = "TACIT-negative"
        labels.append(status)
        lines.append(f"## {name}")
        lines.append(f"- Status: `{status}`")
        lines.append(f"- Fingerprint signal: `{pred_ok}`")
        lines.append(f"- Active anchor signal: `{active_ok}`")
        lines.append(f"- Risk-control signal: `{risk_ok}`")
        lines.append("")
    final_status = "TACIT-positive" if all(label == "TACIT-positive" for label in labels) else (
        "TACIT-diagnostic-only" if any(label != "TACIT-negative" for label in labels) else "TACIT-negative"
    )
    lines.insert(2, f"Overall status: `{final_status}`")
    lines.insert(3, "")
    (root / "tacit_summary.md").write_text("\n".join(lines), encoding="utf-8")


def _fingerprint_beats_scalar(rows: list[dict]) -> bool:
    by_predictor: dict[str, list[bool]] = {}
    for row in rows:
        by_predictor.setdefault(str(row["predictor"]), []).append(bool(row["correct"]))
    if "fingerprint_nearest_centroid" not in by_predictor:
        return False
    fingerprint = sum(by_predictor["fingerprint_nearest_centroid"]) / len(by_predictor["fingerprint_nearest_centroid"])
    scalar_scores = [
        sum(values) / len(values)
        for predictor, values in by_predictor.items()
        if predictor != "fingerprint_nearest_centroid"
    ]
    return bool(scalar_scores and fingerprint > max(scalar_scores))


def _has_active_signal(rows: list[dict]) -> bool:
    return _selector_beats_random(rows, field="mean_utility") or _selector_beats_random(
        rows, field="mean_regret", lower_is_better=True
    )


def _has_risk_signal(rows: list[dict]) -> bool:
    random_over = _mean(
        row["over_escalation"]
        for row in rows
        if row["selector"] == "random" and int(row["k"]) <= 4
    )
    non_random_over = _mean(
        row["over_escalation"]
        for row in rows
        if row["selector"] != "random" and int(row["k"]) <= 4
    )
    return non_random_over < random_over


def _selector_beats_random(
    rows: list[dict],
    *,
    field: str,
    lower_is_better: bool = False,
) -> bool:
    random_values = [
        float(row[field])
        for row in rows
        if row["selector"] == "random" and int(row["k"]) <= 4
    ]
    other_values = [
        float(row[field])
        for row in rows
        if row["selector"] != "random" and int(row["k"]) <= 4
    ]
    if not random_values or not other_values:
        return False
    random_mean = sum(random_values) / len(random_values)
    other_mean = sum(other_values) / len(other_values)
    return other_mean < random_mean if lower_is_better else other_mean > random_mean


def _load_predictions(path: Path | None) -> list[dict]:
    if path is None:
        return []
    return load_jsonl(path)


def _load_labels(pattern: str | None) -> list[dict]:
    if not pattern:
        return []
    rows: list[dict] = []
    for raw_path in sorted(glob.glob(pattern)):
        rows.extend(load_jsonl(raw_path))
    return rows


def _merge_prediction_traces(label_rows: list[dict], prediction_rows: list[dict]) -> list[dict]:
    reconstructed = label_rows_from_fixed_policy_predictions(prediction_rows)
    by_key = {
        (str(row.get("environment")), str(row.get("example_id"))): row
        for row in label_rows
    }
    for row in reconstructed:
        by_key[(str(row.get("environment")), str(row.get("example_id")))] = row
    return list(by_key.values())


def _parse_ints(raw: str) -> list[int]:
    return [int(item.strip()) for item in raw.split(",") if item.strip()]


def _has_b0_b1_utility(row: dict) -> bool:
    values = row.get("utility_by_budget")
    return isinstance(values, dict) and "b0" in values and "b1" in values


def _mean(values) -> float:
    materialized = [1.0 if value else 0.0 for value in values]
    return sum(materialized) / len(materialized) if materialized else 0.0


if __name__ == "__main__":
    main()
