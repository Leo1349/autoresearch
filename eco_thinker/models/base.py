from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping, Protocol, Sequence

from eco_thinker.budgets.base import BudgetSpec


@dataclass(frozen=True)
class PrefillResult:
    """Output from the prefill-only model pass used for cheap routing features."""

    hidden_size: int
    vectors: Sequence[Sequence[float]] = field(default_factory=tuple)
    metadata: Mapping[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class GenerationResult:
    """Minimal output record from a model run."""

    text: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    scores: Sequence[float] = field(default_factory=tuple)
    log_prob: float = 0.0
    metadata: Mapping[str, object] = field(default_factory=dict)

    @property
    def tokens_used(self) -> int:
        return self.prompt_tokens + self.completion_tokens


class ModelAdapter(Protocol):
    """Thin adapter around a text-generation model."""

    def prefill(self, *, prompts: Sequence[str]) -> PrefillResult:  # pragma: no cover - interface only
        raise NotImplementedError

    def generate(self, *, prompt: str, budget: BudgetSpec) -> GenerationResult:  # pragma: no cover - interface only
        raise NotImplementedError
