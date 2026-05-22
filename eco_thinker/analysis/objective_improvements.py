from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from statistics import fmean
from typing import Iterable, Sequence


@dataclass(frozen=True)
class EnvironmentPolicyMean:
    environment: str
    policy: str
    count: int
    mean_utility: float
    mean_regret: float
    mean_accuracy: float
    mean_cost: float


@dataclass(frozen=True)
class MixtureSummary:
    best_unified_policy: str
    best_unified_utility: float
    best_unified_regret: float
    oracle_split_utility: float
    oracle_split_regret: float
    utility_mixture_penalty: float
    regret_mixture_penalty: float
    environment_best_policy: dict[str, str]


def load_jsonl(path: str | Path) -> list[dict]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def policy_environment_means(rows: Iterable[dict]) -> dict[tuple[str, str], EnvironmentPolicyMean]:
    grouped: dict[tuple[str, str], list[dict]] = {}
    for row in rows:
        key = (str(row["environment"]), str(row["policy"]))
        grouped.setdefault(key, []).append(row)

    means: dict[tuple[str, str], EnvironmentPolicyMean] = {}
    for (environment, policy), items in grouped.items():
        means[(environment, policy)] = EnvironmentPolicyMean(
            environment=environment,
            policy=policy,
            count=len(items),
            mean_utility=fmean(float(item["utility"]) for item in items),
            mean_regret=fmean(float(item["regret"]) for item in items),
            mean_accuracy=fmean(float(item["accuracy"]) for item in items),
            mean_cost=fmean(float(item["cost"]) for item in items),
        )
    return means


def summarize_lambda_sensitivity(
    rows: Iterable[dict],
    *,
    lambdas: Sequence[float],
    b0_policy: str = "always_b0",
    b1_policy: str = "always_b1",
) -> list[dict]:
    means = policy_environment_means(rows)
    environments = sorted(
        {
            env
            for env, policy in means
            if policy == b0_policy and (env, b1_policy) in means
        }
    )

    summaries: list[dict] = []
    for environment in environments:
        b0 = means[(environment, b0_policy)]
        b1 = means[(environment, b1_policy)]
        delta_accuracy = b1.mean_accuracy - b0.mean_accuracy
        delta_cost = b1.mean_cost - b0.mean_cost
        lambda_flip = delta_accuracy / delta_cost if delta_cost != 0 else None
        delta_utility_at_artifact_lambda = b1.mean_utility - b0.mean_utility

        record = {
            "environment": environment,
            "accuracy_b0": _round(b0.mean_accuracy),
            "accuracy_b1": _round(b1.mean_accuracy),
            "cost_b0": _round(b0.mean_cost),
            "cost_b1": _round(b1.mean_cost),
            "delta_accuracy": _round(delta_accuracy),
            "delta_cost": _round(delta_cost),
            "lambda_flip": None if lambda_flip is None else _round(lambda_flip),
            "delta_utility_at_artifact_lambda": _round(delta_utility_at_artifact_lambda),
        }
        for lambda_value in lambdas:
            delta_utility = delta_accuracy - (float(lambda_value) * delta_cost)
            record[f"type_at_lambda_{_lambda_label(lambda_value)}"] = (
                "b1_capture" if delta_utility > 1e-12 else "b0_fallback"
            )
        summaries.append(record)

    return summaries


def mixture_summary(
    rows: Iterable[dict],
    *,
    policies: Sequence[str] | None = None,
) -> MixtureSummary:
    materialized = list(rows)
    means = policy_environment_means(materialized)
    environments = sorted({env for env, _policy in means})
    if not environments:
        raise ValueError("No environments found")

    if policies is None:
        candidate_policies = sorted({policy for _env, policy in means})
    else:
        candidate_policies = list(policies)

    complete_policies = [
        policy
        for policy in candidate_policies
        if all((environment, policy) in means for environment in environments)
    ]
    if not complete_policies:
        raise ValueError("No candidate policy is present in every environment")

    unified_scores = {
        policy: _macro_score(means[(environment, policy)] for environment in environments)
        for policy in complete_policies
    }
    best_unified_policy = min(
        complete_policies,
        key=lambda policy: (
            -unified_scores[policy][0],
            unified_scores[policy][1],
            policy,
        ),
    )
    best_unified_utility, best_unified_regret = unified_scores[best_unified_policy]

    environment_best_policy: dict[str, str] = {}
    oracle_utilities: list[float] = []
    oracle_regrets: list[float] = []
    for environment in environments:
        best_policy = min(
            complete_policies,
            key=lambda policy: (
                -means[(environment, policy)].mean_utility,
                means[(environment, policy)].mean_regret,
                policy,
            ),
        )
        environment_best_policy[environment] = best_policy
        oracle_utilities.append(means[(environment, best_policy)].mean_utility)
        oracle_regrets.append(means[(environment, best_policy)].mean_regret)

    oracle_split_utility = fmean(oracle_utilities)
    oracle_split_regret = fmean(oracle_regrets)
    return MixtureSummary(
        best_unified_policy=best_unified_policy,
        best_unified_utility=_round(best_unified_utility),
        best_unified_regret=_round(best_unified_regret),
        oracle_split_utility=_round(oracle_split_utility),
        oracle_split_regret=_round(oracle_split_regret),
        utility_mixture_penalty=_round(oracle_split_utility - best_unified_utility),
        regret_mixture_penalty=_round(best_unified_regret - oracle_split_regret),
        environment_best_policy=environment_best_policy,
    )


def leave_one_environment_mixture(
    rows: Iterable[dict],
    *,
    policies: Sequence[str] | None = None,
) -> list[dict]:
    materialized = list(rows)
    environments = sorted({str(row["environment"]) for row in materialized})
    records: list[dict] = []
    for removed_environment in environments:
        subset = [
            row
            for row in materialized
            if str(row["environment"]) != removed_environment
        ]
        summary = mixture_summary(subset, policies=policies)
        records.append(
            {
                "removed_environment": removed_environment,
                "remaining_environments": ",".join(
                    env for env in environments if env != removed_environment
                ),
                "best_unified_policy": summary.best_unified_policy,
                "best_unified_utility": summary.best_unified_utility,
                "oracle_split_utility": summary.oracle_split_utility,
                "utility_mixture_penalty": summary.utility_mixture_penalty,
                "best_unified_regret": summary.best_unified_regret,
                "oracle_split_regret": summary.oracle_split_regret,
                "regret_mixture_penalty": summary.regret_mixture_penalty,
                "environment_best_policy": ";".join(
                    f"{env}:{policy}"
                    for env, policy in sorted(summary.environment_best_policy.items())
                ),
            }
        )
    return records


def _macro_score(items: Iterable[EnvironmentPolicyMean]) -> tuple[float, float]:
    materialized = list(items)
    return (
        fmean(item.mean_utility for item in materialized),
        fmean(item.mean_regret for item in materialized),
    )


def _round(value: float) -> float:
    rounded = round(float(value), 6)
    if rounded == -0.0:
        return 0.0
    return rounded


def _lambda_label(value: float) -> str:
    return f"{float(value):g}"
