from __future__ import annotations

from eco_thinker.budgets import BudgetLevel
from eco_thinker.features import build_prompt_features
from eco_thinker.policies import (
    BestRouteBO1BudgetRouter,
    LewisLimConfidenceCoTRouter,
    RouterExample,
)


def _features(example_id: str = "ex") -> object:
    return build_prompt_features(
        example_id=example_id,
        environment="unit",
        task="toy",
        model="stub",
        prompt=f"Question: {example_id}\nReturn only the answer.",
        prompt_tokens=8,
    )


def _router_example(
    example_id: str,
    *,
    b0_utility: float,
    b1_utility: float,
    b0_accuracy: float = 1.0,
    b1_accuracy: float = 1.0,
    b2_accuracy: float = 1.0,
    b0_answer_probability: float | None = None,
    b0_log_prob: float | None = None,
) -> RouterExample:
    answer_confidence_by_budget = (
        {BudgetLevel.B0: b0_answer_probability}
        if b0_answer_probability is not None
        else {}
    )
    log_prob_by_budget = (
        {BudgetLevel.B0: b0_log_prob}
        if b0_log_prob is not None
        else {}
    )
    return RouterExample(
        example_id=example_id,
        environment="unit",
        task="toy",
        model="stub",
        features=_features(example_id),
        utility_by_budget={
            BudgetLevel.B0: b0_utility,
            BudgetLevel.B1: b1_utility,
            BudgetLevel.B2: b1_utility,
        },
        accuracy_by_budget={
            BudgetLevel.B0: b0_accuracy,
            BudgetLevel.B1: b1_accuracy,
            BudgetLevel.B2: b2_accuracy,
        },
        cost_by_budget={
            BudgetLevel.B0: 1.0,
            BudgetLevel.B1: 2.0,
            BudgetLevel.B2: 3.0,
        },
        oracle_budget=BudgetLevel.B0 if b0_utility >= b1_utility else BudgetLevel.B1,
        answer_confidence_by_budget=answer_confidence_by_budget,
        log_prob_by_budget=log_prob_by_budget,
    )


def test_lewis_lim_prefers_answer_probability_over_legacy_log_prob() -> None:
    router = LewisLimConfidenceCoTRouter.fit(
        [
            _router_example(
                "direct_is_good",
                b0_utility=1.0,
                b1_utility=0.0,
                b0_answer_probability=0.9,
                b0_log_prob=-10.0,
            ),
            _router_example(
                "cot_is_good",
                b0_utility=0.0,
                b1_utility=1.0,
                b0_answer_probability=0.1,
                b0_log_prob=10.0,
            ),
        ]
    )

    assert router.confidence_kind == "answer_probability"
    assert (
        router.route_example(
            _router_example(
                "high_answer_probability_low_log_prob",
                b0_utility=0.0,
                b1_utility=0.0,
                b0_answer_probability=0.9,
                b0_log_prob=-10.0,
            )
        ).budget
        == BudgetLevel.B0
    )


def test_lewis_lim_falls_back_to_legacy_log_prob_when_answer_probability_is_absent() -> None:
    router = LewisLimConfidenceCoTRouter.fit(
        [
            _router_example(
                "direct_is_good",
                b0_utility=1.0,
                b1_utility=0.0,
                b0_log_prob=0.8,
            ),
            _router_example(
                "cot_is_good",
                b0_utility=0.0,
                b1_utility=1.0,
                b0_log_prob=0.1,
            ),
        ]
    )

    assert router.confidence_kind == "log_prob"
    decision = router.route_example(
        _router_example(
            "legacy_confident",
            b0_utility=0.0,
            b1_utility=0.0,
            b0_log_prob=0.8,
        )
    )
    assert decision.budget == BudgetLevel.B0
    assert decision.fallback is False


def test_lewis_lim_missing_answer_probability_falls_back_to_cot_budget() -> None:
    router = LewisLimConfidenceCoTRouter.fit(
        [
            _router_example(
                "direct_is_good",
                b0_utility=1.0,
                b1_utility=0.0,
                b0_answer_probability=0.9,
            ),
            _router_example(
                "cot_is_good",
                b0_utility=0.0,
                b1_utility=1.0,
                b0_answer_probability=0.1,
            ),
        ]
    )

    decision = router.route_example(
        _router_example(
            "missing_answer_probability",
            b0_utility=1.0,
            b1_utility=0.0,
        )
    )

    assert router.confidence_kind == "answer_probability"
    assert decision.budget == BudgetLevel.B1
    assert decision.fallback is True
    assert decision.note.endswith("missing_b0_answer_probability:fallback=b1")


def test_best_route_bo1_selects_cheapest_accepted_budget_and_falls_back_to_reference() -> None:
    features = _features()
    router = BestRouteBO1BudgetRouter(
        feature_names=(),
        feature_means=(),
        feature_scales=(),
        weights_by_budget={
            BudgetLevel.B0: (),
            BudgetLevel.B1: (),
            BudgetLevel.B2: (),
        },
        bias_by_budget={
            BudgetLevel.B0: 0.2,
            BudgetLevel.B1: 0.8,
            BudgetLevel.B2: 0.9,
        },
        mean_cost_by_budget={
            BudgetLevel.B0: 1.0,
            BudgetLevel.B1: 2.0,
            BudgetLevel.B2: 3.0,
        },
        threshold=0.5,
        reference_budget=BudgetLevel.B2,
        match_tolerance=0.0,
    )

    accepted_decision = router.route(features=features)
    assert accepted_decision.budget == BudgetLevel.B1
    assert accepted_decision.fallback is False

    router.threshold = 1.0
    fallback_decision = router.route(features=features)
    assert fallback_decision.budget == BudgetLevel.B2
    assert fallback_decision.fallback is True
