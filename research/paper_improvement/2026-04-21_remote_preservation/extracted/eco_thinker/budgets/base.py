from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping, Protocol


class BudgetLevel(str, Enum):
    """Discrete compute budgets used by the first prototype."""

    B0 = "b0"
    B1 = "b1"
    B2 = "b2"


@dataclass(frozen=True)
class BudgetSpec:
    """Concrete decode settings for one budget level."""

    level: BudgetLevel
    prompt_style: str
    max_new_tokens: int
    do_sample: bool
    temperature: float = 0.0
    num_samples: int = 1
    stop_strings: tuple[str, ...] = ()
    metadata: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class BudgetPlan:
    """A single budget decision for one input example."""

    level: BudgetLevel
    spec: BudgetSpec | None = None
    rationale: str = ""


class BudgetSelector(Protocol):
    """Maps an example and its features to a budget plan."""

    def select(self, *, features: object) -> BudgetPlan:  # pragma: no cover - interface only
        raise NotImplementedError
