from __future__ import annotations

import math
import random
from collections import defaultdict
from statistics import fmean, stdev
from typing import Iterable, Sequence


DEFAULT_Z = 1.64


def estimate_audited_delta(
    rows: Sequence[dict],
    *,
    anchor_ids: set[str],
    proxy_field: str | None = "proxy",
    audit_ratio_threshold: float = 1.0,
    z: float = DEFAULT_Z,
    decision_rule: str = "ci",
) -> dict:
    materialized = [_normalize_row(row) for row in rows if _has_gap(row)]
    if not materialized:
        raise ValueError("no rows with b0/b1 utility gaps")

    anchors = [row for row in materialized if str(row.get("example_id")) in anchor_ids]
    if not anchors:
        raise ValueError("no anchor rows selected")

    anchor_gaps = [_gap(row) for row in anchors]
    target_only_mean = _mean(anchor_gaps)
    target_variance = _sample_variance(anchor_gaps)
    target_se = _standard_error(anchor_gaps)

    proxy_available = _proxy_available(materialized, anchors, proxy_field)
    proxy_pool_mean = None
    residual_mean = None
    residual_variance = None
    audit_variance_ratio = None
    proxy_estimate = None
    proxy_se = None
    proxy_used = False

    if proxy_available and proxy_field is not None:
        proxy_pool_values = [_float(row[proxy_field]) for row in materialized]
        anchor_proxy_values = [_float(row[proxy_field]) for row in anchors]
        residuals = [
            gap - proxy_value
            for gap, proxy_value in zip(anchor_gaps, anchor_proxy_values)
        ]
        proxy_pool_mean = _mean(proxy_pool_values)
        residual_mean = _mean(residuals)
        residual_variance = _sample_variance(residuals)
        audit_variance_ratio = _variance_ratio(residual_variance, target_variance)
        proxy_estimate = proxy_pool_mean + residual_mean
        proxy_se = _standard_error(residuals)
        proxy_used = _audit_accepts(
            residual_variance,
            target_variance,
            audit_ratio_threshold=audit_ratio_threshold,
        )

    estimate = proxy_estimate if proxy_used and proxy_estimate is not None else target_only_mean
    se = proxy_se if proxy_used and proxy_se is not None else target_se
    ci_low = estimate - (z * se)
    ci_high = estimate + (z * se)
    true_gap = _mean(_gap(row) for row in materialized)
    selected_policy = (
        point_decision(mean=estimate)
        if decision_rule == "point"
        else conservative_decision(mean=estimate, se=se, z=z)
    )

    return {
        "anchor_count": len(anchors),
        "pool_count": len(materialized),
        "proxy_field": proxy_field or "target_only",
        "decision_rule": decision_rule,
        "proxy_available": proxy_available,
        "proxy_used": proxy_used,
        "target_only_mean": _round(target_only_mean),
        "target_only_se": _round(target_se),
        "target_variance": _round(target_variance),
        "proxy_pool_mean": None if proxy_pool_mean is None else _round(proxy_pool_mean),
        "residual_mean": None if residual_mean is None else _round(residual_mean),
        "residual_variance": None if residual_variance is None else _round(residual_variance),
        "audit_variance_ratio": None
        if audit_variance_ratio is None
        else _round(audit_variance_ratio),
        "estimate": _round(estimate),
        "se": _round(se),
        "ci_low": _round(ci_low),
        "ci_high": _round(ci_high),
        "ci_width": _round(ci_high - ci_low),
        "selected_policy": selected_policy,
        "true_gap": _round(true_gap),
        "sign_correct": (selected_policy == "always_b1") == (true_gap > 0),
    }


def conservative_decision(*, mean: float, se: float, z: float = DEFAULT_Z) -> str:
    return "always_b1" if (float(mean) - (float(z) * float(se))) > 0 else "always_b0"


def point_decision(*, mean: float) -> str:
    return "always_b1" if float(mean) > 0 else "always_b0"


def simulate_pac_delta(
    rows: Sequence[dict],
    *,
    k_values: Sequence[int],
    seeds: Sequence[int],
    proxy_fields: Sequence[str],
    audit_ratio_threshold: float = 1.0,
    z: float = DEFAULT_Z,
) -> list[dict]:
    by_env: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        if _has_gap(row):
            by_env[str(row.get("environment", "UNKNOWN"))].append(_normalize_row(row))

    records: list[dict] = []
    for environment, env_rows in sorted(by_env.items()):
        env_rows = sorted(env_rows, key=lambda row: str(row.get("example_id")))
        true_gap = _mean(_gap(row) for row in env_rows)
        for proxy_field in proxy_fields:
            for k in k_values:
                if k <= 0 or k > len(env_rows):
                    continue
                for seed in seeds:
                    anchor_ids = _sample_anchor_ids(env_rows, k, seed)
                    decision_rule = "point" if proxy_field == "target_only_point" else "ci"
                    effective_proxy_field = None if proxy_field in {"target_only", "target_only_point"} else proxy_field
                    estimate = estimate_audited_delta(
                        env_rows,
                        anchor_ids=anchor_ids,
                        proxy_field=effective_proxy_field,
                        audit_ratio_threshold=audit_ratio_threshold,
                        z=z,
                        decision_rule=decision_rule,
                    )
                    eval_rows = [
                        row for row in env_rows if str(row.get("example_id")) not in anchor_ids
                    ]
                    if not eval_rows:
                        eval_rows = list(env_rows)
                    selected_budget = "b1" if estimate["selected_policy"] == "always_b1" else "b0"
                    target_type = "b1_capture" if true_gap > 0 else "b0_fallback"
                    over_escalation = selected_budget == "b1" and true_gap <= 0
                    under_escalation = selected_budget == "b0" and true_gap > 0
                    record = {
                        "environment": environment,
                        "proxy_field": proxy_field,
                        "k": k,
                        "seed": seed,
                        "anchor_count": len(anchor_ids),
                        "eval_count": len(eval_rows),
                        "true_gap": _round(true_gap),
                        "target_type": target_type,
                        "over_escalation": over_escalation,
                        "under_escalation": under_escalation,
                        "mean_utility": _round(
                            _mean(_budget_value(row, "utility_by_budget", selected_budget) for row in eval_rows)
                        ),
                        "mean_regret": _round(
                            _mean(_budget_value(row, "regret_by_budget", selected_budget) for row in eval_rows)
                        ),
                        "mean_accuracy": _round(
                            _mean(_budget_value(row, "accuracy_by_budget", selected_budget) for row in eval_rows)
                        ),
                        "mean_cost": _round(
                            _mean(_budget_value(row, "cost_by_budget", selected_budget) for row in eval_rows)
                        ),
                    }
                    record.update(estimate)
                    record["proxy_field"] = proxy_field
                    records.append(record)
    return records


def summary_markdown(rows: Sequence[dict], title: str = "PAC-Delta Offline Summary") -> str:
    lines = [f"# {title}", ""]
    lines.append("| Proxy | k | Cases | Utility | Regret | Sign Acc | Proxy Use | CI Width |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    grouped: dict[tuple[str, int], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[(str(row["proxy_field"]), int(row["k"]))].append(row)
    for (proxy_field, k), items in sorted(grouped.items()):
        lines.append(
            f"| {proxy_field} | {k} | {len(items)} | "
            f"{_avg(items, 'mean_utility'):.6f} | "
            f"{_avg(items, 'mean_regret'):.6f} | "
            f"{_rate(items, 'sign_correct'):.3f} | "
            f"{_rate(items, 'proxy_used'):.3f} | "
            f"{_avg(items, 'ci_width'):.6f} |"
        )
    lines.append("")
    return "\n".join(lines)


def _sample_anchor_ids(rows: Sequence[dict], k: int, seed: int) -> set[str]:
    rng = random.Random(seed)
    example_ids = [str(row.get("example_id")) for row in rows]
    return set(rng.sample(example_ids, k))


def _has_gap(row: dict) -> bool:
    utility = row.get("utility_by_budget")
    return isinstance(utility, dict) and "b0" in utility and "b1" in utility


def _normalize_row(row: dict) -> dict:
    normalized = dict(row)
    normalized.setdefault("example_id", str(len(normalized)))
    return normalized


def _gap(row: dict) -> float:
    utility = row.get("utility_by_budget", {})
    return _float(utility.get("b1")) - _float(utility.get("b0"))


def _budget_value(row: dict, field: str, budget: str) -> float:
    values = row.get(field)
    if isinstance(values, dict):
        return _float(values.get(budget))
    if field == "regret_by_budget":
        gap = _gap(row)
        return max(gap, 0.0) if budget == "b0" else max(-gap, 0.0)
    return 0.0


def _proxy_available(rows: Sequence[dict], anchors: Sequence[dict], proxy_field: str | None) -> bool:
    if proxy_field is None:
        return False
    return all(_is_number(row.get(proxy_field)) for row in rows) and all(
        _is_number(row.get(proxy_field)) for row in anchors
    )


def _audit_accepts(
    residual_variance: float,
    target_variance: float,
    *,
    audit_ratio_threshold: float,
) -> bool:
    if target_variance <= 1e-12:
        return residual_variance <= 1e-12
    return residual_variance < (target_variance * float(audit_ratio_threshold))


def _variance_ratio(residual_variance: float, target_variance: float) -> float:
    if target_variance <= 1e-12:
        return 0.0 if residual_variance <= 1e-12 else float("inf")
    return residual_variance / target_variance


def _standard_error(values: Sequence[float]) -> float:
    if len(values) <= 1:
        return 0.0
    return stdev(values) / math.sqrt(len(values))


def _sample_variance(values: Sequence[float]) -> float:
    if len(values) <= 1:
        return 0.0
    sd = stdev(values)
    return sd * sd


def _mean(values: Iterable[float]) -> float:
    materialized = [float(value) for value in values]
    return fmean(materialized) if materialized else 0.0


def _avg(rows: Sequence[dict], field: str) -> float:
    return _mean(_float(row.get(field)) for row in rows) if rows else 0.0


def _rate(rows: Sequence[dict], field: str) -> float:
    return _mean(1.0 if row.get(field) else 0.0 for row in rows) if rows else 0.0


def _is_number(value: object) -> bool:
    if value in (None, ""):
        return False
    try:
        float(value)
    except (TypeError, ValueError):
        return False
    return True


def _float(value: object) -> float:
    if value in (None, ""):
        return 0.0
    return float(value)


def _round(value: float) -> float:
    rounded = round(float(value), 6)
    return 0.0 if rounded == -0.0 else rounded
