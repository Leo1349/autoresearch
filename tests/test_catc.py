from __future__ import annotations

from eco_thinker.analysis.catc import (
    CatcConfig,
    catc_select_policy,
    empirical_bernstein_radius,
    hoeffding_radius,
    simulate_catc,
)
from eco_thinker.scripts.run_catc_offline import (
    build_comparison_rows,
    build_policy_rows_from_predictions,
)


def _policy_row(
    example_id: str,
    *,
    b0: float,
    b1: float,
    b2: float | None = None,
    environment: str = "T1",
) -> dict:
    utilities = {"always_b0": b0, "always_b1": b1}
    if b2 is not None:
        utilities["always_b2"] = b2
    best_utility = max(utilities.values())
    budgets = {"always_b0": "b0", "always_b1": "b1", "always_b2": "b2"}
    return {
        "example_id": example_id,
        "environment": environment,
        "utility_by_policy": utilities,
        "regret_by_policy": {
            policy: round(best_utility - utility, 6)
            for policy, utility in utilities.items()
        },
        "accuracy_by_policy": {
            policy: 1.0 if utility == best_utility else 0.0
            for policy, utility in utilities.items()
        },
        "cost_by_policy": {
            policy: {"b0": 100.0, "b1": 200.0, "b2": 400.0}[budgets[policy]]
            for policy in utilities
        },
    }


def _prediction_row(
    example_id: str,
    policy: str,
    utility: float,
    *,
    environment: str = "T4",
    regret: float = 0.0,
) -> dict:
    budget = policy.replace("always_", "")
    return {
        "policy": policy,
        "selected_budget": budget,
        "example_id": example_id,
        "environment": environment,
        "task": "toy",
        "model": "toy-model",
        "target": "A",
        "parsed_target": "A",
        "utility": utility,
        "regret": regret,
        "accuracy": 1.0 if utility > 0 else 0.0,
        "cost": {"b0": 100.0, "b1": 200.0, "b2": 400.0}[budget],
        "note": f"fixed:{budget}",
    }


def test_hoeffding_radius_shrinks_with_t() -> None:
    early = hoeffding_radius(range_width=1.0, t=2, log_term=4.0)
    late = hoeffding_radius(range_width=1.0, t=8, log_term=4.0)

    assert 0.0 < late < early


def test_empirical_bernstein_is_tighter_for_low_variance_samples() -> None:
    low_variance = [0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
    high_variance = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]

    low = empirical_bernstein_radius(low_variance, range_width=1.0, log_term=3.0)
    high = empirical_bernstein_radius(high_variance, range_width=1.0, log_term=3.0)

    assert low < high


def test_build_policy_rows_from_predictions_reconstructs_fixed2_and_rejects_incomplete() -> None:
    predictions = [
        _prediction_row("ex0", "always_b0", 0.1),
        _prediction_row("ex0", "always_b1", 0.4),
        _prediction_row("ex1", "always_b0", 0.2),
        _prediction_row("ex1", "always_b1", 0.3),
        _prediction_row("ex1", "always_b2", 0.25),
    ]

    fixed2 = build_policy_rows_from_predictions(predictions, policy_pool="fixed2")
    fixed3 = build_policy_rows_from_predictions(predictions, policy_pool="fixed3")

    assert len(fixed2) == 2
    assert fixed2[0]["policy_order"] == ["always_b0", "always_b1"]
    assert fixed2[0]["utility_by_policy"] == {"always_b0": 0.1, "always_b1": 0.4}
    assert len(fixed3) == 1
    assert fixed3[0]["policy_order"] == ["always_b0", "always_b1", "always_b2"]


def test_catc_paired_gap_stops_early_on_large_margin_target() -> None:
    rows = [
        _policy_row(str(index), b0=0.0, b1=0.5)
        for index in range(8)
    ]
    config = CatcConfig(
        policies=("always_b0", "always_b1"),
        k_min=2,
        k_max=8,
        epsilon=0.0,
        delta=0.5,
        range_width=0.01,
        confidence_mode="paired_eb",
    )

    result = catc_select_policy(rows, config, seed=0)

    assert result["selected_policy"] == "always_b1"
    assert result["used_k"] == 2
    assert result["stopped"] is True
    assert result["stop_reason"] == "paired_gap_certificate"
    assert result["certified_regret_bound"] == 0.0


def test_catc_reports_residual_certificate_at_kmax_on_boundary_target() -> None:
    rows = [
        _policy_row("a", b0=0.1, b1=0.1),
        _policy_row("b", b0=0.1, b1=0.1),
        _policy_row("c", b0=0.1, b1=0.1),
        _policy_row("d", b0=0.1, b1=0.1),
    ]
    config = CatcConfig(
        policies=("always_b0", "always_b1"),
        k_min=2,
        k_max=4,
        epsilon=0.0,
        delta=0.05,
        range_width=1.0,
        confidence_mode="paired_eb",
    )

    result = catc_select_policy(rows, config, seed=0)

    assert result["used_k"] == 4
    assert result["stopped"] is False
    assert result["stop_reason"] == "k_max"
    assert result["selected_policy"] in {"always_b0", "always_b1"}
    assert result["certified_regret_bound"] > 0.0


def test_simulate_catc_reports_eval_metrics_and_safety_flags() -> None:
    rows = [
        _policy_row("a", b0=0.0, b1=0.5, environment="T_pos"),
        _policy_row("b", b0=0.0, b1=0.5, environment="T_pos"),
        _policy_row("c", b0=0.5, b1=0.0, environment="T_neg"),
        _policy_row("d", b0=0.5, b1=0.0, environment="T_neg"),
    ]
    config = CatcConfig(
        policies=("always_b0", "always_b1"),
        k_min=1,
        k_max=2,
        epsilon=0.0,
        delta=0.5,
        range_width=0.01,
        confidence_mode="paired_eb",
    )

    results = simulate_catc(rows, config, seeds=[0])

    assert len(results) == 2
    by_env = {row["environment"]: row for row in results}
    assert by_env["T_pos"]["selected_policy"] == "always_b1"
    assert by_env["T_neg"]["selected_policy"] == "always_b0"
    assert by_env["T_pos"]["sign_correct"] is True
    assert by_env["T_neg"]["over_escalation"] is False
    assert "mean_utility" in by_env["T_pos"]
    assert "mean_regret" in by_env["T_pos"]
    assert "certified_regret_bound" in by_env["T_pos"]


def test_build_comparison_rows_aggregates_catc_variants() -> None:
    results = [
        {
            "policy_pool": "fixed2",
            "confidence_mode": "paired_eb",
            "k_max": 4,
            "mean_utility": 0.4,
            "mean_regret": 0.1,
            "mean_accuracy": 0.8,
            "mean_cost": 200.0,
            "used_k": 2,
            "sign_correct": True,
            "stopped": True,
            "certified_regret_bound": 0.0,
            "true_selected_regret": 0.0,
            "over_escalation": False,
            "under_escalation": False,
        },
        {
            "policy_pool": "fixed2",
            "confidence_mode": "paired_eb",
            "k_max": 4,
            "mean_utility": 0.2,
            "mean_regret": 0.3,
            "mean_accuracy": 0.6,
            "mean_cost": 100.0,
            "used_k": 4,
            "sign_correct": False,
            "stopped": False,
            "certified_regret_bound": 0.5,
            "true_selected_regret": 0.2,
            "over_escalation": False,
            "under_escalation": True,
        },
    ]

    comparison = build_comparison_rows(results, protocol="toy")

    assert comparison == [
        {
            "protocol": "toy",
            "method": "CATC paired_eb",
            "policy_pool": "fixed2",
            "confidence_mode": "paired_eb",
            "k_max": 4,
            "cases": 2,
            "mean_utility": 0.3,
            "mean_regret": 0.2,
            "mean_accuracy": 0.7,
            "mean_cost": 150.0,
            "mean_used_k": 3.0,
            "sign_accuracy": 0.5,
            "stop_rate": 0.5,
            "mean_certified_regret_bound": 0.25,
            "certificate_coverage_rate": 1.0,
            "over_escalation_rate": 0.0,
            "under_escalation_rate": 0.5,
        }
    ]
