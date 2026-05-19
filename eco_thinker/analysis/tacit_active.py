from __future__ import annotations

import math
import random
from collections import defaultdict
from statistics import fmean, stdev
from typing import Iterable, Sequence


DEFAULT_FEATURES = (
    "mean_delta_acc_10",
    "mean_delta_cost_10",
    "fraction_b1_beats_b0",
    "fraction_accuracy_floor",
    "oracle_b0_rate",
    "mean_oracle_margin",
)


def label_environment_type(row: dict) -> str:
    if row.get("target_type_at_lambda") in {"b1_capture", "b0_fallback"}:
        return str(row["target_type_at_lambda"])
    return "b1_capture" if _float(row.get("mean_delta_u_10")) > 0 else "b0_fallback"


def evaluate_leave_one_environment(
    rows: Sequence[dict],
    *,
    features: Sequence[str] = DEFAULT_FEATURES,
) -> list[dict]:
    materialized = list(rows)
    results: list[dict] = []
    predictors = (
        "scalar_accuracy_floor",
        "scalar_oracle_b0_rate",
        "scalar_delta_u_sign",
        "fingerprint_nearest_centroid",
    )
    for test_row in materialized:
        train_rows = [
            row for row in materialized if row.get("environment") != test_row.get("environment")
        ]
        for predictor in predictors:
            prediction = _predict_type(predictor, train_rows, test_row, features)
            true_type = label_environment_type(test_row)
            results.append(
                {
                    "heldout_environment": test_row.get("environment"),
                    "predictor": predictor,
                    "prediction": prediction,
                    "true_type": true_type,
                    "correct": prediction == true_type,
                    "train_environment_count": len(train_rows),
                    "mean_delta_u_10": _float(test_row.get("mean_delta_u_10")),
                }
            )
    return results


def nearest_centroid_predict(
    train_rows: Sequence[dict],
    test_row: dict,
    features: Sequence[str] = DEFAULT_FEATURES,
) -> str:
    by_type: dict[str, list[dict]] = defaultdict(list)
    for row in train_rows:
        by_type[label_environment_type(row)].append(row)
    if not by_type:
        return "b0_fallback"

    test_vec = [_float(test_row.get(feature)) for feature in features]
    best_type = "b0_fallback"
    best_distance = float("inf")
    for target_type, items in by_type.items():
        centroid = [
            fmean(_float(item.get(feature)) for item in items)
            for feature in features
        ]
        distance = math.sqrt(sum((a - b) ** 2 for a, b in zip(test_vec, centroid)))
        if distance < best_distance:
            best_type = target_type
            best_distance = distance
    return best_type


def select_random_k(rows: Sequence[dict], k: int, seed: int = 0) -> list[dict]:
    materialized = list(rows)
    rng = random.Random(seed)
    if k >= len(materialized):
        return list(materialized)
    return rng.sample(materialized, k)


def select_margin_boundary_k(rows: Sequence[dict], k: int) -> list[dict]:
    return sorted(rows, key=lambda row: (abs(_example_gap(row)), str(row.get("example_id"))))[:k]


def select_high_signal_k(rows: Sequence[dict], k: int) -> list[dict]:
    return sorted(rows, key=lambda row: (-abs(_example_gap(row)), str(row.get("example_id"))))[:k]


def select_cluster_representative_k(rows: Sequence[dict], k: int) -> list[dict]:
    materialized = sorted(rows, key=lambda row: (_example_gap(row), str(row.get("example_id"))))
    if k >= len(materialized):
        return materialized
    if k <= 0:
        return []
    if k == 1:
        return [materialized[len(materialized) // 2]]
    selected: list[dict] = []
    for index in range(k):
        position = round(index * (len(materialized) - 1) / (k - 1))
        selected.append(materialized[position])
    return selected


def estimate_gap_from_anchors(anchor_rows: Sequence[dict]) -> float:
    gaps = [_example_gap(row) for row in anchor_rows]
    return fmean(gaps) if gaps else 0.0


def simulate_anchor_policy(
    rows: Sequence[dict],
    selected_rows: Sequence[dict],
    *,
    conservative: bool = False,
    z: float = 1.64,
) -> dict:
    selected_ids = {str(row.get("example_id")) for row in selected_rows}
    eval_rows = [row for row in rows if str(row.get("example_id")) not in selected_ids]
    if not eval_rows:
        eval_rows = list(rows)
    if conservative:
        selected_policy = risk_controlled_decision(selected_rows, z=z)
    else:
        selected_policy = "always_b1" if estimate_gap_from_anchors(selected_rows) > 0 else "always_b0"
    budget = "b1" if selected_policy == "always_b1" else "b0"
    utilities = [_budget_value(row, "utility_by_budget", budget) for row in eval_rows]
    regrets = [_budget_value(row, "regret_by_budget", budget) for row in eval_rows]
    accuracies = [_budget_value(row, "accuracy_by_budget", budget) for row in eval_rows]
    costs = [_budget_value(row, "cost_by_budget", budget) for row in eval_rows]
    true_gap = fmean(_example_gap(row) for row in rows) if rows else 0.0
    true_type = "b1_capture" if true_gap > 0 else "b0_fallback"
    return {
        "selected_policy": selected_policy,
        "anchor_count": len(selected_rows),
        "eval_count": len(eval_rows),
        "anchor_gap": estimate_gap_from_anchors(selected_rows),
        "true_gap": true_gap,
        "true_type": true_type,
        "sign_correct": (selected_policy == "always_b1") == (true_gap > 0),
        "over_escalation": selected_policy == "always_b1" and true_gap <= 0,
        "under_escalation": selected_policy == "always_b0" and true_gap > 0,
        "mean_utility": fmean(utilities) if utilities else 0.0,
        "mean_regret": fmean(regrets) if regrets else 0.0,
        "mean_accuracy": fmean(accuracies) if accuracies else 0.0,
        "mean_cost": fmean(costs) if costs else 0.0,
    }


def simulate_active_sweep(
    rows: Sequence[dict],
    *,
    k_values: Sequence[int],
    seeds: Sequence[int],
    conservative: bool = False,
) -> list[dict]:
    by_env: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_env[str(row.get("environment"))].append(row)

    results: list[dict] = []
    for environment, env_rows in sorted(by_env.items()):
        for k in k_values:
            for seed in seeds:
                random_rows = select_random_k(env_rows, k, seed=seed)
                metrics = simulate_anchor_policy(env_rows, random_rows, conservative=conservative)
                results.append(_simulation_record(environment, "random", k, seed, metrics))
            deterministic_selectors = {
                "margin_boundary": select_margin_boundary_k,
                "high_signal": select_high_signal_k,
                "cluster_representative": select_cluster_representative_k,
            }
            for name, selector in deterministic_selectors.items():
                selected = selector(env_rows, k)
                metrics = simulate_anchor_policy(env_rows, selected, conservative=conservative)
                results.append(_simulation_record(environment, name, k, -1, metrics))
    return results


def normal_lcb(mean: float, se: float, z: float = 1.64) -> float:
    return float(mean) - (float(z) * float(se))


def normal_ucb(mean: float, se: float, z: float = 1.64) -> float:
    return float(mean) + (float(z) * float(se))


def standard_error_gap(anchor_rows: Sequence[dict]) -> float:
    gaps = [_example_gap(row) for row in anchor_rows]
    if len(gaps) <= 1:
        return 0.0
    return stdev(gaps) / math.sqrt(len(gaps))


def risk_controlled_decision(anchor_rows: Sequence[dict], z: float = 1.64) -> str:
    mean = estimate_gap_from_anchors(anchor_rows)
    se = standard_error_gap(anchor_rows)
    if normal_lcb(mean, se, z=z) > 0:
        return "always_b1"
    if normal_ucb(mean, se, z=z) <= 0:
        return "always_b0"
    return "always_b0"


def prediction_markdown(rows: Sequence[dict]) -> str:
    lines = ["# TACIT Target-Type Prediction", ""]
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[str(row["predictor"])].append(row)
    lines.append("| Predictor | Cases | Accuracy |")
    lines.append("|---|---:|---:|")
    for predictor, items in sorted(grouped.items()):
        acc = fmean(1.0 if item["correct"] else 0.0 for item in items) if items else 0.0
        lines.append(f"| {predictor} | {len(items)} | {acc:.3f} |")
    lines.append("")
    lines.append("| Heldout | Predictor | Prediction | True | Correct |")
    lines.append("|---|---|---|---|---:|")
    for row in rows:
        lines.append(
            f"| {row['heldout_environment']} | {row['predictor']} | "
            f"{row['prediction']} | {row['true_type']} | {int(bool(row['correct']))} |"
        )
    lines.append("")
    return "\n".join(lines)


def simulation_markdown(rows: Sequence[dict], title: str) -> str:
    lines = [f"# {title}", ""]
    grouped: dict[tuple[str, int], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[(str(row["selector"]), int(row["k"]))].append(row)
    lines.append("| Selector | k | Utility | Regret | Sign Acc | Over-esc | Under-esc |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for (selector, k), items in sorted(grouped.items()):
        lines.append(
            f"| {selector} | {k} | {_avg(items, 'mean_utility'):.6f} | "
            f"{_avg(items, 'mean_regret'):.6f} | {_rate(items, 'sign_correct'):.3f} | "
            f"{_rate(items, 'over_escalation'):.3f} | {_rate(items, 'under_escalation'):.3f} |"
        )
    lines.append("")
    return "\n".join(lines)


def _predict_type(
    predictor: str,
    train_rows: Sequence[dict],
    test_row: dict,
    features: Sequence[str],
) -> str:
    if predictor == "scalar_accuracy_floor":
        return "b0_fallback" if _float(test_row.get("fraction_accuracy_floor")) >= 0.5 else "b1_capture"
    if predictor == "scalar_oracle_b0_rate":
        return "b0_fallback" if _float(test_row.get("oracle_b0_rate")) >= 0.5 else "b1_capture"
    if predictor == "scalar_delta_u_sign":
        return "b1_capture" if _float(test_row.get("mean_delta_u_10")) > 0 else "b0_fallback"
    if predictor == "fingerprint_nearest_centroid":
        return nearest_centroid_predict(train_rows, test_row, features)
    raise ValueError(f"unknown predictor: {predictor}")


def _simulation_record(
    environment: str,
    selector: str,
    k: int,
    seed: int,
    metrics: dict,
) -> dict:
    record = {
        "environment": environment,
        "selector": selector,
        "k": k,
        "seed": seed,
    }
    record.update(metrics)
    return record


def _example_gap(row: dict) -> float:
    if "delta_u_10" in row:
        return _float(row["delta_u_10"])
    utility = row.get("utility_by_budget", {})
    if isinstance(utility, dict):
        return _float(utility.get("b1")) - _float(utility.get("b0"))
    return 0.0


def _budget_value(row: dict, field: str, budget: str) -> float:
    values = row.get(field, {})
    if isinstance(values, dict):
        return _float(values.get(budget))
    if field == "regret_by_budget":
        gap = _example_gap(row)
        if budget == "b0":
            return max(gap, 0.0)
        return max(-gap, 0.0)
    return 0.0


def _float(value: object) -> float:
    if value in (None, ""):
        return 0.0
    return float(value)


def _avg(rows: Sequence[dict], field: str) -> float:
    return fmean(_float(row.get(field)) for row in rows) if rows else 0.0


def _rate(rows: Sequence[dict], field: str) -> float:
    return fmean(1.0 if row.get(field) else 0.0 for row in rows) if rows else 0.0
