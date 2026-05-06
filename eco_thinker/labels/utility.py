from __future__ import annotations

from typing import Mapping

from eco_thinker.budgets.base import BudgetLevel


_BUDGET_RANK = {
    BudgetLevel.B0: 0,
    BudgetLevel.B1: 1,
    BudgetLevel.B2: 2,
}


def compute_utility(*, correct: bool, cost: float, cost_weight: float) -> float:
    """Utility used by the first paper draft: accuracy minus weighted cost."""

    return float(correct) - (cost_weight * cost)


def select_oracle_budget(utilities: Mapping[BudgetLevel, float]) -> BudgetLevel:
    """Return the budget with the highest utility."""

    return max(utilities.items(), key=lambda item: item[1])[0]


def compute_regret(
    *,
    selected_budget: BudgetLevel,
    utilities: Mapping[BudgetLevel, float],
) -> float:
    """Oracle utility minus selected-budget utility."""

    oracle_budget = select_oracle_budget(utilities)
    return max(0.0, utilities[oracle_budget] - utilities[selected_budget])


def is_catastrophic_underthinking(
    *,
    selected_budget: BudgetLevel,
    utilities: Mapping[BudgetLevel, float],
    min_regret: float = 0.25,
) -> bool:
    """
    Flag low-budget decisions that miss a meaningfully better higher-budget choice.
    """

    oracle_budget = select_oracle_budget(utilities)
    if _BUDGET_RANK[selected_budget] >= _BUDGET_RANK[oracle_budget]:
        return False
    return compute_regret(
        selected_budget=selected_budget,
        utilities=utilities,
    ) >= min_regret
