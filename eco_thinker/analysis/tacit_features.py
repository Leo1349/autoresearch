from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import fmean
from typing import Iterable, Sequence


DEFAULT_BUDGETS = ("b0", "b1")
OPTIONAL_FIELDS = (
    "oracle_budget",
    "oracle_margin",
    "target",
    "parsed_target",
    "log_prob_by_budget",
    "mean_log_prob_by_budget",
)


def load_jsonl(path: str | Path) -> list[dict]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def write_json(path: str | Path, payload: object) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def write_jsonl(path: str | Path, rows: Iterable[dict]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with Path(path).open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(path: str | Path, rows: Sequence[dict]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        Path(path).write_text("", encoding="utf-8")
        return
    fieldnames: list[str] = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: str | Path) -> list[dict]:
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return [dict(row) for row in csv.DictReader(handle)]


def has_budget_trace(row: dict, budgets: tuple[str, ...] = DEFAULT_BUDGETS) -> bool:
    for field in ("utility_by_budget", "cost_by_budget", "accuracy_by_budget"):
        values = row.get(field)
        if not isinstance(values, dict):
            return False
        if any(budget not in values for budget in budgets):
            return False
    return True


def inventory_label_rows(
    rows: Iterable[dict],
    budgets: tuple[str, ...] = DEFAULT_BUDGETS,
) -> dict:
    materialized = list(rows)
    by_env: dict[str, dict[str, float | int]] = defaultdict(
        lambda: {"rows": 0, "complete_rows": 0, "complete_coverage_rate": 0.0}
    )
    complete_rows = 0
    for row in materialized:
        environment = str(row.get("environment", "UNKNOWN"))
        by_env[environment]["rows"] = int(by_env[environment]["rows"]) + 1
        if has_budget_trace(row, budgets):
            complete_rows += 1
            by_env[environment]["complete_rows"] = int(by_env[environment]["complete_rows"]) + 1

    for stats in by_env.values():
        rows_count = int(stats["rows"])
        stats["complete_coverage_rate"] = (
            float(stats["complete_rows"]) / rows_count if rows_count else 0.0
        )

    return {
        "budgets": list(budgets),
        "total_rows": len(materialized),
        "complete_rows": complete_rows,
        "overall_complete_coverage_rate": complete_rows / len(materialized)
        if materialized
        else 0.0,
        "environments": dict(sorted(by_env.items())),
        "available_optional_fields": {
            field: any(field in row for row in materialized) for field in OPTIONAL_FIELDS
        },
    }


def inventory_prediction_rows(rows: Iterable[dict]) -> dict:
    materialized = list(rows)
    by_env: dict[str, int] = defaultdict(int)
    by_policy: dict[str, int] = defaultdict(int)
    label_files: set[str] = set()
    for row in materialized:
        by_env[str(row.get("environment", "UNKNOWN"))] += 1
        by_policy[str(row.get("policy", "UNKNOWN"))] += 1
        if row.get("source_label_file"):
            label_files.add(str(row["source_label_file"]))
    return {
        "total_rows": len(materialized),
        "environments": dict(sorted(by_env.items())),
        "policies": dict(sorted(by_policy.items())),
        "source_label_file_count": len(label_files),
        "source_label_files": sorted(label_files),
    }


def label_rows_from_fixed_policy_predictions(rows: Iterable[dict]) -> list[dict]:
    grouped: dict[tuple[str, str], dict[str, dict]] = defaultdict(dict)
    base_rows: dict[tuple[str, str], dict] = {}
    for row in rows:
        budget = _fixed_policy_budget(row)
        if budget is None:
            continue
        key = (str(row.get("environment", "")), str(row.get("example_id", "")))
        grouped[key][budget] = row
        base_rows.setdefault(key, row)

    label_rows: list[dict] = []
    for key, by_budget in sorted(grouped.items()):
        if "b0" not in by_budget or "b1" not in by_budget:
            continue
        base = base_rows[key]
        budget_order = [budget for budget in ("b0", "b1", "b2") if budget in by_budget]
        utility_by_budget = {
            budget: _as_float(by_budget[budget].get("utility")) for budget in budget_order
        }
        cost_by_budget = {
            budget: _as_float(by_budget[budget].get("cost")) for budget in budget_order
        }
        accuracy_by_budget = {
            budget: _as_float(by_budget[budget].get("accuracy")) for budget in budget_order
        }
        regret_by_budget = {
            budget: _as_float(by_budget[budget].get("regret", 0.0)) for budget in budget_order
        }
        best_budget = max(budget_order, key=lambda budget: utility_by_budget[budget])
        sorted_utilities = sorted(utility_by_budget.values(), reverse=True)
        oracle_margin = (
            sorted_utilities[0] - sorted_utilities[1]
            if len(sorted_utilities) > 1
            else sorted_utilities[0]
        )
        label_rows.append(
            {
                "example_id": key[1],
                "environment": key[0],
                "task": base.get("task"),
                "model": base.get("model"),
                "target": base.get("target"),
                "parsed_target": base.get("parsed_target"),
                "budget_order": budget_order,
                "utility_by_budget": utility_by_budget,
                "cost_by_budget": cost_by_budget,
                "accuracy_by_budget": accuracy_by_budget,
                "regret_by_budget": regret_by_budget,
                "oracle_budget": base.get("oracle_budget", best_budget),
                "oracle_margin": _round(_as_float(base.get("oracle_margin", oracle_margin))),
                "source": "fixed_policy_predictions",
            }
        )
    return label_rows


def filter_rows_by_environments(rows: Iterable[dict], environments: set[str] | None) -> list[dict]:
    materialized = list(rows)
    if not environments:
        return materialized
    return [row for row in materialized if str(row.get("environment")) in environments]


def example_fingerprint(row: dict, lambda_value: float = 0.001) -> dict:
    if not has_budget_trace(row, ("b0", "b1")):
        raise ValueError("row does not contain complete b0/b1 budget traces")

    utility = row["utility_by_budget"]
    accuracy = row["accuracy_by_budget"]
    cost = row["cost_by_budget"]
    u0 = _as_float(utility["b0"])
    u1 = _as_float(utility["b1"])
    a0 = _as_float(accuracy["b0"])
    a1 = _as_float(accuracy["b1"])
    c0 = _as_float(cost["b0"])
    c1 = _as_float(cost["b1"])
    delta_u_10 = u1 - u0
    delta_acc_10 = a1 - a0
    delta_cost_10 = c1 - c0

    has_b2 = has_budget_trace(row, ("b1", "b2"))
    u2 = _as_float(utility["b2"]) if has_b2 else None
    a2 = _as_float(accuracy["b2"]) if has_b2 else None
    c2 = _as_float(cost["b2"]) if has_b2 else None
    delta_u_21 = None if u2 is None else u2 - u1
    delta_acc_21 = None if a2 is None else a2 - a1
    delta_cost_21 = None if c2 is None else c2 - c1

    max_acc_01 = max(a0, a1)
    record = {
        "example_id": str(row.get("example_id", "")),
        "environment": str(row.get("environment", "")),
        "task": row.get("task"),
        "model": row.get("model"),
        "target": row.get("target"),
        "parsed_target": row.get("parsed_target"),
        "complete_b0_b1": True,
        "complete_b0_b1_b2": bool(has_b2),
        "utility_b0": _round(u0),
        "utility_b1": _round(u1),
        "utility_b2": None if u2 is None else _round(u2),
        "accuracy_b0": _round(a0),
        "accuracy_b1": _round(a1),
        "accuracy_b2": None if a2 is None else _round(a2),
        "cost_b0": _round(c0),
        "cost_b1": _round(c1),
        "cost_b2": None if c2 is None else _round(c2),
        "delta_u_10": _round(delta_u_10),
        "delta_u_21": None if delta_u_21 is None else _round(delta_u_21),
        "delta_acc_10": _round(delta_acc_10),
        "delta_acc_21": None if delta_acc_21 is None else _round(delta_acc_21),
        "delta_cost_10": _round(delta_cost_10),
        "delta_cost_21": None if delta_cost_21 is None else _round(delta_cost_21),
        "lambda_flip_10": None
        if delta_cost_10 <= 0
        else _round(delta_acc_10 / delta_cost_10),
        "delta_u_recomputed_at_lambda": _round(delta_acc_10 - (lambda_value * delta_cost_10)),
        "b1_beats_b0": delta_u_10 > 1e-12,
        "b2_beats_b1": False if delta_u_21 is None else delta_u_21 > 1e-12,
        "accuracy_floor": max_acc_01 <= 0.05,
        "oracle_budget": row.get("oracle_budget"),
        "oracle_margin": _round(_as_float(row.get("oracle_margin", 0.0))),
        "budget_curve_shape": _curve_shape(delta_u_10, delta_u_21),
    }
    record.update(_optional_budget_gap(row, "log_prob_by_budget", "delta_log_prob_10"))
    record.update(_optional_budget_gap(row, "mean_log_prob_by_budget", "delta_mean_log_prob_10"))
    return record


def iter_example_fingerprints(
    label_rows: Iterable[dict],
    lambda_value: float = 0.001,
) -> list[dict]:
    features: list[dict] = []
    for row in label_rows:
        if has_budget_trace(row, ("b0", "b1")):
            features.append(example_fingerprint(row, lambda_value=lambda_value))
    return features


def environment_fingerprints(example_features: Iterable[dict]) -> list[dict]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in example_features:
        grouped[str(row["environment"])].append(row)

    records: list[dict] = []
    for environment, rows in sorted(grouped.items()):
        oracle_counts = {
            "b0": sum(1 for row in rows if row.get("oracle_budget") == "b0"),
            "b1": sum(1 for row in rows if row.get("oracle_budget") == "b1"),
            "b2": sum(1 for row in rows if row.get("oracle_budget") == "b2"),
        }
        n = len(rows)
        mean_delta_u = _mean(row["delta_u_10"] for row in rows)
        records.append(
            {
                "environment": environment,
                "n_examples": n,
                "complete_budget_coverage_rate": _mean(
                    1.0 if row.get("complete_b0_b1") else 0.0 for row in rows
                ),
                "complete_b2_coverage_rate": _mean(
                    1.0 if row.get("complete_b0_b1_b2") else 0.0 for row in rows
                ),
                "mean_delta_u_10": _round(mean_delta_u),
                "mean_delta_acc_10": _round(_mean(row["delta_acc_10"] for row in rows)),
                "mean_delta_cost_10": _round(_mean(row["delta_cost_10"] for row in rows)),
                "fraction_b1_beats_b0": _round(
                    _mean(1.0 if row["b1_beats_b0"] else 0.0 for row in rows)
                ),
                "fraction_b2_beats_b1": _round(
                    _mean(1.0 if row["b2_beats_b1"] else 0.0 for row in rows)
                ),
                "fraction_accuracy_floor": _round(
                    _mean(1.0 if row["accuracy_floor"] else 0.0 for row in rows)
                ),
                "oracle_b0_rate": _round(oracle_counts["b0"] / n if n else 0.0),
                "oracle_b1_rate": _round(oracle_counts["b1"] / n if n else 0.0),
                "oracle_b2_rate": _round(oracle_counts["b2"] / n if n else 0.0),
                "mean_oracle_margin": _round(_mean(row.get("oracle_margin", 0.0) for row in rows)),
                "target_type_at_lambda": "b1_capture"
                if mean_delta_u > 1e-12
                else "b0_fallback",
            }
        )
    return records


def inventory_markdown(label_inventory: dict, prediction_inventory: dict | None = None) -> str:
    lines = ["# TACIT Artifact Inventory", ""]
    lines.append("## Label Rows")
    lines.append(f"- Total rows: `{label_inventory['total_rows']}`")
    lines.append(f"- Complete rows: `{label_inventory['complete_rows']}`")
    lines.append(
        f"- Complete coverage rate: `{label_inventory['overall_complete_coverage_rate']:.3f}`"
    )
    lines.append("")
    lines.append("| Environment | Rows | Complete | Coverage |")
    lines.append("|---|---:|---:|---:|")
    for env, stats in label_inventory["environments"].items():
        lines.append(
            f"| {env} | {stats['rows']} | {stats['complete_rows']} | "
            f"{float(stats['complete_coverage_rate']):.3f} |"
        )
    if prediction_inventory is not None:
        lines.append("")
        lines.append("## Prediction Rows")
        lines.append(f"- Total rows: `{prediction_inventory['total_rows']}`")
        lines.append(f"- Source label files: `{prediction_inventory['source_label_file_count']}`")
        lines.append("")
        lines.append("| Policy | Rows |")
        lines.append("|---|---:|")
        for policy, count in prediction_inventory["policies"].items():
            lines.append(f"| {policy} | {count} |")
    lines.append("")
    return "\n".join(lines)


def fingerprint_markdown(environment_rows: Sequence[dict]) -> str:
    lines = ["# TACIT Fingerprint Report", ""]
    lines.append("| Environment | N | mean Delta u b1-b0 | b1-beats-b0 | floor rate | type |")
    lines.append("|---|---:|---:|---:|---:|---|")
    for row in environment_rows:
        lines.append(
            f"| {row['environment']} | {row['n_examples']} | "
            f"{float(row['mean_delta_u_10']):.6f} | "
            f"{float(row['fraction_b1_beats_b0']):.3f} | "
            f"{float(row['fraction_accuracy_floor']):.3f} | "
            f"{row['target_type_at_lambda']} |"
        )
    lines.append("")
    return "\n".join(lines)


def _optional_budget_gap(row: dict, field: str, output_name: str) -> dict[str, float | None]:
    values = row.get(field)
    if not isinstance(values, dict) or "b0" not in values or "b1" not in values:
        return {output_name: None}
    return {output_name: _round(_as_float(values["b1"]) - _as_float(values["b0"]))}


def _fixed_policy_budget(row: dict) -> str | None:
    policy = str(row.get("policy", ""))
    if policy == "always_b0":
        return "b0"
    if policy == "always_b1":
        return "b1"
    if policy == "always_b2":
        return "b2"
    note = str(row.get("note", ""))
    if note == "fixed:b0":
        return "b0"
    if note == "fixed:b1":
        return "b1"
    if note == "fixed:b2":
        return "b2"
    return None


def _curve_shape(delta_u_10: float, delta_u_21: float | None) -> str:
    eps = 1e-12
    if delta_u_10 > eps:
        if delta_u_21 is not None and delta_u_21 < -eps:
            return "capture"
        return "capture"
    if abs(delta_u_10) <= 0.01:
        return "boundary"
    if delta_u_21 is not None and delta_u_21 > eps:
        return "overthinking"
    return "fallback"


def _mean(values: Iterable[float | int | None]) -> float:
    materialized = [float(value) for value in values if value is not None]
    return float(fmean(materialized)) if materialized else 0.0


def _as_float(value: object) -> float:
    if value is None:
        return 0.0
    return float(value)


def _round(value: float) -> float:
    rounded = round(float(value), 6)
    return 0.0 if rounded == -0.0 else rounded
