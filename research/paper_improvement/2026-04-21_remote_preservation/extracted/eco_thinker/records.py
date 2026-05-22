from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Mapping

from eco_thinker.budgets.base import BudgetLevel


@dataclass(frozen=True)
class EnvironmentSpec:
    """One evaluation environment from the source/target matrix."""

    name: str
    model: str
    task_name: str
    prompt_template: str
    domain: str
    answer_format: str
    split: str = "test"
    metadata: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class BudgetRunRecord:
    """Per-sample record saved after executing one budget in one environment."""

    example_id: str
    environment: str
    budget: BudgetLevel
    prompt: str
    target: str
    prediction: str
    parsed_prediction: str
    correct: bool
    cost: float
    prompt_tokens: int = 0
    completion_tokens: int = 0
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def to_json_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class UtilityRecord:
    """Aggregated multi-budget supervision target for one example."""

    example_id: str
    environment: str
    utility_by_budget: Mapping[str, float]
    oracle_budget: str
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def to_json_dict(self) -> dict[str, Any]:
        return asdict(self)
