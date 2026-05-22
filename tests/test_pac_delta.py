from __future__ import annotations

from eco_thinker.analysis.pac_delta import (
    conservative_decision,
    estimate_audited_delta,
    point_decision,
    simulate_pac_delta,
)
from eco_thinker.scripts.run_pac_delta_offline import (
    available_proxy_fields,
    build_comparison_rows,
    build_proxy_rows_from_predictions,
)


def _gap_row(example_id: str, delta: float, proxy: float, environment: str = "T1") -> dict:
    return {
        "example_id": example_id,
        "environment": environment,
        "utility_by_budget": {"b0": 0.0, "b1": delta},
        "regret_by_budget": {"b0": max(delta, 0.0), "b1": max(-delta, 0.0)},
        "accuracy_by_budget": {"b0": 0.0, "b1": 1.0 if delta > 0 else 0.0},
        "cost_by_budget": {"b0": 100.0, "b1": 200.0},
        "proxy": proxy,
    }


def test_estimate_audited_delta_uses_control_variate_formula() -> None:
    rows = [
        _gap_row("a", 1.0, 0.8),
        _gap_row("b", 3.0, 2.8),
        _gap_row("c", 5.0, 4.8),
    ]

    estimate = estimate_audited_delta(rows, anchor_ids={"a", "b"}, proxy_field="proxy")

    assert estimate["proxy_used"] is True
    assert estimate["target_only_mean"] == 2.0
    assert estimate["proxy_pool_mean"] == 2.8
    assert estimate["residual_mean"] == 0.2
    assert estimate["estimate"] == 3.0
    assert estimate["selected_policy"] == "always_b1"


def test_estimate_audited_delta_falls_back_when_proxy_increases_variance() -> None:
    rows = [
        _gap_row("a", 1.0, 10.0),
        _gap_row("b", 2.0, -10.0),
        _gap_row("c", 3.0, 10.0),
        _gap_row("d", 4.0, -10.0),
    ]

    estimate = estimate_audited_delta(rows, anchor_ids={"a", "b", "c", "d"}, proxy_field="proxy")

    assert estimate["proxy_used"] is False
    assert estimate["target_only_mean"] == 2.5
    assert estimate["estimate"] == 2.5
    assert estimate["audit_variance_ratio"] > 1.0


def test_conservative_decision_requires_positive_lower_bound() -> None:
    assert conservative_decision(mean=0.5, se=0.1, z=1.64) == "always_b1"
    assert conservative_decision(mean=0.2, se=0.2, z=1.64) == "always_b0"
    assert conservative_decision(mean=-0.1, se=0.0, z=1.64) == "always_b0"
    assert point_decision(mean=0.2) == "always_b1"


def test_simulate_pac_delta_reports_eval_metrics_and_sign_correctness() -> None:
    rows = [
        _gap_row("a", 0.4, 0.35),
        _gap_row("b", 0.3, 0.25),
        _gap_row("c", -0.1, -0.15),
        _gap_row("d", 0.2, 0.15),
    ]

    results = simulate_pac_delta(rows, k_values=[2], seeds=[0], proxy_fields=["proxy"])

    assert len(results) == 1
    result = results[0]
    assert result["environment"] == "T1"
    assert result["proxy_field"] == "proxy"
    assert result["k"] == 2
    assert result["anchor_count"] == 2
    assert result["eval_count"] == 2
    assert result["true_gap"] == 0.2
    assert result["sign_correct"] is True
    assert result["target_type"] == "b1_capture"
    assert result["over_escalation"] is False
    assert result["under_escalation"] in {False, True}
    assert result["selected_policy"] in {"always_b0", "always_b1"}
    assert "mean_utility" in result
    assert "mean_regret" in result


def test_simulate_pac_delta_includes_point_decision_baseline() -> None:
    rows = [
        _gap_row("a", 0.4, 0.0),
        _gap_row("b", -0.1, 0.0),
    ]

    results = simulate_pac_delta(
        rows,
        k_values=[2],
        seeds=[0],
        proxy_fields=["target_only_point", "target_only"],
    )

    by_proxy = {row["proxy_field"]: row for row in results}
    assert by_proxy["target_only_point"]["selected_policy"] == "always_b1"
    assert by_proxy["target_only"]["selected_policy"] == "always_b0"


def test_build_proxy_rows_from_predictions_reconstructs_fixed_policy_proxies() -> None:
    prediction_rows = [
        {
            "policy": "always_b0",
            "selected_budget": "b0",
            "example_id": "ex0",
            "environment": "T4",
            "utility": 0.1,
            "regret": 0.2,
            "accuracy": 0.2,
            "cost": 100.0,
            "prompt_tokens": 80,
            "log_prob": -0.5,
            "note": "fixed:b0",
        },
        {
            "policy": "always_b1",
            "selected_budget": "b1",
            "example_id": "ex0",
            "environment": "T4",
            "utility": 0.4,
            "regret": 0.0,
            "accuracy": 0.5,
            "cost": 250.0,
            "prompt_tokens": 210,
            "log_prob": -0.2,
            "note": "fixed:b1",
        },
    ]

    rows = build_proxy_rows_from_predictions(prediction_rows, lambda_value=0.001)

    assert len(rows) == 1
    assert rows[0]["environment"] == "T4"
    assert rows[0]["utility_by_budget"] == {"b0": 0.1, "b1": 0.4}
    assert rows[0]["cost_only_proxy"] == -0.15
    assert rows[0]["prompt_tokens_only_proxy"] == -0.13
    assert rows[0]["log_prob_delta_proxy"] == 0.3


def test_build_proxy_rows_ignores_all_zero_log_prob_placeholders() -> None:
    prediction_rows = [
        {
            "policy": "always_b0",
            "selected_budget": "b0",
            "example_id": "ex0",
            "environment": "T4",
            "utility": 0.1,
            "regret": 0.2,
            "accuracy": 0.2,
            "cost": 100.0,
            "log_prob": 0.0,
            "note": "fixed:b0",
        },
        {
            "policy": "always_b1",
            "selected_budget": "b1",
            "example_id": "ex0",
            "environment": "T4",
            "utility": 0.4,
            "regret": 0.0,
            "accuracy": 0.5,
            "cost": 250.0,
            "log_prob": 0.0,
            "note": "fixed:b1",
        },
    ]

    rows = build_proxy_rows_from_predictions(prediction_rows, lambda_value=0.001)

    assert "log_prob_delta_proxy" not in rows[0]


def test_build_comparison_rows_reports_delta_against_target_only_ci() -> None:
    results = [
        {
            "proxy_field": "target_only",
            "k": 2,
            "mean_utility": 0.1,
            "mean_regret": 0.2,
            "mean_accuracy": 0.7,
            "mean_cost": 100.0,
            "sign_correct": True,
            "proxy_used": False,
            "ci_width": 0.5,
            "over_escalation": False,
            "under_escalation": False,
        },
        {
            "proxy_field": "cost_only_proxy",
            "k": 2,
            "mean_utility": 0.1,
            "mean_regret": 0.2,
            "mean_accuracy": 0.7,
            "mean_cost": 100.0,
            "sign_correct": True,
            "proxy_used": True,
            "ci_width": 0.4,
            "over_escalation": False,
            "under_escalation": False,
        },
    ]

    rows = build_comparison_rows(results, protocol="toy")

    by_method = {row["method"]: row for row in rows}
    assert by_method["PAC target-only CI"]["mean_ci_width"] == 0.5
    assert by_method["PAC cost_only_proxy"]["ci_width_delta_vs_target_only_ci"] == -0.1
    assert by_method["PAC cost_only_proxy"]["proxy_use_rate"] == 1.0


def test_available_proxy_fields_keeps_both_target_only_baselines() -> None:
    rows = [{"cost_only_proxy": -0.2}]

    fields = available_proxy_fields(
        rows,
        ["target_only_point", "target_only", "cost_only_proxy", "missing_proxy"],
    )

    assert fields == ["target_only_point", "target_only", "cost_only_proxy"]
