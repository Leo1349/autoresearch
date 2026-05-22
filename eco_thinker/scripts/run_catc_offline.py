from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Sequence

from eco_thinker.analysis.catc import (
    CatcConfig,
    aggregate_results,
    simulate_catc,
    summary_markdown,
)
from eco_thinker.analysis.tacit_features import load_jsonl, write_csv, write_json, write_jsonl


DEFAULT_OUTPUT = Path("research/local_validation/catc_2026-05-20")
FIXED_POOLS = {
    "fixed2": ("always_b0", "always_b1"),
    "fixed3": ("always_b0", "always_b1", "always_b2"),
}


def build_policy_rows_from_predictions(
    prediction_rows: Sequence[dict[str, Any]],
    *,
    policy_pool: str = "fixed2",
) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], dict[str, dict[str, Any]]] = {}
    base_rows: dict[tuple[str, str], dict[str, Any]] = {}
    for row in prediction_rows:
        policy = _row_policy(row, policy_pool)
        if policy is None:
            continue
        key = (str(row.get("environment", "")), str(row.get("example_id", "")))
        grouped.setdefault(key, {})[policy] = row
        base_rows.setdefault(key, row)

    policies = _policies_for_pool(grouped, policy_pool)
    if not policies:
        return []

    rows: list[dict[str, Any]] = []
    for (environment, example_id), by_policy in sorted(grouped.items()):
        if any(policy not in by_policy for policy in policies):
            continue
        base = base_rows[(environment, example_id)]
        utilities = {
            policy: _round(_float(by_policy[policy].get("utility")))
            for policy in policies
        }
        best_utility = max(utilities.values()) if utilities else 0.0
        record = {
            "example_id": example_id,
            "environment": environment,
            "task": base.get("task"),
            "model": base.get("model"),
            "target": base.get("target"),
            "parsed_target": base.get("parsed_target"),
            "policy_pool": policy_pool,
            "policy_order": list(policies),
            "utility_by_policy": utilities,
            "regret_by_policy": {
                policy: _round(
                    _float(by_policy[policy].get("regret", best_utility - utilities[policy]))
                )
                for policy in policies
            },
            "accuracy_by_policy": {
                policy: _round(_float(by_policy[policy].get("accuracy")))
                for policy in policies
            },
            "cost_by_policy": {
                policy: _round(_float(by_policy[policy].get("cost")))
                for policy in policies
            },
        }
        rows.append(record)
    return rows


def available_policy_pools() -> list[str]:
    return ["fixed2", "fixed3", "all-complete"]


def build_comparison_rows(
    results: Sequence[dict[str, Any]],
    *,
    protocol: str,
) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for row in aggregate_results(results):
        confidence_mode = str(row["confidence_mode"])
        records.append(
            {
                "protocol": protocol,
                "method": f"CATC {confidence_mode}",
                "policy_pool": row["policy_pool"],
                "confidence_mode": confidence_mode,
                "k_max": row["k_max"],
                "cases": row["cases"],
                "mean_utility": row["mean_utility"],
                "mean_regret": row["mean_regret"],
                "mean_accuracy": row["mean_accuracy"],
                "mean_cost": row["mean_cost"],
                "mean_used_k": row["mean_used_k"],
                "sign_accuracy": row["sign_accuracy"],
                "stop_rate": row["stop_rate"],
                "mean_certified_regret_bound": row["mean_certified_regret_bound"],
                "certificate_coverage_rate": row["certificate_coverage_rate"],
                "over_escalation_rate": row["over_escalation_rate"],
                "under_escalation_rate": row["under_escalation_rate"],
            }
        )
    return records


def main() -> int:
    args = _parse_args()
    prediction_rows = load_jsonl(args.input)
    policy_rows = build_policy_rows_from_predictions(
        prediction_rows,
        policy_pool=args.policy_pool,
    )
    if not policy_rows:
        print(f"No complete policy rows found for pool {args.policy_pool}.")
        return 1

    policies = tuple(policy_rows[0]["policy_order"])
    results: list[dict[str, Any]] = []
    for confidence_mode in _parse_csv(args.confidence_modes):
        config = CatcConfig(
            policies=policies,
            k_min=args.k_min,
            k_max=args.k_max,
            epsilon=args.epsilon,
            delta=args.delta,
            range_width=args.range_width,
            confidence_mode=confidence_mode,
            policy_pool=args.policy_pool,
        )
        results.extend(
            simulate_catc(
                policy_rows,
                config,
                seeds=_parse_ints(args.seeds),
            )
        )

    args.output_dir.mkdir(parents=True, exist_ok=True)
    comparison_rows = build_comparison_rows(results, protocol=args.output_dir.name)
    write_jsonl(args.output_dir / "catc_policy_rows.jsonl", policy_rows)
    write_jsonl(args.output_dir / "catc_policy_traces.jsonl", results)
    write_csv(args.output_dir / "catc_results.csv", results)
    write_csv(args.output_dir / "catc_comparison.csv", comparison_rows)
    write_json(
        args.output_dir / "catc_summary.json",
        {
            "input": str(args.input),
            "policy_pool": args.policy_pool,
            "policies": list(policies),
            "row_count": len(policy_rows),
            "confidence_modes": _parse_csv(args.confidence_modes),
            "k_min": args.k_min,
            "k_max": args.k_max,
            "epsilon": args.epsilon,
            "delta": args.delta,
            "range_width": args.range_width,
            "seeds": _parse_ints(args.seeds),
            "result_count": len(results),
            "aggregate": aggregate_results(results),
            "comparison": comparison_rows,
        },
    )
    (args.output_dir / "catc_summary.md").write_text(
        summary_markdown(results),
        encoding="utf-8",
    )
    print(f"Wrote CATC outputs to {args.output_dir}")
    return 0


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run CATC offline replay.")
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--policy-pool",
        choices=available_policy_pools(),
        default="fixed2",
    )
    parser.add_argument("--k-min", type=int, default=2)
    parser.add_argument("--k-max", type=int, default=16)
    parser.add_argument("--epsilon", type=float, default=0.0)
    parser.add_argument("--delta", type=float, default=0.05)
    parser.add_argument("--range-width", type=float, default=2.0)
    parser.add_argument("--seeds", default="0,1,2,3,4")
    parser.add_argument(
        "--confidence-modes",
        default="hoeffding,empirical_bernstein,paired_eb",
    )
    return parser.parse_args()


def _row_policy(row: dict[str, Any], policy_pool: str) -> str | None:
    if policy_pool == "all-complete":
        policy = str(row.get("policy", ""))
        return policy or None
    policy = str(row.get("policy", ""))
    if policy in {"always_b0", "always_b1", "always_b2"}:
        return policy
    note = str(row.get("note", ""))
    if note == "fixed:b0":
        return "always_b0"
    if note == "fixed:b1":
        return "always_b1"
    if note == "fixed:b2":
        return "always_b2"
    return None


def _policies_for_pool(
    grouped: dict[tuple[str, str], dict[str, dict[str, Any]]],
    policy_pool: str,
) -> tuple[str, ...]:
    if policy_pool in FIXED_POOLS:
        return FIXED_POOLS[policy_pool]
    if policy_pool != "all-complete":
        raise ValueError(f"unsupported policy_pool: {policy_pool}")
    if not grouped:
        return ()
    key_count = len(grouped)
    counts: dict[str, int] = {}
    for by_policy in grouped.values():
        for policy in by_policy:
            counts[policy] = counts.get(policy, 0) + 1
    return tuple(sorted(policy for policy, count in counts.items() if count == key_count))


def _parse_ints(raw: str) -> list[int]:
    return [int(item.strip()) for item in raw.split(",") if item.strip()]


def _parse_csv(raw: str) -> list[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


def _float(value: object) -> float:
    if value in (None, ""):
        return 0.0
    return float(value)


def _round(value: float) -> float:
    rounded = round(float(value), 6)
    return 0.0 if rounded == -0.0 else rounded


if __name__ == "__main__":
    raise SystemExit(main())
