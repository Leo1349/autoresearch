from __future__ import annotations

from eco_thinker.analysis.tacit_active import (
    evaluate_leave_one_environment,
    normal_lcb,
    risk_controlled_decision,
    select_margin_boundary_k,
    select_random_k,
    simulate_anchor_policy,
)


def _fp(environment: str, mean_delta: float, floor: float = 0.0, oracle_b0: float = 0.0) -> dict:
    return {
        "environment": environment,
        "mean_delta_u_10": mean_delta,
        "mean_delta_acc_10": mean_delta + 0.2,
        "mean_delta_cost_10": 100.0,
        "fraction_b1_beats_b0": 1.0 if mean_delta > 0 else 0.0,
        "fraction_accuracy_floor": floor,
        "oracle_b0_rate": oracle_b0,
        "mean_oracle_margin": abs(mean_delta),
        "target_type_at_lambda": "b1_capture" if mean_delta > 0 else "b0_fallback",
    }


def _example(example_id: str, delta_u: float) -> dict:
    return {
        "example_id": example_id,
        "environment": "T1",
        "utility_by_budget": {"b0": 0.0, "b1": delta_u},
        "regret_by_budget": {"b0": max(delta_u, 0.0), "b1": max(-delta_u, 0.0)},
        "accuracy_by_budget": {"b0": 0.0, "b1": 1.0 if delta_u > 0 else 0.0},
        "cost_by_budget": {"b0": 100.0, "b1": 200.0},
    }


def test_leave_one_environment_never_trains_on_heldout_environment() -> None:
    rows = [
        _fp("T1", 0.2),
        _fp("T2", -0.1, floor=1.0, oracle_b0=1.0),
        _fp("T3", -0.2, floor=1.0, oracle_b0=1.0),
    ]

    results = evaluate_leave_one_environment(rows)

    assert {row["heldout_environment"] for row in results} == {"T1", "T2", "T3"}
    assert all(row["train_environment_count"] == 2 for row in results)
    assert all(row["true_type"] in {"b1_capture", "b0_fallback"} for row in results)


def test_anchor_selectors_are_deterministic_for_fixed_seed_or_scores() -> None:
    rows = [_example("a", 0.4), _example("b", 0.01), _example("c", -0.2), _example("d", -0.02)]

    assert [row["example_id"] for row in select_random_k(rows, 2, seed=7)] == [
        row["example_id"] for row in select_random_k(rows, 2, seed=7)
    ]
    assert [row["example_id"] for row in select_margin_boundary_k(rows, 2)] == ["b", "d"]


def test_simulate_anchor_policy_uses_anchor_gap_to_pick_budget() -> None:
    rows = [_example("a", 0.4), _example("b", 0.2), _example("c", -0.1)]
    selected = [rows[0], rows[1]]

    metrics = simulate_anchor_policy(rows, selected)

    assert metrics["selected_policy"] == "always_b1"
    assert metrics["eval_count"] == 1
    assert metrics["mean_utility"] == -0.1


def test_risk_controlled_decision_requires_positive_lower_bound() -> None:
    positive_uncertain = [_example("a", 0.2), _example("b", -0.18)]
    positive_clear = [_example("a", 0.3), _example("b", 0.2), _example("c", 0.25)]

    assert normal_lcb(mean=0.1, se=0.2, z=1.64) < 0
    assert risk_controlled_decision(positive_uncertain, z=1.64) == "always_b0"
    assert risk_controlled_decision(positive_clear, z=1.64) == "always_b1"
