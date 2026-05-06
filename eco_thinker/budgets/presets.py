from __future__ import annotations

from eco_thinker.budgets.base import BudgetLevel, BudgetSpec


DEFAULT_STOP_STRINGS = ("Question:", "</s>", "<|im_end|>")

DEFAULT_BUDGET_SPECS: dict[BudgetLevel, BudgetSpec] = {
    BudgetLevel.B0: BudgetSpec(
        level=BudgetLevel.B0,
        prompt_style="direct",
        max_new_tokens=32,
        do_sample=False,
        temperature=0.0,
        num_samples=1,
        stop_strings=DEFAULT_STOP_STRINGS,
    ),
    BudgetLevel.B1: BudgetSpec(
        level=BudgetLevel.B1,
        prompt_style="short_cot",
        max_new_tokens=128,
        do_sample=False,
        temperature=0.0,
        num_samples=1,
        stop_strings=DEFAULT_STOP_STRINGS,
    ),
    BudgetLevel.B2: BudgetSpec(
        level=BudgetLevel.B2,
        prompt_style="short_cot",
        max_new_tokens=128,
        do_sample=True,
        temperature=0.7,
        num_samples=4,
        stop_strings=DEFAULT_STOP_STRINGS,
    ),
}

DEFAULT_BUDGET_ORDER = tuple(DEFAULT_BUDGET_SPECS.keys())


def get_budget_spec(level: BudgetLevel) -> BudgetSpec:
    """Return the canonical settings for one budget tier."""

    return DEFAULT_BUDGET_SPECS[level]
