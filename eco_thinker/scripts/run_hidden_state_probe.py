from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

import numpy as np

from eco_thinker.budgets import BudgetLevel
from eco_thinker.models.hf_adapter import HFCausalLMAdapter
from eco_thinker.scripts.run_router_baseline import (
    DEFAULT_ALLOWED_EXECUTION_MODES,
    _best_budget_within_enabled,
    _build_examples,
    _candidate_source_files_for_row,
    _expand_inputs,
    _load_raw_index,
    _localize_path,
    _pick_prompt_row,
    _read_jsonl,
    _select_budget_map,
)
from eco_thinker.policies import RouterExample


POLICY_NAME = "diffadapt_style_hidden_probe_b0_b1"


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Run a DiffAdapt-style source-trained hidden-state probe. This does "
            "not rerun generation; it pre-fills existing raw prompts and trains "
            "a small ridge probe on final-layer last-prompt-token states."
        )
    )
    parser.add_argument("inputs", nargs="+", help="Label JSONL files or glob patterns.")
    parser.add_argument("--model", required=True, help="HF model name used to prefill prompts.")
    parser.add_argument("--device", default="cuda:0")
    parser.add_argument("--torch-dtype", default="float16")
    parser.add_argument("--trust-remote-code", action="store_true")
    parser.add_argument("--source-environments", required=True)
    parser.add_argument("--target-environments", required=True)
    parser.add_argument(
        "--allowed-execution-modes",
        default=",".join(DEFAULT_ALLOWED_EXECUTION_MODES),
    )
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--ridge-alpha", type=float, default=10.0)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--max-examples",
        type=int,
        default=0,
        help="Optional debugging cap applied separately to source and target pairs.",
    )
    return parser.parse_args()


def _parse_env_set(raw: str) -> set[str]:
    return {item.strip() for item in raw.split(",") if item.strip()}


def _summarize_rows(rows: Sequence[dict[str, Any]]) -> dict[str, float]:
    if not rows:
        return {
            "count": 0.0,
            "mean_utility": 0.0,
            "mean_regret": 0.0,
            "mean_accuracy": 0.0,
            "mean_cost": 0.0,
            "oracle_match_rate": 0.0,
            "best_enabled_budget_accuracy": 0.0,
            "b1_rate": 0.0,
        }

    def mean(key: str) -> float:
        return float(sum(float(row[key]) for row in rows) / len(rows))

    return {
        "count": float(len(rows)),
        "mean_utility": mean("utility"),
        "mean_regret": mean("regret"),
        "mean_accuracy": mean("accuracy"),
        "mean_cost": mean("cost"),
        "oracle_match_rate": float(sum(bool(row["oracle_match"]) for row in rows) / len(rows)),
        "best_enabled_budget_accuracy": float(
            sum(bool(row["best_enabled_budget_correct"]) for row in rows) / len(rows)
        ),
        "b1_rate": float(
            sum(str(row["selected_budget"]) == BudgetLevel.B1.value for row in rows) / len(rows)
        ),
    }


def _load_examples(input_paths: Sequence[Path], allowed_execution_modes: set[str]) -> tuple[
    list[RouterExample],
    list[dict[str, Any]],
    dict[tuple[str, str, str, str], dict[str, Any]],
    list[str],
]:
    label_rows: list[dict[str, Any]] = []
    raw_source_files: list[str] = []
    for path in input_paths:
        localized = _localize_path(str(path))
        for row in _read_jsonl(localized):
            row["_label_path"] = str(localized)
            label_rows.append(row)
            raw_source_files.extend(_candidate_source_files_for_row(row))

    raw_index = _load_raw_index(raw_source_files)
    examples, metadata, warnings = _build_examples(
        label_rows,
        raw_index=raw_index,
        allowed_execution_modes=allowed_execution_modes,
    )
    return examples, metadata, raw_index, warnings


def _prompt_for_example(
    *,
    example: RouterExample,
    metadata: dict[str, Any],
    raw_index: dict[tuple[str, str, str, str], dict[str, Any]],
) -> str:
    source_file = str(metadata.get("source_raw_file", "") or "")
    row = _pick_prompt_row(
        raw_index,
        source_file,
        example.example_id,
        example.environment,
    )
    if row is None:
        raise RuntimeError(f"Missing raw prompt for {example.example_id} @ {example.environment}")
    return str(row.get("prompt", "") or "")


def _extract_hidden_vectors(
    *,
    adapter: HFCausalLMAdapter,
    prompts: Sequence[str],
    batch_size: int,
) -> np.ndarray:
    vectors: list[Sequence[float]] = []
    for start in range(0, len(prompts), batch_size):
        batch = list(prompts[start : start + batch_size])
        result = adapter.prefill(prompts=batch)
        vectors.extend(result.vectors)
    return np.asarray(vectors, dtype=np.float32)


def _fit_dual_ridge(
    train_x: np.ndarray,
    train_y: np.ndarray,
    *,
    ridge_alpha: float,
) -> dict[str, np.ndarray | float]:
    feature_mean = train_x.mean(axis=0)
    feature_scale = train_x.std(axis=0)
    feature_scale[feature_scale == 0.0] = 1.0
    train_x_norm = (train_x - feature_mean) / feature_scale
    target_mean = float(train_y.mean()) if train_y.size else 0.0
    centered_y = train_y - target_mean
    gram = train_x_norm @ train_x_norm.T
    regularizer = float(ridge_alpha) * np.eye(gram.shape[0], dtype=np.float32)
    dual_coef = np.linalg.solve(gram + regularizer, centered_y)
    weights = train_x_norm.T @ dual_coef
    return {
        "feature_mean": feature_mean,
        "feature_scale": feature_scale,
        "weights": weights,
        "bias": target_mean,
    }


def _predict(model: dict[str, np.ndarray | float], x_matrix: np.ndarray) -> np.ndarray:
    feature_mean = model["feature_mean"]
    feature_scale = model["feature_scale"]
    weights = model["weights"]
    bias = float(model["bias"])
    assert isinstance(feature_mean, np.ndarray)
    assert isinstance(feature_scale, np.ndarray)
    assert isinstance(weights, np.ndarray)
    return ((x_matrix - feature_mean) / feature_scale) @ weights + bias


def _tune_threshold(
    examples: Sequence[RouterExample],
    scores: Sequence[float],
) -> float:
    if not examples:
        return float("inf")

    candidates = {round(float(score), 6) for score in scores}
    if candidates:
        candidates.add(min(candidates) - 1e-6)
        candidates.add(max(candidates) + 1e-6)
    else:
        candidates.add(float("inf"))

    best_threshold = float("inf")
    best_score = (float("-inf"), float("-inf"), float("-inf"))
    for threshold in sorted(candidates):
        utilities: list[float] = []
        regrets: list[float] = []
        costs: list[float] = []
        for example, score in zip(examples, scores):
            selected_budget = BudgetLevel.B1 if float(score) >= threshold else BudgetLevel.B0
            utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
            regrets.append(
                max(
                    0.0,
                    float(example.utility_by_budget.get(example.oracle_budget, 0.0))
                    - float(example.utility_by_budget.get(selected_budget, 0.0)),
                )
            )
            costs.append(float(example.cost_by_budget.get(selected_budget, 0.0)))
        metric = (
            float(sum(utilities) / len(utilities)),
            -float(sum(regrets) / len(regrets)),
            -float(sum(costs) / len(costs)),
        )
        if metric > best_score:
            best_score = metric
            best_threshold = float(threshold)
    return best_threshold


def _evaluate(
    *,
    examples: Sequence[RouterExample],
    scores: Sequence[float],
    threshold: float,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)
    for example, score in zip(examples, scores):
        selected_budget = BudgetLevel.B1 if float(score) >= threshold else BudgetLevel.B0
        target_best_enabled_budget = _best_budget_within_enabled(
            example.utility_by_budget,
            enabled_budgets,
        )
        rows.append(
            {
                "policy": POLICY_NAME,
                "example_id": example.example_id,
                "environment": example.environment,
                "task": example.task,
                "model": example.model,
                "target_best_enabled_budget": target_best_enabled_budget.value,
                "selected_budget": selected_budget.value,
                "oracle_budget": example.oracle_budget.value,
                "utility": _select_budget_map(example.utility_by_budget, selected_budget),
                "regret": max(
                    0.0,
                    _select_budget_map(example.utility_by_budget, example.oracle_budget)
                    - _select_budget_map(example.utility_by_budget, selected_budget),
                ),
                "accuracy": _select_budget_map(example.accuracy_by_budget, selected_budget),
                "cost": _select_budget_map(example.cost_by_budget, selected_budget),
                "oracle_match": selected_budget == example.oracle_budget,
                "best_enabled_budget_correct": selected_budget == target_best_enabled_budget,
                "predicted_delta_u_b1_minus_b0": float(score),
                "threshold": float(threshold),
                "note": (
                    f"diffadapt_style_hidden_probe:{selected_budget.value}:"
                    f"delta_hat={float(score):.3f}:threshold={float(threshold):.3f}"
                ),
            }
        )
    return rows


def _write_report(
    *,
    output_path: Path,
    summary: dict[str, Any],
) -> None:
    target = summary["target_summary"]
    lines = [
        "# DiffAdapt-Style Hidden-State Probe",
        "",
        "This is a transparent approximation, not an official DiffAdapt reproduction.",
        "It uses final-layer last-prompt-token hidden states from a prefill-only forward pass.",
        "",
        "## Result",
        "",
        "| Policy | Count | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Best Enabled Acc | B1 Rate |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        (
            f"| {POLICY_NAME} | {target['count']:.0f} | "
            f"{target['mean_utility']:.3f} | {target['mean_regret']:.3f} | "
            f"{target['mean_accuracy']:.3f} | {target['mean_cost']:.1f} | "
            f"{target['oracle_match_rate']:.3f} | "
            f"{target['best_enabled_budget_accuracy']:.3f} | {target['b1_rate']:.3f} |"
        ),
        "",
        "## Boundary",
        "",
        "- Source-only ridge probe on hidden states.",
        "- Selects B0 vs B1; it does not implement DiffAdapt's full Easy/Normal/Hard strategy family.",
        "- Does not use layer search, reasoning-trace entropy, or generation-time dynamic control.",
    ]
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = _parse_args()
    input_paths = _expand_inputs(args.inputs)
    if not input_paths:
        print("No label files found.")
        return 1

    source_environments = sorted(_parse_env_set(args.source_environments))
    target_environments = sorted(_parse_env_set(args.target_environments))
    if not source_environments or not target_environments:
        print("Both source and target environments are required.")
        return 1

    allowed_execution_modes = {
        item.strip().lower()
        for item in args.allowed_execution_modes.split(",")
        if item.strip()
    }
    examples, metadata, raw_index, warnings = _load_examples(input_paths, allowed_execution_modes)
    pairs = list(zip(examples, metadata))
    source_pairs = [pair for pair in pairs if pair[0].environment in source_environments]
    target_pairs = [pair for pair in pairs if pair[0].environment in target_environments]
    if args.max_examples > 0:
        source_pairs = source_pairs[: args.max_examples]
        target_pairs = target_pairs[: args.max_examples]
    if not source_pairs:
        print("No source examples remained after filtering.")
        return 1
    if not target_pairs:
        print("No target examples remained after filtering.")
        return 1

    train_examples = [pair[0] for pair in source_pairs]
    target_examples = [pair[0] for pair in target_pairs]
    train_prompts = [
        _prompt_for_example(example=example, metadata=meta, raw_index=raw_index)
        for example, meta in source_pairs
    ]
    target_prompts = [
        _prompt_for_example(example=example, metadata=meta, raw_index=raw_index)
        for example, meta in target_pairs
    ]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    adapter = HFCausalLMAdapter.from_pretrained(
        model_name=args.model,
        device=args.device,
        trust_remote_code=bool(args.trust_remote_code),
        torch_dtype=args.torch_dtype,
    )
    train_x = _extract_hidden_vectors(
        adapter=adapter,
        prompts=train_prompts,
        batch_size=max(1, int(args.batch_size)),
    )
    target_x = _extract_hidden_vectors(
        adapter=adapter,
        prompts=target_prompts,
        batch_size=max(1, int(args.batch_size)),
    )
    train_y = np.asarray(
        [
            float(example.utility_by_budget.get(BudgetLevel.B1, 0.0))
            - float(example.utility_by_budget.get(BudgetLevel.B0, 0.0))
            for example in train_examples
        ],
        dtype=np.float32,
    )

    probe = _fit_dual_ridge(train_x, train_y, ridge_alpha=float(args.ridge_alpha))
    train_scores = _predict(probe, train_x)
    target_scores = _predict(probe, target_x)
    threshold = _tune_threshold(train_examples, train_scores.tolist())
    train_rows = _evaluate(examples=train_examples, scores=train_scores.tolist(), threshold=threshold)
    target_rows = _evaluate(examples=target_examples, scores=target_scores.tolist(), threshold=threshold)

    predictions_path = args.output_dir / "hidden_state_probe_predictions.jsonl"
    with predictions_path.open("w", encoding="utf-8") as handle:
        for row in target_rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    np.savez_compressed(
        args.output_dir / "hidden_state_probe_features.npz",
        train_x=train_x,
        target_x=target_x,
        train_scores=train_scores.astype(np.float32),
        target_scores=target_scores.astype(np.float32),
        train_example_ids=np.asarray([example.example_id for example in train_examples]),
        target_example_ids=np.asarray([example.example_id for example in target_examples]),
    )

    summary = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "policy": POLICY_NAME,
        "model": args.model,
        "device": args.device,
        "torch_dtype": args.torch_dtype,
        "feature": "final_layer_last_prompt_token",
        "target": "delta_u_b1_minus_b0",
        "ridge_alpha": float(args.ridge_alpha),
        "threshold": float(threshold),
        "source_environments": source_environments,
        "target_environments": target_environments,
        "source_example_count": len(train_examples),
        "target_example_count": len(target_examples),
        "source_environment_counts": dict(Counter(example.environment for example in train_examples)),
        "target_environment_counts": dict(Counter(example.environment for example in target_examples)),
        "warnings": warnings,
        "train_summary": _summarize_rows(train_rows),
        "target_summary": _summarize_rows(target_rows),
        "artifacts": {
            "predictions": str(predictions_path),
            "features": str(args.output_dir / "hidden_state_probe_features.npz"),
        },
    }
    (args.output_dir / "hidden_state_probe_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    _write_report(output_path=args.output_dir / "hidden_state_probe_report.md", summary=summary)

    target_summary = summary["target_summary"]
    print("hidden-state probe complete")
    print(f"- source_examples: {len(train_examples)}")
    print(f"- target_examples: {len(target_examples)}")
    print(f"- threshold: {threshold:.6f}")
    print(
        "- target: "
        f"utility={target_summary['mean_utility']:.3f}, "
        f"regret={target_summary['mean_regret']:.3f}, "
        f"acc={target_summary['mean_accuracy']:.3f}, "
        f"cost={target_summary['mean_cost']:.1f}, "
        f"b1_rate={target_summary['b1_rate']:.3f}"
    )
    print(f"- output_dir: {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

