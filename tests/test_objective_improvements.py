from __future__ import annotations

from eco_thinker.analysis.objective_improvements import (
    leave_one_environment_mixture,
    mixture_summary,
    summarize_lambda_sensitivity,
)


def _row(env: str, policy: str, utility: float, accuracy: float, cost: float) -> dict:
    return {
        "environment": env,
        "policy": policy,
        "utility": utility,
        "regret": max(0.0, 1.0 - utility),
        "accuracy": accuracy,
        "cost": cost,
    }


def test_summarize_lambda_sensitivity_reports_flip_thresholds() -> None:
    rows = [
        _row("A", "always_b0", 0.80, 0.80, 100.0),
        _row("A", "always_b1", 0.85, 0.90, 150.0),
        _row("B", "always_b0", 0.70, 0.70, 100.0),
        _row("B", "always_b1", 0.68, 0.72, 120.0),
    ]

    summary = summarize_lambda_sensitivity(rows, lambdas=[0.0, 0.001, 0.005])

    assert summary[0]["environment"] == "A"
    assert summary[0]["delta_accuracy"] == 0.10
    assert summary[0]["delta_cost"] == 50.0
    assert summary[0]["lambda_flip"] == 0.002
    assert summary[0]["type_at_lambda_0"] == "b1_capture"
    assert summary[0]["type_at_lambda_0.001"] == "b1_capture"
    assert summary[0]["type_at_lambda_0.005"] == "b0_fallback"

    assert summary[1]["environment"] == "B"
    assert summary[1]["lambda_flip"] == 0.001
    assert summary[1]["type_at_lambda_0.001"] == "b0_fallback"


def test_mixture_summary_uses_macro_environment_means() -> None:
    rows = [
        _row("A", "always_b0", 0.00, 0.0, 10.0),
        _row("A", "always_b1", 0.30, 0.4, 100.0),
        _row("B", "always_b0", 0.10, 0.2, 10.0),
        _row("B", "always_b1", -0.10, 0.0, 100.0),
        _row("C", "always_b0", 0.20, 0.3, 10.0),
        _row("C", "always_b1", -0.20, 0.0, 100.0),
    ]

    summary = mixture_summary(rows, policies=["always_b0", "always_b1"])

    assert summary.best_unified_policy == "always_b0"
    assert summary.best_unified_utility == 0.10
    assert summary.oracle_split_utility == 0.20
    assert summary.utility_mixture_penalty == 0.10
    assert summary.environment_best_policy == {
        "A": "always_b1",
        "B": "always_b0",
        "C": "always_b0",
    }


def test_leave_one_environment_mixture_shows_dependence_on_removed_target() -> None:
    rows = [
        _row("A", "always_b0", 0.00, 0.0, 10.0),
        _row("A", "always_b1", 0.30, 0.4, 100.0),
        _row("B", "always_b0", 0.10, 0.2, 10.0),
        _row("B", "always_b1", -0.10, 0.0, 100.0),
        _row("C", "always_b0", 0.20, 0.3, 10.0),
        _row("C", "always_b1", -0.20, 0.0, 100.0),
    ]

    loo = leave_one_environment_mixture(rows, policies=["always_b0", "always_b1"])

    assert [entry["removed_environment"] for entry in loo] == ["A", "B", "C"]
    assert loo[0]["utility_mixture_penalty"] == 0.0
    assert loo[1]["utility_mixture_penalty"] == 0.15
    assert loo[2]["utility_mixture_penalty"] == 0.10
