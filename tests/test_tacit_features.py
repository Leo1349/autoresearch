from __future__ import annotations

from eco_thinker.analysis.tacit_features import (
    environment_fingerprints,
    example_fingerprint,
    has_budget_trace,
    inventory_label_rows,
    label_rows_from_fixed_policy_predictions,
)


def _label_row(
    *,
    example_id: str = "ex0",
    environment: str = "T1",
    utilities: dict[str, float] | None = None,
    accuracies: dict[str, float] | None = None,
    costs: dict[str, float] | None = None,
    oracle_budget: str = "b0",
) -> dict:
    utilities = utilities or {"b0": -0.1, "b1": 0.2, "b2": 0.1}
    accuracies = accuracies or {"b0": 0.0, "b1": 1.0, "b2": 1.0}
    costs = costs or {"b0": 100.0, "b1": 200.0, "b2": 600.0}
    return {
        "example_id": example_id,
        "environment": environment,
        "task": "toy",
        "model": "toy-model",
        "target": "42",
        "parsed_target": "42",
        "budget_order": list(utilities),
        "utility_by_budget": utilities,
        "accuracy_by_budget": accuracies,
        "cost_by_budget": costs,
        "oracle_budget": oracle_budget,
        "oracle_margin": 0.3,
    }


def test_has_budget_trace_requires_all_requested_budget_fields() -> None:
    complete = _label_row()
    incomplete = _label_row(utilities={"b0": -0.1}, accuracies={"b0": 0.0}, costs={"b0": 100.0})

    assert has_budget_trace(complete, ("b0", "b1")) is True
    assert has_budget_trace(incomplete, ("b0", "b1")) is False


def test_inventory_label_rows_reports_environment_coverage_and_optional_fields() -> None:
    rows = [
        _label_row(example_id="a", environment="T1"),
        _label_row(example_id="b", environment="T1", utilities={"b0": 0.0}, accuracies={"b0": 0.0}, costs={"b0": 1.0}),
        _label_row(example_id="c", environment="T2", oracle_budget="b1"),
    ]

    inventory = inventory_label_rows(rows, budgets=("b0", "b1"))

    assert inventory["total_rows"] == 3
    assert inventory["complete_rows"] == 2
    assert inventory["overall_complete_coverage_rate"] == 2 / 3
    assert inventory["environments"]["T1"]["rows"] == 2
    assert inventory["environments"]["T1"]["complete_rows"] == 1
    assert inventory["available_optional_fields"]["oracle_budget"] is True
    assert inventory["available_optional_fields"]["parsed_target"] is True


def test_example_fingerprint_utility_gaps_and_curve_shape() -> None:
    row = _label_row(
        utilities={"b0": -0.1, "b1": 0.3, "b2": 0.2},
        accuracies={"b0": 0.0, "b1": 1.0, "b2": 1.0},
        costs={"b0": 100.0, "b1": 220.0, "b2": 640.0},
        oracle_budget="b1",
    )

    fp = example_fingerprint(row, lambda_value=0.001)

    assert fp["example_id"] == "ex0"
    assert fp["delta_u_10"] == 0.4
    assert fp["delta_u_21"] == -0.1
    assert fp["delta_acc_10"] == 1.0
    assert fp["delta_cost_10"] == 120.0
    assert fp["lambda_flip_10"] == round(1.0 / 120.0, 6)
    assert fp["b1_beats_b0"] is True
    assert fp["b2_beats_b1"] is False
    assert fp["budget_curve_shape"] == "capture"


def test_environment_fingerprints_aggregate_target_type() -> None:
    rows = [
        example_fingerprint(
            _label_row(example_id="a", environment="T1", utilities={"b0": 0.1, "b1": 0.3, "b2": 0.2}, oracle_budget="b1")
        ),
        example_fingerprint(
            _label_row(example_id="b", environment="T1", utilities={"b0": 0.2, "b1": 0.4, "b2": 0.1}, oracle_budget="b1")
        ),
        example_fingerprint(
            _label_row(example_id="c", environment="T2", utilities={"b0": 0.3, "b1": 0.1, "b2": 0.0}, oracle_budget="b0")
        ),
    ]

    env_rows = {row["environment"]: row for row in environment_fingerprints(rows)}

    assert env_rows["T1"]["n_examples"] == 2
    assert env_rows["T1"]["mean_delta_u_10"] == 0.2
    assert env_rows["T1"]["fraction_b1_beats_b0"] == 1.0
    assert env_rows["T1"]["target_type_at_lambda"] == "b1_capture"
    assert env_rows["T2"]["target_type_at_lambda"] == "b0_fallback"


def test_label_rows_from_fixed_policy_predictions_reconstructs_budget_trace() -> None:
    prediction_rows = [
        {
            "policy": "always_b0",
            "selected_budget": "b0",
            "example_id": "ex0",
            "environment": "T4",
            "task": "toy",
            "model": "toy-model",
            "utility": -0.1,
            "regret": 0.3,
            "accuracy": 0.0,
            "cost": 100.0,
            "oracle_budget": "b1",
        },
        {
            "policy": "always_b1",
            "selected_budget": "b1",
            "example_id": "ex0",
            "environment": "T4",
            "task": "toy",
            "model": "toy-model",
            "utility": 0.2,
            "regret": 0.0,
            "accuracy": 1.0,
            "cost": 200.0,
            "oracle_budget": "b1",
        },
        {
            "policy": "always_b2",
            "selected_budget": "b2",
            "example_id": "ex0",
            "environment": "T4",
            "task": "toy",
            "model": "toy-model",
            "utility": 0.1,
            "regret": 0.1,
            "accuracy": 1.0,
            "cost": 600.0,
            "oracle_budget": "b1",
        },
        {
            "policy": "value_ridge_b0_b1_b2",
            "selected_budget": "b1",
            "example_id": "ex0",
            "environment": "T4",
            "utility": 0.2,
            "regret": 0.0,
            "accuracy": 1.0,
            "cost": 200.0,
        },
    ]

    rows = label_rows_from_fixed_policy_predictions(prediction_rows)

    assert len(rows) == 1
    assert rows[0]["budget_order"] == ["b0", "b1", "b2"]
    assert rows[0]["utility_by_budget"] == {"b0": -0.1, "b1": 0.2, "b2": 0.1}
    assert rows[0]["regret_by_budget"] == {"b0": 0.3, "b1": 0.0, "b2": 0.1}
    assert rows[0]["oracle_budget"] == "b1"
