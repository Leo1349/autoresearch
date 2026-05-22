from __future__ import annotations

import math
import random
from collections import defaultdict
from dataclasses import dataclass
from statistics import fmean, stdev
from typing import Iterable, Sequence


@dataclass(frozen=True)
class CatcConfig:
    policies: tuple[str, ...] = ("always_b0", "always_b1")
    k_min: int = 2
    k_max: int = 16
    epsilon: float = 0.0
    delta: float = 0.05
    range_width: float = 2.0
    confidence_mode: str = "paired_eb"
    policy_pool: str = "fixed2"


def hoeffding_radius(range_width: float, t: int, log_term: float) -> float:
    if t <= 0:
        raise ValueError("t must be positive")
    if range_width < 0:
        raise ValueError("range_width must be non-negative")
    return float(range_width) * math.sqrt(float(log_term) / (2.0 * float(t)))


def empirical_bernstein_radius(
    values: Sequence[float],
    range_width: float,
    log_term: float,
) -> float:
    materialized = [float(value) for value in values]
    if not materialized:
        raise ValueError("values must be non-empty")
    if range_width < 0:
        raise ValueError("range_width must be non-negative")
    t = len(materialized)
    variance = _sample_variance(materialized)
    return math.sqrt((2.0 * variance * float(log_term)) / float(t)) + (
        3.0 * float(range_width) * float(log_term) / float(t)
    )


def catc_select_policy(
    rows: Sequence[dict],
    config: CatcConfig,
    *,
    seed: int = 0,
) -> dict:
    _validate_config(config)
    materialized = _complete_rows(rows, config.policies)
    if not materialized:
        raise ValueError("no rows contain complete utility_by_policy entries")

    ordered = sorted(materialized, key=lambda row: str(row.get("example_id", "")))
    rng = random.Random(seed)
    rng.shuffle(ordered)
    k_max = min(int(config.k_max), len(ordered))
    k_min = min(max(int(config.k_min), 1), k_max)
    values_by_policy: dict[str, list[float]] = {policy: [] for policy in config.policies}

    last_state: dict | None = None
    for t, row in enumerate(ordered[:k_max], start=1):
        utilities = row["utility_by_policy"]
        for policy in config.policies:
            values_by_policy[policy].append(_float(utilities[policy]))
        if t < k_min:
            continue

        state = _selection_state(values_by_policy, config, t=t)
        last_state = state
        if state["certified"]:
            return _selection_record(
                rows=materialized,
                config=config,
                seed=seed,
                used_rows=ordered[:t],
                state=state,
                stopped=True,
                stop_reason=state["stop_reason"],
            )

    if last_state is None:
        last_state = _selection_state(values_by_policy, config, t=k_max)
    return _selection_record(
        rows=materialized,
        config=config,
        seed=seed,
        used_rows=ordered[:k_max],
        state=last_state,
        stopped=False,
        stop_reason="k_max",
    )


def simulate_catc(
    rows: Sequence[dict],
    config: CatcConfig,
    *,
    seeds: Sequence[int],
) -> list[dict]:
    by_env: dict[str, list[dict]] = defaultdict(list)
    for row in _complete_rows(rows, config.policies):
        by_env[str(row.get("environment", "UNKNOWN"))].append(row)

    records: list[dict] = []
    for environment, env_rows in sorted(by_env.items()):
        env_rows = sorted(env_rows, key=lambda row: str(row.get("example_id", "")))
        true_stats = _true_policy_stats(env_rows, config.policies)
        for seed in seeds:
            selection = catc_select_policy(env_rows, config, seed=int(seed))
            anchor_ids = set(selection.get("anchor_ids", []))
            eval_rows = [
                row for row in env_rows if str(row.get("example_id", "")) not in anchor_ids
            ]
            if not eval_rows:
                eval_rows = list(env_rows)
            selected_policy = str(selection["selected_policy"])
            true_best_policy = str(true_stats["true_best_policy"])
            record = {
                "environment": environment,
                "seed": int(seed),
                "policy_pool": config.policy_pool,
                "confidence_mode": config.confidence_mode,
                "k_min": int(config.k_min),
                "k_max": int(config.k_max),
                "epsilon": _round(config.epsilon),
                "delta": _round(config.delta),
                "range_width": _round(config.range_width),
                "eval_count": len(eval_rows),
                "target_type": _target_type(true_best_policy, config.policies),
                "true_best_policy": true_best_policy,
                "true_best_utility": _round(true_stats["true_best_utility"]),
                "true_selected_regret": _round(true_stats["regret_by_policy"][selected_policy]),
                "sign_correct": selected_policy == true_best_policy,
                "over_escalation": _policy_rank(selected_policy) > _policy_rank(true_best_policy),
                "under_escalation": _policy_rank(selected_policy) < _policy_rank(true_best_policy),
                "mean_utility": _round(
                    _mean(
                        _policy_value(row, "utility_by_policy", selected_policy)
                        for row in eval_rows
                    )
                ),
                "mean_regret": _round(
                    _mean(
                        _policy_value(row, "regret_by_policy", selected_policy)
                        for row in eval_rows
                    )
                ),
                "mean_accuracy": _round(
                    _mean(
                        _policy_value(row, "accuracy_by_policy", selected_policy)
                        for row in eval_rows
                    )
                ),
                "mean_cost": _round(
                    _mean(
                        _policy_value(row, "cost_by_policy", selected_policy)
                        for row in eval_rows
                    )
                ),
            }
            record.update(selection)
            records.append(record)
    return records


def aggregate_results(rows: Sequence[dict]) -> list[dict]:
    grouped: dict[tuple[str, str, int], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[
            (
                str(row.get("policy_pool", "")),
                str(row.get("confidence_mode", "")),
                int(row.get("k_max", 0)),
            )
        ].append(row)

    records: list[dict] = []
    for (policy_pool, confidence_mode, k_max), items in sorted(grouped.items()):
        records.append(
            {
                "policy_pool": policy_pool,
                "confidence_mode": confidence_mode,
                "k_max": k_max,
                "cases": len(items),
                "mean_utility": _round(_avg(items, "mean_utility")),
                "mean_regret": _round(_avg(items, "mean_regret")),
                "mean_accuracy": _round(_avg(items, "mean_accuracy")),
                "mean_cost": _round(_avg(items, "mean_cost")),
                "mean_used_k": _round(_avg(items, "used_k")),
                "sign_accuracy": _round(_rate(items, "sign_correct")),
                "stop_rate": _round(_rate(items, "stopped")),
                "mean_certified_regret_bound": _round(
                    _avg(items, "certified_regret_bound")
                ),
                "certificate_coverage_rate": _round(
                    _mean(_certificate_covers(item) for item in items)
                ),
                "over_escalation_rate": _round(_rate(items, "over_escalation")),
                "under_escalation_rate": _round(_rate(items, "under_escalation")),
            }
        )
    return records


def summary_markdown(rows: Sequence[dict], title: str = "CATC Offline Summary") -> str:
    lines = [f"# {title}", ""]
    lines.append(
        "| Pool | Mode | k_max | Cases | Utility | Regret | Used k | "
        "Sign Acc | Stop Rate | Cert Bound | Coverage |"
    )
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in aggregate_results(rows):
        lines.append(
            f"| {row['policy_pool']} | {row['confidence_mode']} | {row['k_max']} | "
            f"{row['cases']} | {float(row['mean_utility']):.6f} | "
            f"{float(row['mean_regret']):.6f} | {float(row['mean_used_k']):.3f} | "
            f"{float(row['sign_accuracy']):.3f} | {float(row['stop_rate']):.3f} | "
            f"{float(row['mean_certified_regret_bound']):.6f} | "
            f"{float(row['certificate_coverage_rate']):.3f} |"
        )
    lines.append("")
    return "\n".join(lines)


def _selection_state(
    values_by_policy: dict[str, list[float]],
    config: CatcConfig,
    *,
    t: int,
) -> dict:
    means = {
        policy: _mean(values)
        for policy, values in values_by_policy.items()
    }
    best_policy = _argmax(config.policies, lambda policy: means[policy])
    if len(config.policies) == 1:
        return {
            "selected_policy": best_policy,
            "estimated_utility": means[best_policy],
            "best_challenger": None,
            "certified": True,
            "certified_regret_bound": 0.0,
            "stop_reason": "single_policy",
            "policy_means": means,
        }
    if config.confidence_mode == "paired_eb":
        return _paired_gap_state(values_by_policy, means, best_policy, config, t=t)
    return _policy_value_state(values_by_policy, means, best_policy, config, t=t)


def _policy_value_state(
    values_by_policy: dict[str, list[float]],
    means: dict[str, float],
    best_policy: str,
    config: CatcConfig,
    *,
    t: int,
) -> dict:
    log_term = _policy_log_term(config)
    radii = {
        policy: _policy_radius(values_by_policy[policy], config, log_term)
        for policy in config.policies
    }
    lower = {policy: means[policy] - radii[policy] for policy in config.policies}
    upper = {policy: means[policy] + radii[policy] for policy in config.policies}
    challenger = _argmax(
        [policy for policy in config.policies if policy != best_policy],
        lambda policy: upper[policy],
    )
    certified_regret_bound = max(0.0, upper[challenger] - lower[best_policy])
    certified = certified_regret_bound <= float(config.epsilon)
    return {
        "selected_policy": best_policy,
        "estimated_utility": means[best_policy],
        "best_challenger": challenger,
        "certified": certified,
        "certified_regret_bound": certified_regret_bound,
        "stop_reason": "policy_value_certificate",
        "policy_means": means,
        "policy_radii": radii,
        "policy_lcb": lower,
        "policy_ucb": upper,
        "t": t,
    }


def _paired_gap_state(
    values_by_policy: dict[str, list[float]],
    means: dict[str, float],
    best_policy: str,
    config: CatcConfig,
    *,
    t: int,
) -> dict:
    log_term = _paired_log_term(config)
    gap_rows: dict[str, dict[str, float]] = {}
    threats: dict[str, float] = {}
    for challenger in config.policies:
        if challenger == best_policy:
            continue
        diffs = [
            best_value - other_value
            for best_value, other_value in zip(
                values_by_policy[best_policy],
                values_by_policy[challenger],
            )
        ]
        gap_mean = _mean(diffs)
        radius = empirical_bernstein_radius(
            diffs,
            range_width=2.0 * float(config.range_width),
            log_term=log_term,
        )
        lcb = gap_mean - radius
        gap_rows[challenger] = {
            "gap_mean": gap_mean,
            "gap_radius": radius,
            "gap_lcb": lcb,
        }
        threats[challenger] = max(0.0, -lcb)

    best_challenger = _argmax(list(threats), lambda policy: threats[policy])
    certified_regret_bound = threats[best_challenger] if best_challenger else 0.0
    certified = certified_regret_bound <= float(config.epsilon)
    return {
        "selected_policy": best_policy,
        "estimated_utility": means[best_policy],
        "best_challenger": best_challenger,
        "certified": certified,
        "certified_regret_bound": certified_regret_bound,
        "stop_reason": "paired_gap_certificate",
        "policy_means": means,
        "paired_gaps": gap_rows,
        "t": t,
    }


def _selection_record(
    *,
    rows: Sequence[dict],
    config: CatcConfig,
    seed: int,
    used_rows: Sequence[dict],
    state: dict,
    stopped: bool,
    stop_reason: str,
) -> dict:
    selected_policy = str(state["selected_policy"])
    true_stats = _true_policy_stats(rows, config.policies)
    true_best_policy = str(true_stats["true_best_policy"])
    return {
        "policy_pool": config.policy_pool,
        "confidence_mode": config.confidence_mode,
        "seed": int(seed),
        "selected_policy": selected_policy,
        "used_k": len(used_rows),
        "anchor_count": len(used_rows),
        "anchor_ids": [str(row.get("example_id", "")) for row in used_rows],
        "stopped": bool(stopped),
        "stop_reason": stop_reason,
        "epsilon": _round(config.epsilon),
        "delta": _round(config.delta),
        "k_min": int(config.k_min),
        "k_max": int(config.k_max),
        "estimated_utility": _round(state["estimated_utility"]),
        "certified_regret_bound": _round(state["certified_regret_bound"]),
        "best_challenger": state.get("best_challenger"),
        "true_best_policy": true_best_policy,
        "true_best_utility": _round(true_stats["true_best_utility"]),
        "true_selected_utility": _round(true_stats["mean_by_policy"][selected_policy]),
        "true_selected_regret": _round(true_stats["regret_by_policy"][selected_policy]),
    }


def _policy_radius(values: Sequence[float], config: CatcConfig, log_term: float) -> float:
    if config.confidence_mode == "hoeffding":
        return hoeffding_radius(config.range_width, len(values), log_term)
    if config.confidence_mode == "empirical_bernstein":
        return empirical_bernstein_radius(values, config.range_width, log_term)
    raise ValueError(f"unsupported confidence_mode: {config.confidence_mode}")


def _policy_log_term(config: CatcConfig) -> float:
    return math.log(
        max(
            1.0000001,
            3.0 * len(config.policies) * max(config.k_max, 1) / float(config.delta),
        )
    )


def _paired_log_term(config: CatcConfig) -> float:
    pair_count = max(1, len(config.policies) * max(1, len(config.policies) - 1))
    return math.log(
        max(
            1.0000001,
            3.0 * pair_count * max(config.k_max, 1) / float(config.delta),
        )
    )


def _true_policy_stats(rows: Sequence[dict], policies: Sequence[str]) -> dict:
    means = {
        policy: _mean(
            _policy_value(row, "utility_by_policy", policy)
            for row in rows
        )
        for policy in policies
    }
    best_policy = _argmax(policies, lambda policy: means[policy])
    best_utility = means[best_policy]
    return {
        "mean_by_policy": means,
        "true_best_policy": best_policy,
        "true_best_utility": best_utility,
        "regret_by_policy": {
            policy: max(0.0, best_utility - value)
            for policy, value in means.items()
        },
    }


def _complete_rows(rows: Sequence[dict], policies: Sequence[str]) -> list[dict]:
    complete: list[dict] = []
    for row in rows:
        utilities = row.get("utility_by_policy")
        if not isinstance(utilities, dict):
            continue
        if all(policy in utilities for policy in policies):
            complete.append(row)
    return complete


def _validate_config(config: CatcConfig) -> None:
    if not config.policies:
        raise ValueError("policies must be non-empty")
    if config.k_max <= 0:
        raise ValueError("k_max must be positive")
    if config.k_min <= 0:
        raise ValueError("k_min must be positive")
    if config.delta <= 0.0 or config.delta >= 1.0:
        raise ValueError("delta must be in (0, 1)")
    if config.epsilon < 0.0:
        raise ValueError("epsilon must be non-negative")
    if config.range_width < 0.0:
        raise ValueError("range_width must be non-negative")
    if config.confidence_mode not in {
        "hoeffding",
        "empirical_bernstein",
        "paired_eb",
    }:
        raise ValueError(f"unsupported confidence_mode: {config.confidence_mode}")


def _policy_value(row: dict, field: str, policy: str) -> float:
    values = row.get(field)
    if isinstance(values, dict) and policy in values:
        return _float(values[policy])
    if field == "regret_by_policy":
        utilities = row.get("utility_by_policy")
        if isinstance(utilities, dict) and policy in utilities:
            best = max(_float(value) for value in utilities.values())
            return max(0.0, best - _float(utilities[policy]))
    return 0.0


def _target_type(true_best_policy: str, policies: Sequence[str]) -> str:
    if tuple(policies) == ("always_b0", "always_b1"):
        return "b1_capture" if true_best_policy == "always_b1" else "b0_fallback"
    return f"{true_best_policy}_best"


def _policy_rank(policy: str) -> int:
    if policy.endswith("b0"):
        return 0
    if policy.endswith("b1"):
        return 1
    if policy.endswith("b2"):
        return 2
    return 0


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


def _certificate_covers(row: dict) -> float:
    true_regret = _float(row.get("true_selected_regret"))
    bound = _float(row.get("certified_regret_bound"))
    return 1.0 if true_regret <= bound + 1e-12 else 0.0


def _argmax(items: Sequence[str], value_fn) -> str:
    if not items:
        raise ValueError("cannot choose from an empty sequence")
    best = items[0]
    best_value = value_fn(best)
    for item in items[1:]:
        value = value_fn(item)
        if value > best_value:
            best = item
            best_value = value
    return best


def _float(value: object) -> float:
    if value in (None, ""):
        return 0.0
    return float(value)


def _round(value: float) -> float:
    rounded = round(float(value), 6)
    return 0.0 if rounded == -0.0 else rounded
