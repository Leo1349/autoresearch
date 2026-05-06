from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class LabelExample:
    """A single supervision record for value-of-compute learning."""

    target: float
    cost: float
    correct: bool
    metadata: dict[str, float] = field(default_factory=dict)


class LabelBuilder(Protocol):
    """Builds training labels from decoded outputs and evaluation metadata."""

    def build(self, *, example: object) -> LabelExample:  # pragma: no cover - interface only
        raise NotImplementedError
