"""Label building for utility, regret, and reliability supervision."""

from .base import LabelExample, LabelBuilder
from .utility import (
    compute_regret,
    compute_utility,
    is_catastrophic_underthinking,
    select_oracle_budget,
)

__all__ = [
    "LabelExample",
    "LabelBuilder",
    "compute_regret",
    "compute_utility",
    "is_catastrophic_underthinking",
    "select_oracle_budget",
]
