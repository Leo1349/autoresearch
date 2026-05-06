from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from eco_thinker.budgets.base import BudgetLevel


@dataclass(frozen=True)
class PolicyDecision:
    """Final policy output for a single example."""

    budget: BudgetLevel
    fallback: bool = False
    note: str = ""


class RoutingPolicy(Protocol):
    """Chooses a compute budget using features, labels, or auxiliary scores."""

    def route(self, *, features: object) -> PolicyDecision:  # pragma: no cover - interface only
        raise NotImplementedError
