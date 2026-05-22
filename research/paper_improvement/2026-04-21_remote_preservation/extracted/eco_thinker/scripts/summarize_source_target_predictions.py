from __future__ import annotations

import argparse
import glob
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from eco_thinker.analysis.metrics import safe_mean


@dataclass(frozen=True)
class PolicyStats:
    policy: str
    environment: str
    count: int
    mean_utility: float
    mean_regret: float
    mean_accuracy: float
    mean_cost: float
    oracle_match_rate: float
    fallback_rate: float


@dataclass(frozen=True)
class EnvironmentSummary:
    environment: str
    best_policy: str
    best_utility: float
    unified_policy: str
    unified_utility: float
    mixture_penalty: float
    example_count: int


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Summarize source_target_predictions.jsonl files by environment, "
            "best unified policy, and mixture penalty."
        )
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="One or more JSONL files, directories, or glob patterns.",
    )
    parser.add_argument(
        "--output-json",
        type=Path,
        default=None,
        help="Optional path to write the structured summary as JSON.",
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=None,
        help="Optional path to write the markdown summary.",
    )
    return parser.parse_args()


def _expand_inputs(raw_inputs: Sequence[str]) -> list[Path]:
    seen: set[Path] = set()
    results: list[Path] = []
    for raw in raw_inputs:
        matches = glob.glob(raw, recursive=True) if any(ch in raw for ch in "*?[]") else [raw]
        for match in matches:
            path = Path(match)
            if path.is_dir():
                for nested in sorted(path.rglob("source_target_predictions.jsonl")):
                    resolved = nested.resolve()
                    if resolved not in seen:
                        seen.add(resolved)
                        results.append(resolved)
                for nested in sorted(path.rglob("*.jsonl")):
                    if nested.name != "source_target_predictions.jsonl":
                        continue
                    resolved = nested.resolve()
                    if resolved not in seen:
                        seen.add(resolved)
                        results.append(resolved)
                continue
            if path.exists():
                resolved = path.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    results.append(resolved)
    return results


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def _mean_from_rows(rows: Sequence[Mapping[str, Any]], key: str) -> float:
    return safe_mean(float(row.get(key, 0.0)) for row in rows)


def _policy_sort_key(item: tuple[str, Mapping[str, float]]) -> tuple[float, float, float, str]:
    policy, metrics = item
    return (
        -float(metrics.get("mean_utility", 0.0)),
        float(metrics.get("mean_regret", 0.0)),
        float(metrics.get("mean_cost", 0.0)),
        policy,
    )


def _build_policy_stats(rows: Sequence[Mapping[str, Any]]) -> dict[tuple[str, str], PolicyStats]:
    grouped: dict[tuple[str, str], list[Mapping[str, Any]]] = defaultdict(list)
    for row in rows:
        policy = str(row.get("policy", "")).strip()
        environment = str(row.get("environment", "")).strip()
        if not policy or not environment:
            continue
        grouped[(policy, environment)].append(row)

    stats: dict[tuple[str, str], PolicyStats] = {}
    for (policy, environment), group_rows in grouped.items():
        stats[(policy, environment)] = PolicyStats(
            policy=policy,
            environment=environment,
            count=len(group_rows),
            mean_utility=_mean_from_rows(group_rows, "utility"),
            mean_regret=_mean_from_rows(group_rows, "regret"),
            mean_accuracy=_mean_from_rows(group_rows, "accuracy"),
            mean_cost=_mean_from_rows(group_rows, "cost"),
            oracle_match_rate=_mean_from_rows(group_rows, "oracle_match"),
            fallback_rate=_mean_from_rows(group_rows, "fallback"),
        )
    return stats


def _best_policy_for_environment(
    policy_stats: Mapping[tuple[str, str], PolicyStats],
    environment: str,
) -> PolicyStats:
    candidates = [stats for (policy, env), stats in policy_stats.items() if env == environment]
    if not candidates:
        raise ValueError(f"No policy rows found for environment {environment!r}")
    return sorted(
        candidates,
        key=lambda stats: (
            -stats.mean_utility,
            stats.mean_regret,
            stats.mean_cost,
            stats.policy,
        ),
    )[0]


def _collect_environments(policy_stats: Mapping[tuple[str, str], PolicyStats]) -> list[str]:
    return sorted({environment for _policy, environment in policy_stats})


def _collect_policies(policy_stats: Mapping[tuple[str, str], PolicyStats]) -> list[str]:
    return sorted({policy for policy, _environment in policy_stats})


def _weighted_policy_means(rows: Sequence[Mapping[str, Any]]) -> dict[str, dict[str, float]]:
    grouped: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for row in rows:
        policy = str(row.get("policy", "")).strip()
        if not policy:
            continue
        grouped[policy].append(row)

    overall: dict[str, dict[str, float]] = {}
    for policy, group_rows in grouped.items():
        overall[policy] = {
            "count": float(len(group_rows)),
            "mean_utility": _mean_from_rows(group_rows, "utility"),
            "mean_regret": _mean_from_rows(group_rows, "regret"),
            "mean_accuracy": _mean_from_rows(group_rows, "accuracy"),
            "mean_cost": _mean_from_rows(group_rows, "cost"),
            "oracle_match_rate": _mean_from_rows(group_rows, "oracle_match"),
            "fallback_rate": _mean_from_rows(group_rows, "fallback"),
        }
    return overall


def _build_environment_summaries(
    rows: Sequence[Mapping[str, Any]],
    policy_stats: Mapping[tuple[str, str], PolicyStats],
    unified_policy: str,
) -> list[EnvironmentSummary]:
    env_rows: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    env_example_ids: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        environment = str(row.get("environment", "")).strip()
        if environment:
            env_rows[environment].append(row)
            env_example_ids[environment].add(str(row.get("example_id", "")).strip())

    summaries: list[EnvironmentSummary] = []
    for environment in sorted(env_rows):
        best = _best_policy_for_environment(policy_stats, environment)
        unified_rows = [row for row in env_rows[environment] if str(row.get("policy", "")).strip() == unified_policy]
        unified_utility = _mean_from_rows(unified_rows, "utility") if unified_rows else float("nan")
        summaries.append(
            EnvironmentSummary(
                environment=environment,
                best_policy=best.policy,
                best_utility=best.mean_utility,
                unified_policy=unified_policy,
                unified_utility=unified_utility,
                mixture_penalty=best.mean_utility - unified_utility,
                example_count=len(env_example_ids[environment]),
            )
        )
    return summaries


def _render_markdown(
    *,
    input_paths: Sequence[Path],
    overall_policy_means: Mapping[str, Mapping[str, float]],
    env_summaries: Sequence[EnvironmentSummary],
    policy_stats: Mapping[tuple[str, str], PolicyStats],
    unified_policy: str,
    unified_policy_mean_utility: float,
    env_best_weighted_mean_utility: float,
    mixture_penalty_weighted: float,
) -> str:
    lines = [
        "# Source-Target Prediction Summary",
        "",
        f"- Input files: `{len(input_paths)}`",
        f"- Unified best policy: `{unified_policy}`",
        f"- Unified best mean utility: `{unified_policy_mean_utility:.3f}`",
        f"- Weighted best-per-environment mean utility: `{env_best_weighted_mean_utility:.3f}`",
        f"- Weighted mixture penalty: `{mixture_penalty_weighted:.3f}`",
        "",
        "## Per-Environment Summary",
        "",
        "| Environment | Best Policy | Best Utility | Unified Policy | Unified Utility | Mixture Penalty | Examples |",
        "| --- | --- | ---: | --- | ---: | ---: | ---: |",
    ]
    for summary in env_summaries:
        lines.append(
            f"| {summary.environment} | {summary.best_policy} | {summary.best_utility:.3f} | "
            f"{summary.unified_policy} | {summary.unified_utility:.3f} | {summary.mixture_penalty:.3f} | {summary.example_count} |"
        )

    lines.extend(
        [
            "",
            "## Policy Ranking",
            "",
            "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback | Rows |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    policy_order = sorted(overall_policy_means.items(), key=_policy_sort_key)
    for policy, metrics in policy_order:
        lines.append(
            f"| {policy} | {metrics['mean_utility']:.3f} | {metrics['mean_regret']:.3f} | "
            f"{metrics['mean_accuracy']:.3f} | {metrics['mean_cost']:.1f} | {metrics['oracle_match_rate']:.3f} | "
            f"{metrics['fallback_rate']:.3f} | {int(metrics['count'])} |"
        )

    return "\n".join(lines) + "\n"


def main() -> int:
    args = _parse_args()
    input_paths = _expand_inputs(args.inputs)
    if not input_paths:
        raise SystemExit("No source_target_predictions.jsonl files found.")

    rows: list[dict[str, Any]] = []
    for path in input_paths:
        rows.extend(_read_jsonl(path))

    if not rows:
        raise SystemExit("No prediction rows found.")

    policy_stats = _build_policy_stats(rows)
    if not policy_stats:
        raise SystemExit("No valid policy/environment rows found.")

    overall_policy_means = _weighted_policy_means(rows)
    policy_order = sorted(overall_policy_means.items(), key=_policy_sort_key)
    unified_policy = policy_order[0][0]
    unified_policy_mean_utility = float(policy_order[0][1]["mean_utility"])

    env_summaries = _build_environment_summaries(rows, policy_stats, unified_policy)
    env_best_weighted_mean_utility = safe_mean(
        summary.best_utility for summary in env_summaries for _ in range(summary.example_count)
    )
    mixture_penalty_weighted = env_best_weighted_mean_utility - unified_policy_mean_utility

    result = {
        "input_files": [str(path) for path in input_paths],
        "unified_best_policy": unified_policy,
        "unified_best_mean_utility": unified_policy_mean_utility,
        "weighted_best_per_environment_mean_utility": env_best_weighted_mean_utility,
        "weighted_mixture_penalty": mixture_penalty_weighted,
        "environment_summaries": [
            {
                "environment": summary.environment,
                "best_policy": summary.best_policy,
                "best_utility": summary.best_utility,
                "unified_policy": summary.unified_policy,
                "unified_utility": summary.unified_utility,
                "mixture_penalty": summary.mixture_penalty,
                "example_count": summary.example_count,
            }
            for summary in env_summaries
        ],
        "policy_ranking": [
            {
                "policy": policy,
                **metrics,
            }
            for policy, metrics in policy_order
        ],
    }

    md_text = _render_markdown(
        input_paths=input_paths,
        overall_policy_means=overall_policy_means,
        env_summaries=env_summaries,
        policy_stats=policy_stats,
        unified_policy=unified_policy,
        unified_policy_mean_utility=unified_policy_mean_utility,
        env_best_weighted_mean_utility=env_best_weighted_mean_utility,
        mixture_penalty_weighted=mixture_penalty_weighted,
    )

    if args.output_json is not None:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if args.output_md is not None:
        args.output_md.parent.mkdir(parents=True, exist_ok=True)
        args.output_md.write_text(md_text, encoding="utf-8")
    else:
        print(md_text, end="")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
