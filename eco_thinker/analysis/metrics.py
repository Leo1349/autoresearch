from __future__ import annotations

from dataclasses import dataclass, field
from statistics import fmean
from typing import Iterable, Mapping, Sequence


def safe_mean(values: Iterable[float]) -> float:
    """Return 0.0 for empty inputs instead of raising."""

    items = list(values)
    return fmean(items) if items else 0.0


def safe_rate(values: Iterable[bool]) -> float:
    """Return the mean of boolean flags, defaulting to 0.0."""

    return safe_mean(float(value) for value in values)


@dataclass(frozen=True)
class ResultSummary:
    """Compact summary for one experiment run."""

    metrics: Mapping[str, float] = field(default_factory=dict)


def summarize_regret_run(
    *,
    regrets: Sequence[float],
    catastrophic_flags: Sequence[bool] = (),
    extra_metrics: Mapping[str, float] | None = None,
) -> ResultSummary:
    """Produce the core summary block used in the pilot tables."""

    metrics = {
        "avg_regret": safe_mean(regrets),
        "catastrophic_underthinking_rate": safe_rate(catastrophic_flags),
    }
    if extra_metrics:
        metrics.update(extra_metrics)
    return ResultSummary(metrics=metrics)
