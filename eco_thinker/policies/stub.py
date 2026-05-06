from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from statistics import median
from typing import Mapping, Sequence

import numpy as np

from eco_thinker.analysis.metrics import safe_mean
from eco_thinker.budgets import DEFAULT_BUDGET_ORDER, BudgetLevel
from eco_thinker.features import PromptFeatures
from eco_thinker.policies.base import PolicyDecision


_ORDER_INDEX = {budget: idx for idx, budget in enumerate(DEFAULT_BUDGET_ORDER)}
DEFAULT_DELTA_FEATURE_NAMES = (
    "prompt_chars",
    "prompt_words",
    "prompt_lines",
    "contains_return_only",
    "contains_reason_briefly",
    "contains_exact_structure",
    "contains_step_literal",
    "contains_percent",
    "contains_dollar",
)
DEFAULT_VALUE_FEATURE_NAMES = (
    "prompt_tokens",
    "prompt_chars",
    "prompt_words",
    "prompt_lines",
    "digit_ratio",
    "whitespace_ratio",
    "contains_return_only",
    "contains_reason_briefly",
    "contains_exact_structure",
    "contains_step_literal",
    "contains_percent",
    "contains_dollar",
    "digit_char_count",
    "number_count",
    "max_number",
    "sum_numbers",
    "operator_count",
)


@dataclass(frozen=True)
class RouterExample:
    """Training/evaluation unit for cheap routing baselines."""

    example_id: str
    environment: str
    task: str
    model: str
    features: PromptFeatures
    utility_by_budget: Mapping[BudgetLevel, float]
    accuracy_by_budget: Mapping[BudgetLevel, float]
    cost_by_budget: Mapping[BudgetLevel, float]
    oracle_budget: BudgetLevel
    # Parsed answer key per budget, populated when raw run files are available.
    # Empty by default for backward compatibility.
    answer_key_by_budget: Mapping[BudgetLevel, str] = None  # type: ignore[assignment]
    # Mean per-token log-probability per budget, filled from raw generation rows.
    log_prob_by_budget: Mapping[BudgetLevel, float] = None  # type: ignore[assignment]
    # Option-level answer confidence fields, filled by enriched raw artifacts.
    answer_confidence_by_budget: Mapping[BudgetLevel, float] = None  # type: ignore[assignment]
    answer_margin_by_budget: Mapping[BudgetLevel, float] = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        if self.answer_key_by_budget is None:
            object.__setattr__(self, "answer_key_by_budget", {})
        if self.log_prob_by_budget is None:
            object.__setattr__(self, "log_prob_by_budget", {})
        if self.answer_confidence_by_budget is None:
            object.__setattr__(self, "answer_confidence_by_budget", {})
        if self.answer_margin_by_budget is None:
            object.__setattr__(self, "answer_margin_by_budget", {})


def _budget_sort_key(item: tuple[BudgetLevel, float]) -> tuple[float, int]:
    budget, score = item
    return (-score, _ORDER_INDEX[budget])


def _select_best_budget(mean_utility: Mapping[BudgetLevel, float]) -> BudgetLevel:
    if not mean_utility:
        return BudgetLevel.B0
    return min(mean_utility.items(), key=_budget_sort_key)[0]


def _mean_utility(examples: Sequence[RouterExample]) -> dict[BudgetLevel, float]:
    totals = defaultdict(float)
    counts = defaultdict(int)
    for example in examples:
        for budget, utility in example.utility_by_budget.items():
            totals[budget] += utility
            counts[budget] += 1

    means: dict[BudgetLevel, float] = {}
    for budget in DEFAULT_BUDGET_ORDER:
        if counts[budget]:
            means[budget] = totals[budget] / counts[budget]
    return means


def _feature_rows(
    examples: Sequence[RouterExample],
    feature_names: Sequence[str],
) -> list[list[float]]:
    rows = []
    for example in examples:
        feature_map = example.features.to_numeric_dict()
        rows.append([feature_map.get(name, 0.0) for name in feature_names])
    return rows


def _fit_linear_ridge(
    *,
    examples: Sequence[RouterExample],
    feature_names: Sequence[str],
    targets: Sequence[float],
    ridge_alpha: float,
) -> tuple[list[float], list[float], list[float], float]:
    if not examples:
        zeros = [0.0] * len(feature_names)
        return zeros, [1.0] * len(feature_names), zeros, 0.0

    x_matrix = np.asarray(_feature_rows(examples, feature_names), dtype=float)
    y_vector = np.asarray([float(value) for value in targets], dtype=float)
    feature_means = x_matrix.mean(axis=0)
    feature_scales = x_matrix.std(axis=0)
    feature_scales[feature_scales == 0] = 1.0
    x_normalized = (x_matrix - feature_means) / feature_scales
    x_design = np.concatenate(
        [np.ones((x_normalized.shape[0], 1), dtype=float), x_normalized],
        axis=1,
    )
    regularizer = ridge_alpha * np.eye(x_design.shape[1], dtype=float)
    regularizer[0, 0] = 0.0
    coefficients = np.linalg.solve(
        x_design.T @ x_design + regularizer,
        x_design.T @ y_vector,
    )
    return (
        feature_means.tolist(),
        feature_scales.tolist(),
        coefficients[1:].tolist(),
        float(coefficients[0]),
    )


def _linear_score(
    *,
    features: PromptFeatures,
    feature_names: Sequence[str],
    feature_means: Sequence[float],
    feature_scales: Sequence[float],
    weights: Sequence[float],
    bias: float,
) -> float:
    feature_map = features.to_numeric_dict()
    score = float(bias)
    for name, mean_value, scale_value, weight in zip(
        feature_names,
        feature_means,
        feature_scales,
        weights,
    ):
        normalized = (feature_map.get(name, 0.0) - mean_value) / scale_value
        score += normalized * weight
    return float(score)


class FixedBudgetPolicy:
    """Always choose one budget; useful as a fixed baseline."""

    def __init__(self, budget: BudgetLevel) -> None:
        self._budget = budget
        self.enabled_budgets = (budget,)

    def route(self, *, features: object) -> PolicyDecision:
        return PolicyDecision(budget=self._budget, fallback=False, note=f"fixed:{self._budget.value}")


class GlobalMeanUtilityRouter:
    """Choose the budget with the highest mean training utility."""

    def __init__(self, *, mean_utility: Mapping[BudgetLevel, float]) -> None:
        self._mean_utility = dict(mean_utility)
        self._best_budget = _select_best_budget(self._mean_utility)
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(cls, examples: Sequence[RouterExample]) -> "GlobalMeanUtilityRouter":
        return cls(mean_utility=_mean_utility(examples))

    def route(self, *, features: object) -> PolicyDecision:
        return PolicyDecision(
            budget=self._best_budget,
            fallback=False,
            note=f"global_mean:{self._best_budget.value}",
        )


class EnvironmentMeanUtilityRouter:
    """Use environment-specific mean utility when available, else global fallback."""

    def __init__(
        self,
        *,
        best_by_environment: Mapping[str, BudgetLevel],
        global_budget: BudgetLevel,
    ) -> None:
        self._best_by_environment = dict(best_by_environment)
        self._global_budget = global_budget
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(cls, examples: Sequence[RouterExample]) -> "EnvironmentMeanUtilityRouter":
        grouped: dict[str, list[RouterExample]] = defaultdict(list)
        for example in examples:
            grouped[example.environment].append(example)

        best_by_environment = {
            environment: _select_best_budget(_mean_utility(group_examples))
            for environment, group_examples in grouped.items()
        }
        global_budget = _select_best_budget(_mean_utility(examples))
        return cls(best_by_environment=best_by_environment, global_budget=global_budget)

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(budget=self._global_budget, fallback=True, note="env_mean:invalid_features")

        if features.environment in self._best_by_environment:
            budget = self._best_by_environment[features.environment]
            return PolicyDecision(budget=budget, fallback=False, note=f"env_mean:{features.environment}")

        return PolicyDecision(
            budget=self._global_budget,
            fallback=True,
            note=f"env_mean:fallback_global:{features.environment}",
        )


class EnvironmentPromptBucketRouter:
    """
    Split each environment by prompt length and select the best budget per bucket.
    """

    def __init__(
        self,
        *,
        thresholds: Mapping[str, float],
        best_by_bucket: Mapping[tuple[str, str], BudgetLevel],
        best_by_environment: Mapping[str, BudgetLevel],
        global_budget: BudgetLevel,
    ) -> None:
        self._thresholds = dict(thresholds)
        self._best_by_bucket = dict(best_by_bucket)
        self._best_by_environment = dict(best_by_environment)
        self._global_budget = global_budget
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(cls, examples: Sequence[RouterExample]) -> "EnvironmentPromptBucketRouter":
        env_examples: dict[str, list[RouterExample]] = defaultdict(list)
        for example in examples:
            env_examples[example.environment].append(example)

        thresholds = {
            environment: float(median([example.features.prompt_tokens for example in group_examples]))
            for environment, group_examples in env_examples.items()
        }

        best_by_bucket: dict[tuple[str, str], BudgetLevel] = {}
        best_by_environment: dict[str, BudgetLevel] = {}
        for environment, group_examples in env_examples.items():
            best_by_environment[environment] = _select_best_budget(_mean_utility(group_examples))
            bucket_groups: dict[str, list[RouterExample]] = defaultdict(list)
            for example in group_examples:
                bucket_groups[_bucket_name(example.features.prompt_tokens, thresholds[environment])].append(example)
            for bucket_name, bucket_examples in bucket_groups.items():
                best_by_bucket[(environment, bucket_name)] = _select_best_budget(_mean_utility(bucket_examples))

        global_budget = _select_best_budget(_mean_utility(examples))
        return cls(
            thresholds=thresholds,
            best_by_bucket=best_by_bucket,
            best_by_environment=best_by_environment,
            global_budget=global_budget,
        )

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(budget=self._global_budget, fallback=True, note="env_bucket:invalid_features")

        threshold = self._thresholds.get(features.environment)
        if threshold is None:
            return PolicyDecision(
                budget=self._global_budget,
                fallback=True,
                note=f"env_bucket:fallback_global:{features.environment}",
            )

        bucket = _bucket_name(features.prompt_tokens, threshold)
        if (features.environment, bucket) in self._best_by_bucket:
            budget = self._best_by_bucket[(features.environment, bucket)]
            return PolicyDecision(
                budget=budget,
                fallback=False,
                note=f"env_bucket:{features.environment}:{bucket}",
            )

        if features.environment in self._best_by_environment:
            budget = self._best_by_environment[features.environment]
            return PolicyDecision(
                budget=budget,
                fallback=True,
                note=f"env_bucket:fallback_env:{features.environment}:{bucket}",
            )

        return PolicyDecision(
            budget=self._global_budget,
            fallback=True,
            note=f"env_bucket:fallback_global:{features.environment}:{bucket}",
        )


def _bucket_name(prompt_tokens: int, threshold: float) -> str:
    return "short" if float(prompt_tokens) <= threshold else "long"


class PromptStyleRuleRouter:
    """A hand-written b0/b1 rule using prompt wrapper cues only."""

    def __init__(self) -> None:
        self.enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)

    @classmethod
    def fit(cls, examples: Sequence[RouterExample]) -> "PromptStyleRuleRouter":
        return cls()

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(budget=BudgetLevel.B0, fallback=True, note="prompt_rule:invalid_features")

        use_b1 = bool(
            features.contains_reason_briefly
            or features.contains_exact_structure
            or features.contains_step_literal
        )
        budget = BudgetLevel.B1 if use_b1 else BudgetLevel.B0
        note = "prompt_rule:b1" if use_b1 else "prompt_rule:b0"
        return PolicyDecision(budget=budget, fallback=False, note=note)


class DifficultyBudgetRouter:
    """
    Predict the oracle budget class from cheap prompt-side features.

    This is a family-faithful proxy for difficulty-routing baselines:
    easier examples should map to cheaper budgets, harder ones to larger budgets.
    """

    def __init__(
        self,
        *,
        feature_names: Sequence[str],
        feature_means: Sequence[float],
        feature_scales: Sequence[float],
        weights_by_budget: Mapping[BudgetLevel, Sequence[float]],
        bias_by_budget: Mapping[BudgetLevel, float],
    ) -> None:
        self.feature_names = tuple(feature_names)
        self.feature_means = tuple(float(value) for value in feature_means)
        self.feature_scales = tuple(float(value) for value in feature_scales)
        self.weights_by_budget = {
            budget: tuple(float(value) for value in weights)
            for budget, weights in weights_by_budget.items()
        }
        self.bias_by_budget = {
            budget: float(value) for budget, value in bias_by_budget.items()
        }
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_VALUE_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "DifficultyBudgetRouter":
        if not examples:
            zeros = [0.0] * len(feature_names)
            return cls(
                feature_names=feature_names,
                feature_means=zeros,
                feature_scales=[1.0] * len(feature_names),
                weights_by_budget={budget: zeros for budget in DEFAULT_BUDGET_ORDER},
                bias_by_budget={budget: 0.0 for budget in DEFAULT_BUDGET_ORDER},
            )

        rows = []
        labels = []
        for example in examples:
            feature_map = example.features.to_numeric_dict()
            rows.append([feature_map.get(name, 0.0) for name in feature_names])
            labels.append(example.oracle_budget)

        x_matrix = np.asarray(rows, dtype=float)
        feature_means = x_matrix.mean(axis=0)
        feature_scales = x_matrix.std(axis=0)
        feature_scales[feature_scales == 0] = 1.0
        x_normalized = (x_matrix - feature_means) / feature_scales
        x_design = np.concatenate(
            [np.ones((x_normalized.shape[0], 1), dtype=float), x_normalized],
            axis=1,
        )
        regularizer = ridge_alpha * np.eye(x_design.shape[1], dtype=float)
        regularizer[0, 0] = 0.0

        weights_by_budget: dict[BudgetLevel, Sequence[float]] = {}
        bias_by_budget: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            y_vector = np.asarray(
                [1.0 if label == budget else 0.0 for label in labels],
                dtype=float,
            )
            coefficients = np.linalg.solve(
                x_design.T @ x_design + regularizer,
                x_design.T @ y_vector,
            )
            bias_by_budget[budget] = float(coefficients[0])
            weights_by_budget[budget] = coefficients[1:].tolist()

        return cls(
            feature_names=feature_names,
            feature_means=feature_means.tolist(),
            feature_scales=feature_scales.tolist(),
            weights_by_budget=weights_by_budget,
            bias_by_budget=bias_by_budget,
        )

    def score_budgets(self, *, features: PromptFeatures) -> dict[BudgetLevel, float]:
        feature_map = features.to_numeric_dict()
        scores: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            score = self.bias_by_budget.get(budget, 0.0)
            for name, mean_value, scale_value, weight in zip(
                self.feature_names,
                self.feature_means,
                self.feature_scales,
                self.weights_by_budget.get(budget, ()),
            ):
                normalized = (feature_map.get(name, 0.0) - mean_value) / scale_value
                score += weight * normalized
            scores[budget] = float(score)
        return scores

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="difficulty_router:invalid_features",
            )
        scores = self.score_budgets(features=features)
        selected_budget = max(
            DEFAULT_BUDGET_ORDER,
            key=lambda budget: (scores.get(budget, float("-inf")), -_ORDER_INDEX[budget]),
        )
        note = "difficulty_scores:" + ",".join(
            f"{budget.value}={scores[budget]:.3f}" for budget in DEFAULT_BUDGET_ORDER
        )
        return PolicyDecision(budget=selected_budget, fallback=False, note=note)


class ConfidenceEarlyStopRouter:
    """
    Confidence-gated early-stop proxy baseline.

    The router learns cheap prompt-side confidence predictors for correctness
    under B0/B1/B2, then stops at the first budget whose predicted confidence
    clears a source-tuned threshold. This is an honest proxy for the
    confidence/early-stop family: it does not claim token-level halting, but it
    does implement the same decision pattern of "stop when confident enough,
    otherwise escalate compute".
    """

    def __init__(
        self,
        *,
        feature_names: Sequence[str],
        feature_means: Sequence[float],
        feature_scales: Sequence[float],
        weights_by_budget: Mapping[BudgetLevel, Sequence[float]],
        bias_by_budget: Mapping[BudgetLevel, float],
        threshold_b0: float,
        threshold_b1: float,
    ) -> None:
        self.feature_names = tuple(feature_names)
        self.feature_means = tuple(float(value) for value in feature_means)
        self.feature_scales = tuple(float(value) for value in feature_scales)
        self.weights_by_budget = {
            budget: tuple(float(value) for value in weights)
            for budget, weights in weights_by_budget.items()
        }
        self.bias_by_budget = {
            budget: float(value) for budget, value in bias_by_budget.items()
        }
        self.threshold_b0 = float(threshold_b0)
        self.threshold_b1 = float(threshold_b1)
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_VALUE_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "ConfidenceEarlyStopRouter":
        if not examples:
            zeros = [0.0] * len(feature_names)
            return cls(
                feature_names=feature_names,
                feature_means=zeros,
                feature_scales=[1.0] * len(feature_names),
                weights_by_budget={budget: zeros for budget in DEFAULT_BUDGET_ORDER},
                bias_by_budget={budget: 0.0 for budget in DEFAULT_BUDGET_ORDER},
                threshold_b0=-1.0,
                threshold_b1=1.0,
            )

        rows = []
        for example in examples:
            feature_map = example.features.to_numeric_dict()
            rows.append([feature_map.get(name, 0.0) for name in feature_names])

        x_matrix = np.asarray(rows, dtype=float)
        feature_means = x_matrix.mean(axis=0)
        feature_scales = x_matrix.std(axis=0)
        feature_scales[feature_scales == 0] = 1.0
        x_normalized = (x_matrix - feature_means) / feature_scales
        x_design = np.concatenate(
            [np.ones((x_normalized.shape[0], 1), dtype=float), x_normalized],
            axis=1,
        )
        regularizer = ridge_alpha * np.eye(x_design.shape[1], dtype=float)
        regularizer[0, 0] = 0.0

        weights_by_budget: dict[BudgetLevel, list[float]] = {}
        bias_by_budget: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            y_vector = np.asarray(
                [float(example.accuracy_by_budget.get(budget, 0.0)) for example in examples],
                dtype=float,
            )
            coefficients = np.linalg.solve(
                x_design.T @ x_design + regularizer,
                x_design.T @ y_vector,
            )
            bias_by_budget[budget] = float(coefficients[0])
            weights_by_budget[budget] = coefficients[1:].tolist()

        provisional = cls(
            feature_names=feature_names,
            feature_means=feature_means.tolist(),
            feature_scales=feature_scales.tolist(),
            weights_by_budget=weights_by_budget,
            bias_by_budget=bias_by_budget,
            threshold_b0=0.5,
            threshold_b1=0.5,
        )

        scored_examples: list[tuple[RouterExample, dict[BudgetLevel, float]]] = []
        candidate_threshold_b0 = {0.5}
        candidate_threshold_b1 = {0.5}
        for example in examples:
            predicted_confidence = provisional.predict_confidences(features=example.features)
            candidate_threshold_b0.add(round(predicted_confidence[BudgetLevel.B0], 6))
            candidate_threshold_b1.add(round(predicted_confidence[BudgetLevel.B1], 6))
            scored_examples.append((example, predicted_confidence))

        best_thresholds = (0.5, 0.5)
        best_score = (float("-inf"), float("inf"), 0.0)
        for threshold_b0 in sorted(candidate_threshold_b0):
            for threshold_b1 in sorted(candidate_threshold_b1):
                utilities = []
                costs = []
                for example, predicted_confidence in scored_examples:
                    if predicted_confidence[BudgetLevel.B0] >= threshold_b0:
                        selected_budget = BudgetLevel.B0
                    elif predicted_confidence[BudgetLevel.B1] >= threshold_b1:
                        selected_budget = BudgetLevel.B1
                    else:
                        selected_budget = BudgetLevel.B2
                    utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
                    costs.append(float(example.cost_by_budget.get(selected_budget, 0.0)))
                score = (safe_mean(utilities), -safe_mean(costs), threshold_b0 + threshold_b1)
                if score > best_score:
                    best_score = score
                    best_thresholds = (threshold_b0, threshold_b1)

        return cls(
            feature_names=feature_names,
            feature_means=feature_means.tolist(),
            feature_scales=feature_scales.tolist(),
            weights_by_budget=weights_by_budget,
            bias_by_budget=bias_by_budget,
            threshold_b0=best_thresholds[0],
            threshold_b1=best_thresholds[1],
        )

    def predict_confidences(self, *, features: PromptFeatures) -> dict[BudgetLevel, float]:
        feature_map = features.to_numeric_dict()
        confidences: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            score = self.bias_by_budget.get(budget, 0.0)
            weights = self.weights_by_budget.get(budget, ())
            for name, mean_value, scale_value, weight in zip(
                self.feature_names,
                self.feature_means,
                self.feature_scales,
                weights,
            ):
                normalized = (feature_map.get(name, 0.0) - mean_value) / scale_value
                score += weight * normalized
            confidences[budget] = float(np.clip(score, 0.0, 1.0))
        return confidences

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="confidence_early_stop:invalid_features",
            )

        predicted_confidence = self.predict_confidences(features=features)
        if predicted_confidence[BudgetLevel.B0] >= self.threshold_b0:
            selected_budget = BudgetLevel.B0
        elif predicted_confidence[BudgetLevel.B1] >= self.threshold_b1:
            selected_budget = BudgetLevel.B1
        else:
            selected_budget = BudgetLevel.B2

        return PolicyDecision(
            budget=selected_budget,
            fallback=False,
            note=(
                f"confidence_early_stop:{selected_budget.value}:"
                f"p0={predicted_confidence[BudgetLevel.B0]:.3f}:"
                f"t0={self.threshold_b0:.3f}:"
                f"p1={predicted_confidence[BudgetLevel.B1]:.3f}:"
                f"t1={self.threshold_b1:.3f}:"
                f"p2={predicted_confidence[BudgetLevel.B2]:.3f}"
            ),
        )


class LewisLimConfidenceCoTRouter:
    """
    Lewis-Lim-style confidence-gated CoT baseline.

    The paper gates CoT by first producing a direct answer and then invoking CoT
    only when direct-answer confidence is low. Enriched artifacts can provide
    answer-option probability or answer margin for the direct budget. Older raw
    artifacts fall back to B0 mean generated-token log probability as a
    transparent perplexity proxy.
    """

    def __init__(
        self,
        *,
        threshold: float,
        fallback_budget: BudgetLevel,
        confidence_kind: str,
        direct_budget: BudgetLevel = BudgetLevel.B0,
        cot_budget: BudgetLevel = BudgetLevel.B1,
    ) -> None:
        self.threshold = float(threshold)
        self.fallback_budget = fallback_budget
        self.confidence_kind = confidence_kind
        self.direct_budget = direct_budget
        self.cot_budget = cot_budget
        self.enabled_budgets = (direct_budget, cot_budget)

    @staticmethod
    def _confidence_for_example(
        example: RouterExample,
        *,
        budget: BudgetLevel,
        confidence_kind: str,
    ) -> float | None:
        if confidence_kind == "answer_probability":
            return (example.answer_confidence_by_budget or {}).get(budget)
        if confidence_kind == "answer_margin":
            return (example.answer_margin_by_budget or {}).get(budget)
        if confidence_kind == "log_prob":
            return (example.log_prob_by_budget or {}).get(budget)
        return None

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        direct_budget: BudgetLevel = BudgetLevel.B0,
        cot_budget: BudgetLevel = BudgetLevel.B1,
    ) -> "LewisLimConfidenceCoTRouter":
        if not examples:
            return cls(
                threshold=float("inf"),
                fallback_budget=cot_budget,
                confidence_kind="answer_probability",
                direct_budget=direct_budget,
                cot_budget=cot_budget,
            )

        mean_utility = _mean_utility(examples)
        fallback_budget = max(
            (direct_budget, cot_budget),
            key=lambda budget: (
                float(mean_utility.get(budget, float("-inf"))),
                -_ORDER_INDEX[budget],
            ),
        )

        confidence_kind = ""
        for candidate_kind in ("answer_probability", "answer_margin", "log_prob"):
            if any(
                cls._confidence_for_example(
                    example,
                    budget=direct_budget,
                    confidence_kind=candidate_kind,
                )
                is not None
                for example in examples
            ):
                confidence_kind = candidate_kind
                break

        if not confidence_kind:
            return cls(
                threshold=float("inf"),
                fallback_budget=fallback_budget,
                confidence_kind="answer_probability",
                direct_budget=direct_budget,
                cot_budget=cot_budget,
            )

        scored_examples: list[tuple[RouterExample, float]] = []
        candidate_thresholds: set[float] = set()
        for example in examples:
            confidence = cls._confidence_for_example(
                example,
                budget=direct_budget,
                confidence_kind=confidence_kind,
            )
            if confidence is None:
                continue
            confidence = float(confidence)
            scored_examples.append((example, confidence))
            candidate_thresholds.add(round(confidence, 6))

        if not scored_examples:
            return cls(
                threshold=float("inf"),
                fallback_budget=fallback_budget,
                confidence_kind=confidence_kind,
                direct_budget=direct_budget,
                cot_budget=cot_budget,
            )

        low = min(candidate_thresholds)
        high = max(candidate_thresholds)
        candidate_thresholds.add(low - 1e-6)
        candidate_thresholds.add(high + 1e-6)

        best_threshold = float("inf")
        best_score = (float("-inf"), float("-inf"), float("-inf"))
        for threshold in sorted(candidate_thresholds):
            utilities: list[float] = []
            costs: list[float] = []
            direct_count = 0
            for example, confidence in scored_examples:
                selected_budget = direct_budget if confidence >= threshold else cot_budget
                if selected_budget == direct_budget:
                    direct_count += 1
                utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
                costs.append(float(example.cost_by_budget.get(selected_budget, 0.0)))
            direct_rate = float(direct_count / len(scored_examples)) if scored_examples else 0.0
            score = (safe_mean(utilities), -safe_mean(costs), direct_rate)
            if score > best_score:
                best_score = score
                best_threshold = float(threshold)

        return cls(
            threshold=best_threshold,
            fallback_budget=fallback_budget,
            confidence_kind=confidence_kind,
            direct_budget=direct_budget,
            cot_budget=cot_budget,
        )

    def route_example(self, example: RouterExample) -> PolicyDecision:
        confidence = self._confidence_for_example(
            example,
            budget=self.direct_budget,
            confidence_kind=self.confidence_kind,
        )
        if confidence is None:
            missing_budget = (
                self.cot_budget
                if self.confidence_kind in {"answer_probability", "answer_margin"}
                else self.fallback_budget
            )
            return PolicyDecision(
                budget=missing_budget,
                fallback=True,
                note=(
                    "lewis_lim_confidence_cot:"
                    f"missing_{self.direct_budget.value}_{self.confidence_kind}:"
                    f"fallback={missing_budget.value}"
                ),
            )

        confidence = float(confidence)
        selected_budget = self.direct_budget if confidence >= self.threshold else self.cot_budget
        return PolicyDecision(
            budget=selected_budget,
            fallback=False,
            note=(
                f"lewis_lim_confidence_cot:{selected_budget.value}:"
                f"{self.direct_budget.value}_{self.confidence_kind}={confidence:.3f}:"
                f"threshold={self.threshold:.3f}"
            ),
        )

    def route(self, *, features: object) -> PolicyDecision:
        return PolicyDecision(
            budget=self.fallback_budget,
            fallback=True,
            note=(
                "lewis_lim_confidence_cot:example_required:"
                f"fallback={self.fallback_budget.value}"
            ),
        )


class DeltaUtilityRidgeRouter:
    """Predict delta_u = u(b1) - u(b0) from cheap prompt-side features."""

    def __init__(
        self,
        *,
        feature_names: Sequence[str],
        feature_means: Sequence[float],
        feature_scales: Sequence[float],
        weights: Sequence[float],
        bias: float,
    ) -> None:
        self.feature_names = tuple(feature_names)
        self.feature_means = tuple(float(value) for value in feature_means)
        self.feature_scales = tuple(float(value) for value in feature_scales)
        self.weights = tuple(float(value) for value in weights)
        self.bias = float(bias)
        self.enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_DELTA_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "DeltaUtilityRidgeRouter":
        if not examples:
            zeros = [0.0] * len(feature_names)
            return cls(
                feature_names=feature_names,
                feature_means=zeros,
                feature_scales=[1.0] * len(feature_names),
                weights=zeros,
                bias=0.0,
            )

        rows = []
        targets = []
        for example in examples:
            feature_map = example.features.to_numeric_dict()
            rows.append([feature_map.get(name, 0.0) for name in feature_names])
            targets.append(
                float(example.utility_by_budget.get(BudgetLevel.B1, 0.0))
                - float(example.utility_by_budget.get(BudgetLevel.B0, 0.0))
            )

        x_matrix = np.asarray(rows, dtype=float)
        y_vector = np.asarray(targets, dtype=float)

        feature_means = x_matrix.mean(axis=0)
        feature_scales = x_matrix.std(axis=0)
        feature_scales[feature_scales == 0] = 1.0
        x_normalized = (x_matrix - feature_means) / feature_scales
        x_design = np.concatenate(
            [np.ones((x_normalized.shape[0], 1), dtype=float), x_normalized],
            axis=1,
        )
        regularizer = ridge_alpha * np.eye(x_design.shape[1], dtype=float)
        regularizer[0, 0] = 0.0
        coefficients = np.linalg.solve(
            x_design.T @ x_design + regularizer,
            x_design.T @ y_vector,
        )

        return cls(
            feature_names=feature_names,
            feature_means=feature_means.tolist(),
            feature_scales=feature_scales.tolist(),
            weights=coefficients[1:].tolist(),
            bias=float(coefficients[0]),
        )

    def predict_delta(self, *, features: PromptFeatures) -> float:
        feature_map = features.to_numeric_dict()
        score = self.bias
        for name, mean_value, scale_value, weight in zip(
            self.feature_names,
            self.feature_means,
            self.feature_scales,
            self.weights,
        ):
            normalized = (feature_map.get(name, 0.0) - mean_value) / scale_value
            score += weight * normalized
        return float(score)

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(budget=BudgetLevel.B0, fallback=True, note="delta_ridge:invalid_features")

        predicted_delta = self.predict_delta(features=features)
        budget = BudgetLevel.B1 if predicted_delta > 0.0 else BudgetLevel.B0
        return PolicyDecision(
            budget=budget,
            fallback=False,
            note=f"delta_u_b1_b0={predicted_delta:.3f}",
        )


class DeltaThresholdRouter:
    """Predict delta_u(b1-b0) and choose a conservative threshold on source data."""

    def __init__(
        self,
        *,
        delta_router: DeltaUtilityRidgeRouter,
        threshold: float,
    ) -> None:
        self._delta_router = delta_router
        self._threshold = float(threshold)
        self.enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_DELTA_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "DeltaThresholdRouter":
        delta_router = DeltaUtilityRidgeRouter.fit(
            examples,
            feature_names=feature_names,
            ridge_alpha=ridge_alpha,
        )
        candidate_thresholds = {0.0}
        scored_examples: list[tuple[RouterExample, float]] = []
        for example in examples:
            predicted_delta = float(delta_router.predict_delta(features=example.features))
            candidate_thresholds.add(round(predicted_delta, 6))
            scored_examples.append((example, predicted_delta))

        best_threshold = 0.0
        best_score = (float("-inf"), 0.0)
        for threshold in sorted(candidate_thresholds):
            utilities = []
            for example, predicted_delta in scored_examples:
                selected_budget = BudgetLevel.B1 if predicted_delta > threshold else BudgetLevel.B0
                utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
            score = (safe_mean(utilities), -threshold)
            if score > best_score:
                best_score = score
                best_threshold = threshold

        return cls(delta_router=delta_router, threshold=best_threshold)

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="delta_threshold:invalid_features",
            )

        predicted_delta = float(self._delta_router.predict_delta(features=features))
        budget = BudgetLevel.B1 if predicted_delta > self._threshold else BudgetLevel.B0
        return PolicyDecision(
            budget=budget,
            fallback=False,
            note=f"delta_threshold:{budget.value}:delta={predicted_delta:.3f}:threshold={self._threshold:.3f}",
        )


class GroupRobustDeltaThresholdRouter:
    """Predict delta_u(b1-b0) and tune the threshold for worst-group source utility."""

    def __init__(
        self,
        *,
        delta_router: DeltaUtilityRidgeRouter,
        threshold: float,
    ) -> None:
        self._delta_router = delta_router
        self._threshold = float(threshold)
        self.enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_DELTA_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "GroupRobustDeltaThresholdRouter":
        delta_router = DeltaUtilityRidgeRouter.fit(
            examples,
            feature_names=feature_names,
            ridge_alpha=ridge_alpha,
        )
        candidate_thresholds = {0.0}
        scored_examples: list[tuple[RouterExample, float]] = []
        for example in examples:
            predicted_delta = float(delta_router.predict_delta(features=example.features))
            candidate_thresholds.add(round(predicted_delta, 6))
            scored_examples.append((example, predicted_delta))

        best_threshold = 0.0
        best_score = (float("-inf"), float("-inf"), 0.0)
        for threshold in sorted(candidate_thresholds):
            utilities_by_environment: dict[str, list[float]] = defaultdict(list)
            all_utilities: list[float] = []
            for example, predicted_delta in scored_examples:
                selected_budget = BudgetLevel.B1 if predicted_delta > threshold else BudgetLevel.B0
                utility = float(example.utility_by_budget.get(selected_budget, 0.0))
                utilities_by_environment[example.environment].append(utility)
                all_utilities.append(utility)
            worst_group_utility = min(
                (safe_mean(values) for values in utilities_by_environment.values()),
                default=float("-inf"),
            )
            mean_utility = safe_mean(all_utilities)
            score = (worst_group_utility, mean_utility, -threshold)
            if score > best_score:
                best_score = score
                best_threshold = threshold

        return cls(delta_router=delta_router, threshold=best_threshold)

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="group_delta_threshold:invalid_features",
            )

        predicted_delta = float(self._delta_router.predict_delta(features=features))
        budget = BudgetLevel.B1 if predicted_delta > self._threshold else BudgetLevel.B0
        return PolicyDecision(
            budget=budget,
            fallback=False,
            note=(
                f"group_delta_threshold:{budget.value}:delta={predicted_delta:.3f}:"
                f"threshold={self._threshold:.3f}"
            ),
        )


class DeltaSupportCalibratedRouter:
    """
    Source-calibrated delta router with an explicit support guard.

    The router first learns a `delta_u(b1-b0)` predictor and the source-optimal
    delta threshold. It then calibrates a feature-space support threshold on
    source examples and only keeps the B1 decision when the prompt stays within
    the source support envelope. This is a cheap proxy for shift-aware fallback:
    unfamiliar prompts are routed back to B0.
    """

    def __init__(
        self,
        *,
        delta_router: DeltaUtilityRidgeRouter,
        delta_threshold: float,
        support_threshold: float,
        utility_slack: float,
    ) -> None:
        self._delta_router = delta_router
        self._delta_threshold = float(delta_threshold)
        self._support_threshold = float(support_threshold)
        self._utility_slack = float(utility_slack)
        self.enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_DELTA_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
        utility_slack: float = 0.02,
    ) -> "DeltaSupportCalibratedRouter":
        delta_router = DeltaUtilityRidgeRouter.fit(
            examples,
            feature_names=feature_names,
            ridge_alpha=ridge_alpha,
        )
        if not examples:
            return cls(
                delta_router=delta_router,
                delta_threshold=0.0,
                support_threshold=float("inf"),
                utility_slack=utility_slack,
            )

        scored_examples: list[tuple[RouterExample, float, float]] = []
        candidate_delta_thresholds = {0.0}
        candidate_support_thresholds = set()
        for example in examples:
            predicted_delta = float(delta_router.predict_delta(features=example.features))
            support_distance = _support_distance(delta_router, example.features)
            candidate_delta_thresholds.add(round(predicted_delta, 6))
            candidate_support_thresholds.add(round(support_distance, 6))
            scored_examples.append((example, predicted_delta, support_distance))

        base_delta_threshold = 0.0
        base_source_utility = float("-inf")
        for threshold in sorted(candidate_delta_thresholds):
            utilities = []
            for example, predicted_delta, _support_distance_value in scored_examples:
                selected_budget = BudgetLevel.B1 if predicted_delta > threshold else BudgetLevel.B0
                utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
            mean_utility = safe_mean(utilities)
            if mean_utility > base_source_utility:
                base_source_utility = mean_utility
                base_delta_threshold = threshold

        if candidate_support_thresholds:
            candidate_support_thresholds.add(max(candidate_support_thresholds) + 1.0)
        else:
            candidate_support_thresholds.add(float("inf"))

        calibrated_support_threshold = float("inf")
        for threshold in sorted(candidate_support_thresholds):
            utilities = []
            for example, predicted_delta, support_distance in scored_examples:
                selected_budget = (
                    BudgetLevel.B1
                    if predicted_delta > base_delta_threshold and support_distance <= threshold
                    else BudgetLevel.B0
                )
                utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
            mean_utility = safe_mean(utilities)
            if mean_utility >= (base_source_utility - utility_slack):
                calibrated_support_threshold = threshold
                break

        return cls(
            delta_router=delta_router,
            delta_threshold=base_delta_threshold,
            support_threshold=calibrated_support_threshold,
            utility_slack=utility_slack,
        )

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="delta_support_guard:invalid_features",
            )

        predicted_delta = float(self._delta_router.predict_delta(features=features))
        support_distance = _support_distance(self._delta_router, features)
        if support_distance > self._support_threshold:
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note=(
                    "delta_support_guard:b0:"
                    f"delta={predicted_delta:.3f}:"
                    f"delta_threshold={self._delta_threshold:.3f}:"
                    f"support={support_distance:.3f}:"
                    f"support_threshold={self._support_threshold:.3f}:"
                    f"utility_slack={self._utility_slack:.3f}"
                ),
            )

        budget = BudgetLevel.B1 if predicted_delta > self._delta_threshold else BudgetLevel.B0
        return PolicyDecision(
            budget=budget,
            fallback=False,
            note=(
                f"delta_support_guard:{budget.value}:"
                f"delta={predicted_delta:.3f}:"
                f"delta_threshold={self._delta_threshold:.3f}:"
                f"support={support_distance:.3f}:"
                f"support_threshold={self._support_threshold:.3f}:"
                f"utility_slack={self._utility_slack:.3f}"
            ),
        )


class SourceCompositionAwareTwoStageRouter:
    """
    Two-stage b0/b1 router that first identifies positive source environments
    and then applies a conservative support gate inside that subset.

    The router is intentionally small:
    - learn the delta expert only from source environments with positive b1-b0 utility
    - calibrate a support threshold only on those positive-source examples
    - fallback to B0 for out-of-support or invalid inputs
    """

    def __init__(
        self,
        *,
        delta_router: DeltaUtilityRidgeRouter,
        delta_threshold: float,
        support_threshold: float,
        positive_source_environments: Sequence[str],
        utility_slack: float,
    ) -> None:
        self._delta_router = delta_router
        self._delta_threshold = float(delta_threshold)
        self._support_threshold = float(support_threshold)
        self._positive_source_environments = tuple(positive_source_environments)
        self._utility_slack = float(utility_slack)
        self.enabled_budgets = (BudgetLevel.B0, BudgetLevel.B1)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_DELTA_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
        utility_slack: float = 0.02,
    ) -> "SourceCompositionAwareTwoStageRouter":
        positive_source_environments = _positive_source_environments(examples)
        positive_examples = [
            example for example in examples if example.environment in positive_source_environments
        ]
        if not positive_examples:
            return cls(
                delta_router=DeltaUtilityRidgeRouter.fit(
                    [],
                    feature_names=feature_names,
                    ridge_alpha=ridge_alpha,
                ),
                delta_threshold=float("inf"),
                support_threshold=float("inf"),
                positive_source_environments=tuple(),
                utility_slack=utility_slack,
            )

        delta_threshold_router = DeltaThresholdRouter.fit(
            positive_examples,
            feature_names=feature_names,
            ridge_alpha=ridge_alpha,
        )
        delta_router = delta_threshold_router._delta_router
        delta_threshold = delta_threshold_router._threshold

        scored_examples: list[tuple[RouterExample, float, float]] = []
        candidate_support_thresholds = set()
        for example in positive_examples:
            predicted_delta = float(delta_router.predict_delta(features=example.features))
            support_distance = _support_distance(delta_router, example.features)
            candidate_support_thresholds.add(round(support_distance, 6))
            scored_examples.append((example, predicted_delta, support_distance))

        source_utilities = []
        for example, predicted_delta, _support_distance_value in scored_examples:
            selected_budget = BudgetLevel.B1 if predicted_delta > delta_threshold else BudgetLevel.B0
            source_utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
        base_source_utility = safe_mean(source_utilities)

        if candidate_support_thresholds:
            candidate_support_thresholds.add(max(candidate_support_thresholds) + 1.0)
        else:
            candidate_support_thresholds.add(float("inf"))

        calibrated_support_threshold = float("inf")
        for threshold in sorted(candidate_support_thresholds):
            utilities = []
            for example, predicted_delta, support_distance in scored_examples:
                selected_budget = (
                    BudgetLevel.B1
                    if predicted_delta > delta_threshold and support_distance <= threshold
                    else BudgetLevel.B0
                )
                utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
            mean_utility = safe_mean(utilities)
            if mean_utility >= (base_source_utility - utility_slack):
                calibrated_support_threshold = threshold
                break

        return cls(
            delta_router=delta_router,
            delta_threshold=delta_threshold,
            support_threshold=calibrated_support_threshold,
            positive_source_environments=positive_source_environments,
            utility_slack=utility_slack,
        )

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="source_two_stage:invalid_features",
            )

        if not self._positive_source_environments:
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="source_two_stage:b0:no_positive_source",
            )

        predicted_delta = float(self._delta_router.predict_delta(features=features))
        support_distance = _support_distance(self._delta_router, features)
        if support_distance > self._support_threshold:
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note=(
                    "source_two_stage:b0:"
                    f"delta={predicted_delta:.3f}:"
                    f"delta_threshold={self._delta_threshold:.3f}:"
                    f"support={support_distance:.3f}:"
                    f"support_threshold={self._support_threshold:.3f}:"
                    f"positive_source={'+'.join(self._positive_source_environments) or 'none'}:"
                    f"utility_slack={self._utility_slack:.3f}"
                ),
            )

        budget = BudgetLevel.B1 if predicted_delta > self._delta_threshold else BudgetLevel.B0
        return PolicyDecision(
            budget=budget,
            fallback=False,
            note=(
                f"source_two_stage:{budget.value}:"
                f"delta={predicted_delta:.3f}:"
                f"delta_threshold={self._delta_threshold:.3f}:"
                f"support={support_distance:.3f}:"
                f"support_threshold={self._support_threshold:.3f}:"
                f"positive_source={'+'.join(self._positive_source_environments) or 'none'}:"
                f"utility_slack={self._utility_slack:.3f}"
            ),
        )


def _positive_source_environments(examples: Sequence[RouterExample]) -> tuple[str, ...]:
    env_to_deltas: dict[str, list[float]] = defaultdict(list)
    for example in examples:
        delta = float(example.utility_by_budget.get(BudgetLevel.B1, 0.0)) - float(
            example.utility_by_budget.get(BudgetLevel.B0, 0.0)
        )
        env_to_deltas[example.environment].append(delta)

    positive_environments = [
        environment
        for environment, deltas in sorted(env_to_deltas.items())
        if safe_mean(deltas) > 0.0
    ]
    return tuple(positive_environments)


def _support_distance(
    delta_router: DeltaUtilityRidgeRouter,
    features: PromptFeatures,
) -> float:
    feature_map = features.to_numeric_dict()
    squared_terms = []
    for name, mean_value, scale_value in zip(
        delta_router.feature_names,
        delta_router.feature_means,
        delta_router.feature_scales,
    ):
        normalized = (feature_map.get(name, 0.0) - mean_value) / scale_value
        squared_terms.append(normalized * normalized)
    if not squared_terms:
        return 0.0
    return float(np.sqrt(np.mean(np.asarray(squared_terms, dtype=float))))


class PerBudgetValueRidgeRouter:
    """Predict utility for each budget directly from cheap prompt-side features."""

    def __init__(
        self,
        *,
        feature_names: Sequence[str],
        feature_means: Sequence[float],
        feature_scales: Sequence[float],
        weights_by_budget: Mapping[BudgetLevel, Sequence[float]],
        bias_by_budget: Mapping[BudgetLevel, float],
    ) -> None:
        self.feature_names = tuple(feature_names)
        self.feature_means = tuple(float(value) for value in feature_means)
        self.feature_scales = tuple(float(value) for value in feature_scales)
        self.weights_by_budget = {
            budget: tuple(float(value) for value in weights)
            for budget, weights in weights_by_budget.items()
        }
        self.bias_by_budget = {budget: float(value) for budget, value in bias_by_budget.items()}
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_VALUE_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "PerBudgetValueRidgeRouter":
        if not examples:
            zeros = [0.0] * len(feature_names)
            return cls(
                feature_names=feature_names,
                feature_means=zeros,
                feature_scales=[1.0] * len(feature_names),
                weights_by_budget={budget: zeros for budget in DEFAULT_BUDGET_ORDER},
                bias_by_budget={budget: 0.0 for budget in DEFAULT_BUDGET_ORDER},
            )

        rows = []
        for example in examples:
            feature_map = example.features.to_numeric_dict()
            rows.append([feature_map.get(name, 0.0) for name in feature_names])

        x_matrix = np.asarray(rows, dtype=float)
        feature_means = x_matrix.mean(axis=0)
        feature_scales = x_matrix.std(axis=0)
        feature_scales[feature_scales == 0] = 1.0
        x_normalized = (x_matrix - feature_means) / feature_scales
        x_design = np.concatenate(
            [np.ones((x_normalized.shape[0], 1), dtype=float), x_normalized],
            axis=1,
        )
        regularizer = ridge_alpha * np.eye(x_design.shape[1], dtype=float)
        regularizer[0, 0] = 0.0

        weights_by_budget: dict[BudgetLevel, list[float]] = {}
        bias_by_budget: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            y_vector = np.asarray(
                [float(example.utility_by_budget.get(budget, 0.0)) for example in examples],
                dtype=float,
            )
            coefficients = np.linalg.solve(
                x_design.T @ x_design + regularizer,
                x_design.T @ y_vector,
            )
            bias_by_budget[budget] = float(coefficients[0])
            weights_by_budget[budget] = coefficients[1:].tolist()

        return cls(
            feature_names=feature_names,
            feature_means=feature_means.tolist(),
            feature_scales=feature_scales.tolist(),
            weights_by_budget=weights_by_budget,
            bias_by_budget=bias_by_budget,
        )

    def predict_utilities(self, *, features: PromptFeatures) -> dict[BudgetLevel, float]:
        feature_map = features.to_numeric_dict()
        predictions: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            score = self.bias_by_budget.get(budget, 0.0)
            weights = self.weights_by_budget.get(budget, ())
            for name, mean_value, scale_value, weight in zip(
                self.feature_names,
                self.feature_means,
                self.feature_scales,
                weights,
            ):
                normalized = (feature_map.get(name, 0.0) - mean_value) / scale_value
                score += weight * normalized
            predictions[budget] = float(score)
        return predictions

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(budget=BudgetLevel.B0, fallback=True, note="value_ridge:invalid_features")

        predicted_utility = self.predict_utilities(features=features)
        budget = _select_best_budget(predicted_utility)
        note = ",".join(
            f"{candidate.value}={predicted_utility[candidate]:.3f}"
            for candidate in DEFAULT_BUDGET_ORDER
        )
        return PolicyDecision(
            budget=budget,
            fallback=False,
            note=f"value_ridge:{budget.value}:{note}",
        )


class BestRouteBO1BudgetRouter:
    """
    Budget-only BEST-Route adaptation for existing aggregate labels.

    Official BEST-Route routes over (model, best-of-n) candidates by predicting
    which cheap candidates match a reference model, then choosing the cheapest
    accepted candidate. Our artifacts do not contain per-sample best-of-n
    response/reward data, so this BO1 adaptation fixes the model axis and treats
    b0/b1/b2 as the candidate arms with b2 as the reference arm.
    """

    def __init__(
        self,
        *,
        feature_names: Sequence[str],
        feature_means: Sequence[float],
        feature_scales: Sequence[float],
        weights_by_budget: Mapping[BudgetLevel, Sequence[float]],
        bias_by_budget: Mapping[BudgetLevel, float],
        mean_cost_by_budget: Mapping[BudgetLevel, float],
        threshold: float,
        reference_budget: BudgetLevel,
        match_tolerance: float,
    ) -> None:
        self.feature_names = tuple(feature_names)
        self.feature_means = tuple(float(value) for value in feature_means)
        self.feature_scales = tuple(float(value) for value in feature_scales)
        self.weights_by_budget = {
            budget: tuple(float(value) for value in weights)
            for budget, weights in weights_by_budget.items()
        }
        self.bias_by_budget = {budget: float(value) for budget, value in bias_by_budget.items()}
        self.mean_cost_by_budget = {
            budget: float(value) for budget, value in mean_cost_by_budget.items()
        }
        self.threshold = float(threshold)
        self.reference_budget = reference_budget
        self.match_tolerance = float(match_tolerance)
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_VALUE_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
        reference_budget: BudgetLevel = BudgetLevel.B2,
        match_tolerance: float = 0.0,
    ) -> "BestRouteBO1BudgetRouter":
        if not examples:
            zeros = [0.0] * len(feature_names)
            return cls(
                feature_names=feature_names,
                feature_means=zeros,
                feature_scales=[1.0] * len(feature_names),
                weights_by_budget={budget: zeros for budget in DEFAULT_BUDGET_ORDER},
                bias_by_budget={budget: 0.0 for budget in DEFAULT_BUDGET_ORDER},
                mean_cost_by_budget={budget: float(index) for index, budget in enumerate(DEFAULT_BUDGET_ORDER)},
                threshold=float("inf"),
                reference_budget=reference_budget,
                match_tolerance=match_tolerance,
            )

        mean_cost_by_budget: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            costs = [float(example.cost_by_budget.get(budget, 0.0)) for example in examples]
            mean_cost_by_budget[budget] = safe_mean(costs)

        weights_by_budget: dict[BudgetLevel, Sequence[float]] = {}
        bias_by_budget: dict[BudgetLevel, float] = {}
        feature_means: list[float] | None = None
        feature_scales: list[float] | None = None
        for budget in DEFAULT_BUDGET_ORDER:
            targets = []
            for example in examples:
                reference_quality = float(example.accuracy_by_budget.get(reference_budget, 0.0))
                candidate_quality = float(example.accuracy_by_budget.get(budget, 0.0))
                targets.append(float(candidate_quality >= reference_quality - match_tolerance))
            means, scales, weights, bias = _fit_linear_ridge(
                examples=examples,
                feature_names=feature_names,
                targets=targets,
                ridge_alpha=ridge_alpha,
            )
            feature_means = means
            feature_scales = scales
            weights_by_budget[budget] = weights
            bias_by_budget[budget] = bias

        assert feature_means is not None
        assert feature_scales is not None
        base_router = cls(
            feature_names=feature_names,
            feature_means=feature_means,
            feature_scales=feature_scales,
            weights_by_budget=weights_by_budget,
            bias_by_budget=bias_by_budget,
            mean_cost_by_budget=mean_cost_by_budget,
            threshold=0.0,
            reference_budget=reference_budget,
            match_tolerance=match_tolerance,
        )

        candidate_thresholds = set()
        scored_examples: list[tuple[RouterExample, dict[BudgetLevel, float]]] = []
        for example in examples:
            scores = base_router.match_scores(features=example.features)
            scored_examples.append((example, scores))
            for score in scores.values():
                candidate_thresholds.add(round(float(score), 6))
        if candidate_thresholds:
            candidate_thresholds.add(min(candidate_thresholds) - 1e-6)
            candidate_thresholds.add(max(candidate_thresholds) + 1e-6)
        else:
            candidate_thresholds.add(float("inf"))

        best_threshold = float("inf")
        best_score = (float("-inf"), float("-inf"), float("-inf"))
        for threshold in sorted(candidate_thresholds):
            utilities: list[float] = []
            regrets: list[float] = []
            costs: list[float] = []
            for example, scores in scored_examples:
                selected_budget, _fallback = base_router._select_budget_from_scores(
                    scores=scores,
                    threshold=threshold,
                )
                utilities.append(float(example.utility_by_budget.get(selected_budget, 0.0)))
                regrets.append(
                    max(
                        0.0,
                        float(example.utility_by_budget.get(example.oracle_budget, 0.0))
                        - float(example.utility_by_budget.get(selected_budget, 0.0)),
                    )
                )
                costs.append(float(example.cost_by_budget.get(selected_budget, 0.0)))
            score = (safe_mean(utilities), -safe_mean(regrets), -safe_mean(costs))
            if score > best_score:
                best_score = score
                best_threshold = float(threshold)

        return cls(
            feature_names=feature_names,
            feature_means=feature_means,
            feature_scales=feature_scales,
            weights_by_budget=weights_by_budget,
            bias_by_budget=bias_by_budget,
            mean_cost_by_budget=mean_cost_by_budget,
            threshold=best_threshold,
            reference_budget=reference_budget,
            match_tolerance=match_tolerance,
        )

    def match_scores(self, *, features: PromptFeatures) -> dict[BudgetLevel, float]:
        scores: dict[BudgetLevel, float] = {}
        for budget in DEFAULT_BUDGET_ORDER:
            scores[budget] = _linear_score(
                features=features,
                feature_names=self.feature_names,
                feature_means=self.feature_means,
                feature_scales=self.feature_scales,
                weights=self.weights_by_budget.get(budget, ()),
                bias=self.bias_by_budget.get(budget, 0.0),
            )
        return scores

    def _select_budget_from_scores(
        self,
        *,
        scores: Mapping[BudgetLevel, float],
        threshold: float,
    ) -> tuple[BudgetLevel, bool]:
        accepted = [
            budget for budget in DEFAULT_BUDGET_ORDER if float(scores.get(budget, float("-inf"))) >= threshold
        ]
        if not accepted:
            return self.reference_budget, True
        selected = min(
            accepted,
            key=lambda budget: (self.mean_cost_by_budget.get(budget, float("inf")), _ORDER_INDEX[budget]),
        )
        return selected, False

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=self.reference_budget,
                fallback=True,
                note="best_route_bo1:invalid_features",
            )
        scores = self.match_scores(features=features)
        selected_budget, fallback = self._select_budget_from_scores(
            scores=scores,
            threshold=self.threshold,
        )
        score_note = ",".join(f"{budget.value}={scores[budget]:.3f}" for budget in DEFAULT_BUDGET_ORDER)
        return PolicyDecision(
            budget=selected_budget,
            fallback=fallback,
            note=(
                f"best_route_bo1:{selected_budget.value}:"
                f"ref={self.reference_budget.value}:"
                f"tau={self.threshold:.3f}:"
                f"match_t={self.match_tolerance:.3f}:"
                f"{score_note}"
            ),
        )


class ValueRiskFallbackRouter:
    """
    Value-only router with a learned conservative fallback-to-b0 rule.

    The risk signal is the predicted margin between the best and second-best
    budget. When the margin is small, the router distrusts its own decision and
    falls back to B0.
    """

    def __init__(
        self,
        *,
        value_router: PerBudgetValueRidgeRouter,
        margin_threshold: float,
    ) -> None:
        self._value_router = value_router
        self._margin_threshold = float(margin_threshold)
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_VALUE_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "ValueRiskFallbackRouter":
        value_router = PerBudgetValueRidgeRouter.fit(
            examples,
            feature_names=feature_names,
            ridge_alpha=ridge_alpha,
        )

        candidate_thresholds = {0.0}
        scored_examples: list[tuple[RouterExample, BudgetLevel, float]] = []
        for example in examples:
            predicted = value_router.predict_utilities(features=example.features)
            ordered = sorted(
                predicted.items(),
                key=lambda item: (-item[1], _ORDER_INDEX[item[0]]),
            )
            best_budget = ordered[0][0]
            second_score = ordered[1][1] if len(ordered) > 1 else ordered[0][1]
            margin = float(ordered[0][1] - second_score)
            candidate_thresholds.add(round(margin, 6))
            scored_examples.append((example, best_budget, margin))

        best_threshold = 0.0
        best_utility = float("-inf")
        for threshold in sorted(candidate_thresholds):
            total_utility = 0.0
            for example, best_budget, margin in scored_examples:
                selected_budget = BudgetLevel.B0 if margin <= threshold else best_budget
                total_utility += float(example.utility_by_budget.get(selected_budget, 0.0))
            mean_utility = total_utility / len(scored_examples) if scored_examples else float("-inf")
            if mean_utility > best_utility:
                best_utility = mean_utility
                best_threshold = threshold

        return cls(
            value_router=value_router,
            margin_threshold=best_threshold,
        )

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(budget=BudgetLevel.B0, fallback=True, note="value_risk:invalid_features")

        predicted = self._value_router.predict_utilities(features=features)
        ordered = sorted(
            predicted.items(),
            key=lambda item: (-item[1], _ORDER_INDEX[item[0]]),
        )
        best_budget = ordered[0][0]
        second_score = ordered[1][1] if len(ordered) > 1 else ordered[0][1]
        margin = float(ordered[0][1] - second_score)
        fallback = margin <= self._margin_threshold and best_budget != BudgetLevel.B0
        selected_budget = BudgetLevel.B0 if fallback else best_budget
        note = (
            f"value_risk:{selected_budget.value}:margin={margin:.3f}:"
            f"threshold={self._margin_threshold:.3f}:fallback={int(fallback)}"
        )
        return PolicyDecision(
            budget=selected_budget,
            fallback=fallback,
            note=note,
        )


class GroupRobustValueRiskFallbackRouter:
    """
    Value-only router with fallback threshold tuned for worst-group source utility.

    This is a cheap proxy for group-robust risk control: choose the fallback
    threshold that maximizes the minimum mean utility across source
    environments, then break ties by overall mean utility.
    """

    def __init__(
        self,
        *,
        value_router: PerBudgetValueRidgeRouter,
        margin_threshold: float,
    ) -> None:
        self._value_router = value_router
        self._margin_threshold = float(margin_threshold)
        self.enabled_budgets = tuple(DEFAULT_BUDGET_ORDER)

    @classmethod
    def fit(
        cls,
        examples: Sequence[RouterExample],
        *,
        feature_names: Sequence[str] = DEFAULT_VALUE_FEATURE_NAMES,
        ridge_alpha: float = 1.0,
    ) -> "GroupRobustValueRiskFallbackRouter":
        value_router = PerBudgetValueRidgeRouter.fit(
            examples,
            feature_names=feature_names,
            ridge_alpha=ridge_alpha,
        )

        candidate_thresholds = {0.0}
        scored_examples: list[tuple[RouterExample, BudgetLevel, float]] = []
        for example in examples:
            predicted = value_router.predict_utilities(features=example.features)
            ordered = sorted(
                predicted.items(),
                key=lambda item: (-item[1], _ORDER_INDEX[item[0]]),
            )
            best_budget = ordered[0][0]
            second_score = ordered[1][1] if len(ordered) > 1 else ordered[0][1]
            margin = float(ordered[0][1] - second_score)
            candidate_thresholds.add(round(margin, 6))
            scored_examples.append((example, best_budget, margin))

        best_threshold = 0.0
        best_score = (float("-inf"), float("-inf"), 0.0)
        for threshold in sorted(candidate_thresholds):
            utility_by_environment: dict[str, list[float]] = defaultdict(list)
            all_utilities: list[float] = []
            for example, best_budget, margin in scored_examples:
                selected_budget = BudgetLevel.B0 if margin <= threshold else best_budget
                utility = float(example.utility_by_budget.get(selected_budget, 0.0))
                utility_by_environment[example.environment].append(utility)
                all_utilities.append(utility)
            worst_group_utility = min(
                (safe_mean(values) for values in utility_by_environment.values()),
                default=float("-inf"),
            )
            mean_utility = safe_mean(all_utilities)
            score = (worst_group_utility, mean_utility, -threshold)
            if score > best_score:
                best_score = score
                best_threshold = threshold

        return cls(
            value_router=value_router,
            margin_threshold=best_threshold,
        )

    def route(self, *, features: object) -> PolicyDecision:
        if not isinstance(features, PromptFeatures):
            return PolicyDecision(
                budget=BudgetLevel.B0,
                fallback=True,
                note="group_risk:invalid_features",
            )

        predicted = self._value_router.predict_utilities(features=features)
        ordered = sorted(
            predicted.items(),
            key=lambda item: (-item[1], _ORDER_INDEX[item[0]]),
        )
        best_budget = ordered[0][0]
        second_score = ordered[1][1] if len(ordered) > 1 else ordered[0][1]
        margin = float(ordered[0][1] - second_score)
        fallback = margin <= self._margin_threshold and best_budget != BudgetLevel.B0
        selected_budget = BudgetLevel.B0 if fallback else best_budget
        note = (
            f"group_risk:{selected_budget.value}:margin={margin:.3f}:"
            f"threshold={self._margin_threshold:.3f}:fallback={int(fallback)}"
        )
        return PolicyDecision(
            budget=selected_budget,
            fallback=fallback,
            note=note,
        )
