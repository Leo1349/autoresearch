from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping, Protocol


@dataclass(frozen=True)
class FeatureBatch:
    """Prefill-time features for one example or a mini-batch."""

    values: Mapping[str, float] = field(default_factory=dict)


class FeatureExtractor(Protocol):
    """Extracts prefill-time features from a prompt and optional model state."""

    def extract(self, *, prompt: str, state: object | None = None) -> FeatureBatch:  # pragma: no cover - interface only
        raise NotImplementedError
