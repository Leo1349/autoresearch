from __future__ import annotations

import argparse
import glob
import json
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path, PureWindowsPath
from typing import Any, Iterable, Mapping, Sequence

from eco_thinker.analysis.metrics import safe_mean
from eco_thinker.budgets import BudgetLevel
from eco_thinker.features import build_prompt_features
from eco_thinker.labels import is_catastrophic_underthinking
from eco_thinker.policies import (
    ConfidenceEarlyStopRouter,
    DeltaSupportCalibratedRouter,
    DeltaUtilityRidgeRouter,
    EnvironmentMeanUtilityRouter,
    EnvironmentPromptBucketRouter,
    FixedBudgetPolicy,
    GlobalMeanUtilityRouter,
    PerBudgetValueRidgeRouter,
    PromptStyleRuleRouter,
    RouterExample,
    ValueRiskFallbackRouter,
)


DEFAULT_OUTPUT_ROOT = Path("research") / "router_baselines"
DEFAULT_INPUT_GLOB = "research/remote_runs/**/*.labels.jsonl"
DEFAULT_ALLOWED_EXECUTION_MODES = ("pilot",)
REPO_MARKER = "Auto-claude-code-research-in-sleep"


@dataclass(frozen=True)
class EvaluationRow:
    policy: str
    example_id: str
    environment: str
    task: str
    model: str
    target_best_enabled_budget: str
    selected_budget: str
    oracle_budget: str
    utility: float
    regret: float
    accuracy: float
    cost: float
    oracle_match: bool
    fallback: bool
    note: str
    prompt_tokens: int
    prompt_chars: int
    prompt_words: int
    prompt_lines: int
    digit_ratio: float
    catastrophic_underthinking: bool
    best_enabled_budget_correct: bool
    source_label_file: str
    # Parsed answer key for the selected budget; empty string when unavailable.
    answer_key: str = ""
    # Mean per-token log-probability for the selected budget; 0.0 when unavailable.
    log_prob: float = 0.0
    # Option-level answer probability and selected-vs-best-other margin when available.
    answer_probability: float | None = None
    answer_margin: float | None = None

    def to_json_dict(self) -> dict[str, Any]:
        return asdict(self)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run cheap router baselines on existing label files."
    )
    parser.add_argument(
        "inputs",
        nargs="*",
        default=[DEFAULT_INPUT_GLOB],
        help="Label JSONL files or glob patterns.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for predictions, summary, and markdown report.",
    )
    parser.add_argument(
        "--allowed-execution-modes",
        default=",".join(DEFAULT_ALLOWED_EXECUTION_MODES),
        help="Comma-separated execution modes to keep, e.g. pilot,smoke.",
    )
    parser.add_argument(
        "--min-examples-per-environment",
        type=int,
        default=1,
        help="Drop very small environments before evaluation if desired.",
    )
    parser.add_argument(
        "--split-mode",
        choices=("example_loo", "question_group_loo", "environment_loo"),
        default="question_group_loo",
        help="Cross-validation split for router evaluation.",
    )
    return parser.parse_args()


def _timestamp_slug() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H%M%S")


def _expand_inputs(raw_inputs: Sequence[str]) -> list[Path]:
    seen: set[Path] = set()
    results: list[Path] = []
    for raw in raw_inputs:
        localized_raw = str(_localize_path(raw))
        matches = (
            glob.glob(localized_raw, recursive=True)
            if any(ch in localized_raw for ch in "*?[]")
            else [localized_raw]
        )
        for match in matches:
            path = Path(match)
            if path.is_dir():
                for nested in sorted(path.rglob("*.labels.jsonl")):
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


def _localize_path(raw_path: str) -> Path:
    path = Path(raw_path)
    if path.exists():
        return path

    pure = PureWindowsPath(raw_path)
    parts = list(pure.parts)
    if REPO_MARKER in parts:
        index = parts.index(REPO_MARKER)
        candidate = Path.cwd().resolve().joinpath(*parts[index + 1 :])
        if candidate.exists():
            return candidate
    return path


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def _coerce_budget_map(values: Mapping[str, Any]) -> dict[BudgetLevel, float]:
    result: dict[BudgetLevel, float] = {}
    for budget in BudgetLevel:
        if budget.value in values and values[budget.value] is not None:
            result[budget] = float(values[budget.value])
    return result


def _coerce_optional_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _load_raw_index(source_files: Iterable[str]) -> dict[tuple[str, str, str, str], dict[str, Any]]:
    raw_index: dict[tuple[str, str, str, str], dict[str, Any]] = {}
    for source_file in sorted(set(source_files)):
        path = _localize_path(source_file)
        if not path.exists():
            continue
        for row in _read_jsonl(path):
            example_id = str(row.get("example_id", "")).strip()
            environment = str(row.get("environment", "")).strip()
            budget = str(row.get("budget", "")).strip().lower()
            if example_id and environment and budget:
                raw_index[(str(path), example_id, environment, budget)] = row
    return raw_index


def _derive_raw_path_from_label_path(label_path: str) -> str:
    path = Path(label_path)
    name = path.name
    if name.endswith(".labels.jsonl"):
        return str(path.with_name(name.replace(".labels.jsonl", ".jsonl")))
    return ""


def _candidate_source_files_for_row(row: Mapping[str, Any]) -> list[str]:
    metadata = row.get("metadata") or {}
    candidates = [str(item) for item in metadata.get("source_files") or [] if str(item)]
    label_path = str(row.get("_label_path", "")).strip()
    derived = _derive_raw_path_from_label_path(label_path)
    if derived:
        candidates.append(derived)

    ordered: list[str] = []
    seen: set[str] = set()
    for candidate in candidates:
        if candidate and candidate not in seen:
            seen.add(candidate)
            ordered.append(str(_localize_path(candidate)))
    return ordered


def _pick_prompt_row(
    raw_index: Mapping[tuple[str, str, str, str], dict[str, Any]],
    source_file: str,
    example_id: str,
    environment: str,
) -> dict[str, Any] | None:
    preferred = raw_index.get((source_file, example_id, environment, BudgetLevel.B0.value))
    if preferred is not None:
        return preferred
    for budget in BudgetLevel:
        row = raw_index.get((source_file, example_id, environment, budget.value))
        if row is not None:
            return row
    return None


def _build_examples(
    label_rows: Sequence[dict[str, Any]],
    *,
    raw_index: Mapping[tuple[str, str, str, str], dict[str, Any]],
    allowed_execution_modes: set[str],
) -> tuple[list[RouterExample], list[dict[str, Any]], list[str]]:
    examples: list[RouterExample] = []
    example_metadata: list[dict[str, Any]] = []
    warnings: list[str] = []

    for row in label_rows:
        prompt_row = None
        source_file = ""
        for candidate_source_file in _candidate_source_files_for_row(row):
            prompt_row = _pick_prompt_row(
                raw_index,
                candidate_source_file,
                str(row.get("example_id", "")),
                str(row.get("environment", "")),
            )
            if prompt_row is not None:
                source_file = candidate_source_file
                break
        if prompt_row is None:
            warnings.append(f"Missing raw row for {row.get('example_id')} @ {row.get('environment')}")
            continue

        execution_mode = str((prompt_row.get("metadata") or {}).get("execution_mode", "")).strip().lower()
        if allowed_execution_modes and execution_mode not in allowed_execution_modes:
            continue

        features = build_prompt_features(
            example_id=str(row["example_id"]),
            environment=str(row["environment"]),
            task=str(row.get("task", "")),
            model=str(row.get("model", "")),
            prompt=str(prompt_row.get("prompt", "")),
            prompt_tokens=int(prompt_row.get("prompt_tokens", 0) or 0),
        )
        answer_key_by_budget: dict[BudgetLevel, str] = {}
        log_prob_by_budget: dict[BudgetLevel, float] = {}
        answer_confidence_by_budget: dict[BudgetLevel, float] = {}
        answer_margin_by_budget: dict[BudgetLevel, float] = {}
        example_id_str = str(row["example_id"])
        environment_str = str(row["environment"])
        for budget_level in BudgetLevel:
            raw_row = raw_index.get((source_file, example_id_str, environment_str, budget_level.value))
            if raw_row is not None:
                key = str(raw_row.get("selected_answer_key", "") or "").strip()
                if key:
                    answer_key_by_budget[budget_level] = key
                log_prob_by_budget[budget_level] = float(raw_row.get("log_prob", 0.0) or 0.0)
                raw_metadata = raw_row.get("metadata") or {}
                answer_confidence = _coerce_optional_float(raw_row.get("answer_probability"))
                if answer_confidence is None:
                    answer_confidence = _coerce_optional_float(raw_metadata.get("answer_probability"))
                if answer_confidence is not None:
                    answer_confidence_by_budget[budget_level] = answer_confidence
                answer_margin = _coerce_optional_float(raw_row.get("answer_margin"))
                if answer_margin is None:
                    answer_margin = _coerce_optional_float(raw_metadata.get("answer_margin"))
                if answer_margin is not None:
                    answer_margin_by_budget[budget_level] = answer_margin

        examples.append(
            RouterExample(
                example_id=example_id_str,
                environment=environment_str,
                task=str(row.get("task", "")),
                model=str(row.get("model", "")),
                features=features,
                utility_by_budget=_coerce_budget_map(row.get("utility_by_budget", {})),
                accuracy_by_budget=_coerce_budget_map(row.get("accuracy_by_budget", {})),
                cost_by_budget=_coerce_budget_map(row.get("cost_by_budget", {})),
                oracle_budget=BudgetLevel(str(row.get("oracle_budget", "b0")).lower()),
                answer_key_by_budget=answer_key_by_budget,
                log_prob_by_budget=log_prob_by_budget,
                answer_confidence_by_budget=answer_confidence_by_budget,
                answer_margin_by_budget=answer_margin_by_budget,
            )
        )
        example_metadata.append(
            {
                "source_label_file": str(row.get("_label_path", "")),
                "source_raw_file": source_file,
                "execution_mode": execution_mode,
            }
        )

    return examples, example_metadata, warnings


def _select_budget_map(label_map: Mapping[BudgetLevel, float], budget: BudgetLevel) -> float:
    return float(label_map.get(budget, 0.0))


def _best_budget_within_enabled(
    utilities: Mapping[BudgetLevel, float],
    enabled_budgets: Sequence[BudgetLevel],
) -> BudgetLevel:
    ordered = list(enabled_budgets)
    return max(
        ordered,
        key=lambda budget: (
            float(utilities.get(budget, float("-inf"))),
            -ordered.index(budget),
        ),
    )


def _build_folds(
    *,
    examples: Sequence[RouterExample],
    example_metadata: Sequence[dict[str, Any]],
    split_mode: str,
) -> list[tuple[list[RouterExample], list[dict[str, Any]], list[RouterExample], list[dict[str, Any]]]]:
    if split_mode == "example_loo":
        return [
            (
                list(examples[:index]) + list(examples[index + 1 :]),
                list(example_metadata[:index]) + list(example_metadata[index + 1 :]),
                [examples[index]],
                [example_metadata[index]],
            )
            for index in range(len(examples))
        ]

    group_values: list[str] = []
    for example in examples:
        if split_mode == "question_group_loo":
            group_values.append(example.features.question_group_key)
        elif split_mode == "environment_loo":
            group_values.append(example.environment)
        else:
            raise ValueError(f"Unsupported split mode: {split_mode}")

    unique_groups = []
    seen_groups: set[str] = set()
    for value in group_values:
        if value not in seen_groups:
            seen_groups.add(value)
            unique_groups.append(value)

    folds = []
    for group in unique_groups:
        train_examples: list[RouterExample] = []
        train_metadata: list[dict[str, Any]] = []
        test_examples: list[RouterExample] = []
        test_metadata: list[dict[str, Any]] = []
        for example, metadata, value in zip(examples, example_metadata, group_values):
            if value == group:
                test_examples.append(example)
                test_metadata.append(metadata)
            else:
                train_examples.append(example)
                train_metadata.append(metadata)
        folds.append((train_examples, train_metadata, test_examples, test_metadata))
    return folds


def _evaluate_policy(
    *,
    policy_name: str,
    policy_factory,
    examples: Sequence[RouterExample],
    example_metadata: Sequence[dict[str, Any]],
    split_mode: str,
) -> list[EvaluationRow]:
    rows: list[EvaluationRow] = []
    for train_examples, _train_metadata, test_examples, test_metadata in _build_folds(
        examples=examples,
        example_metadata=example_metadata,
        split_mode=split_mode,
    ):
        policy = policy_factory(train_examples)
        enabled_budgets = tuple(getattr(policy, "enabled_budgets", tuple(BudgetLevel)))
        for test_example, metadata in zip(test_examples, test_metadata):
            decision = policy.route(features=test_example.features)
            selected_budget = decision.budget
            target_best_enabled_budget = _best_budget_within_enabled(
                test_example.utility_by_budget,
                enabled_budgets,
            )
            rows.append(
                EvaluationRow(
                    policy=policy_name,
                    example_id=test_example.example_id,
                    environment=test_example.environment,
                    task=test_example.task,
                    model=test_example.model,
                    target_best_enabled_budget=target_best_enabled_budget.value,
                    selected_budget=selected_budget.value,
                    oracle_budget=test_example.oracle_budget.value,
                    utility=_select_budget_map(test_example.utility_by_budget, selected_budget),
                    regret=max(
                        0.0,
                        _select_budget_map(test_example.utility_by_budget, test_example.oracle_budget)
                        - _select_budget_map(test_example.utility_by_budget, selected_budget),
                    ),
                    accuracy=_select_budget_map(test_example.accuracy_by_budget, selected_budget),
                    cost=_select_budget_map(test_example.cost_by_budget, selected_budget),
                    oracle_match=selected_budget == test_example.oracle_budget,
                    fallback=decision.fallback,
                    note=decision.note,
                    prompt_tokens=test_example.features.prompt_tokens,
                    prompt_chars=test_example.features.prompt_chars,
                    prompt_words=test_example.features.prompt_words,
                    prompt_lines=test_example.features.prompt_lines,
                    digit_ratio=test_example.features.digit_ratio,
                    catastrophic_underthinking=is_catastrophic_underthinking(
                        selected_budget=selected_budget,
                        utilities=test_example.utility_by_budget,
                    ),
                    best_enabled_budget_correct=selected_budget == target_best_enabled_budget,
                    source_label_file=str(metadata.get("source_label_file", "")),
                    answer_key=str(
                        (test_example.answer_key_by_budget or {}).get(selected_budget, "") or ""
                    ),
                    log_prob=float(
                        (test_example.log_prob_by_budget or {}).get(selected_budget, 0.0) or 0.0
                    ),
                    answer_probability=(
                        (test_example.answer_confidence_by_budget or {}).get(selected_budget)
                    ),
                    answer_margin=(
                        (test_example.answer_margin_by_budget or {}).get(selected_budget)
                    ),
                )
            )
    return rows


def _summarize_rows(rows: Sequence[EvaluationRow]) -> dict[str, float]:
    label_space = sorted({row.target_best_enabled_budget for row in rows} | {row.selected_budget for row in rows})
    macro_f1 = 0.0
    if label_space:
        f1_scores = []
        for label in label_space:
            true_positive = sum(
                1
                for row in rows
                if row.target_best_enabled_budget == label and row.selected_budget == label
            )
            false_positive = sum(
                1
                for row in rows
                if row.target_best_enabled_budget != label and row.selected_budget == label
            )
            false_negative = sum(
                1
                for row in rows
                if row.target_best_enabled_budget == label and row.selected_budget != label
            )
            precision = (
                true_positive / (true_positive + false_positive)
                if (true_positive + false_positive)
                else 0.0
            )
            recall = (
                true_positive / (true_positive + false_negative)
                if (true_positive + false_negative)
                else 0.0
            )
            f1 = (2.0 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
            f1_scores.append(f1)
        macro_f1 = safe_mean(f1_scores)

    return {
        "count": float(len(rows)),
        "mean_utility": safe_mean(row.utility for row in rows),
        "mean_regret": safe_mean(row.regret for row in rows),
        "mean_accuracy": safe_mean(row.accuracy for row in rows),
        "mean_cost": safe_mean(row.cost for row in rows),
        "oracle_match_rate": safe_mean(float(row.oracle_match) for row in rows),
        "best_enabled_budget_accuracy": safe_mean(float(row.best_enabled_budget_correct) for row in rows),
        "best_enabled_budget_macro_f1": macro_f1,
        "fallback_rate": safe_mean(float(row.fallback) for row in rows),
        "high_regret_rate": safe_mean(float(row.regret > 0.25) for row in rows),
        "catastrophic_underthinking_rate": safe_mean(float(row.catastrophic_underthinking) for row in rows),
    }


def _build_report(
    *,
    notes: Sequence[str],
    overall_summary: Mapping[str, Mapping[str, float]],
    per_environment_summary: Mapping[str, Mapping[str, Mapping[str, float]]],
    output_path: Path,
) -> None:
    policy_order = sorted(
        overall_summary,
        key=lambda name: (
            -overall_summary[name]["mean_utility"],
            overall_summary[name]["mean_regret"],
            overall_summary[name]["mean_cost"],
            name,
        ),
    )

    lines = [
        "# Router Stub Baseline Report",
        "",
    ]
    for note in notes:
        lines.append(f"> Note: {note}")
    lines.extend(
        [
            "",
            "## Overall",
            "",
            "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for policy_name in policy_order:
        metrics = overall_summary[policy_name]
        lines.append(
            f"| {policy_name} | "
            f"{metrics['mean_utility']:.3f} | "
            f"{metrics['mean_regret']:.3f} | "
            f"{metrics['mean_accuracy']:.3f} | "
            f"{metrics['mean_cost']:.1f} | "
            f"{metrics['best_enabled_budget_accuracy']:.3f} | "
            f"{metrics['oracle_match_rate']:.3f} | "
            f"{metrics['high_regret_rate']:.3f} |"
        )

    for environment in sorted(per_environment_summary):
        lines.extend(
            [
                "",
                f"## {environment}",
                "",
                "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
            ]
        )
        env_summary = per_environment_summary[environment]
        env_policy_order = sorted(
            env_summary,
            key=lambda name: (
                -env_summary[name]["mean_utility"],
                env_summary[name]["mean_regret"],
                env_summary[name]["mean_cost"],
                name,
            ),
        )
        for policy_name in env_policy_order:
            metrics = env_summary[policy_name]
            lines.append(
                f"| {policy_name} | "
                f"{metrics['mean_utility']:.3f} | "
                f"{metrics['mean_regret']:.3f} | "
                f"{metrics['mean_accuracy']:.3f} | "
                f"{metrics['mean_cost']:.1f} | "
                f"{metrics['best_enabled_budget_accuracy']:.3f} | "
                f"{metrics['oracle_match_rate']:.3f} | "
                f"{metrics['high_regret_rate']:.3f} |"
            )

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = _parse_args()
    input_paths = _expand_inputs(args.inputs)
    if not input_paths:
        print("No label files found.")
        return 1

    label_rows: list[dict[str, Any]] = []
    raw_source_files: list[str] = []
    for path in input_paths:
        for row in _read_jsonl(path):
            row["_label_path"] = str(path)
            label_rows.append(row)
            raw_source_files.extend(_candidate_source_files_for_row(row))

    raw_index = _load_raw_index(raw_source_files)
    allowed_execution_modes = {
        item.strip().lower()
        for item in args.allowed_execution_modes.split(",")
        if item.strip()
    }
    examples, example_metadata, warnings = _build_examples(
        label_rows,
        raw_index=raw_index,
        allowed_execution_modes=allowed_execution_modes,
    )
    if not examples:
        print("No examples remained after filtering.")
        return 1

    env_counts = Counter(example.environment for example in examples)
    kept_pairs = [
        (example, metadata)
        for example, metadata in zip(examples, example_metadata)
        if env_counts[example.environment] >= args.min_examples_per_environment
    ]
    if not kept_pairs:
        print("No examples remained after environment-size filtering.")
        return 1
    examples = [pair[0] for pair in kept_pairs]
    example_metadata = [pair[1] for pair in kept_pairs]

    output_dir = args.output_dir or (DEFAULT_OUTPUT_ROOT / f"{_timestamp_slug()}_router_stub")
    output_dir.mkdir(parents=True, exist_ok=True)

    policy_factories = {
        "always_b0": lambda train_examples: FixedBudgetPolicy(BudgetLevel.B0),
        "always_b1": lambda train_examples: FixedBudgetPolicy(BudgetLevel.B1),
        "always_b2": lambda train_examples: FixedBudgetPolicy(BudgetLevel.B2),
        "confidence_early_stop_b0_b1_b2": lambda train_examples: ConfidenceEarlyStopRouter.fit(train_examples),
        "prompt_style_rule_b0_b1": lambda train_examples: PromptStyleRuleRouter.fit(train_examples),
        "delta_ridge_b0_b1": lambda train_examples: DeltaUtilityRidgeRouter.fit(train_examples),
        "delta_support_guard_b0_b1": lambda train_examples: DeltaSupportCalibratedRouter.fit(train_examples),
        "value_ridge_b0_b1_b2": lambda train_examples: PerBudgetValueRidgeRouter.fit(train_examples),
        "value_risk_fallback": lambda train_examples: ValueRiskFallbackRouter.fit(train_examples),
        "global_mean_utility": lambda train_examples: GlobalMeanUtilityRouter.fit(train_examples),
        "environment_mean_utility": lambda train_examples: EnvironmentMeanUtilityRouter.fit(train_examples),
        "environment_prompt_bucket": lambda train_examples: EnvironmentPromptBucketRouter.fit(train_examples),
    }

    prediction_rows: list[EvaluationRow] = []
    for policy_name, policy_factory in policy_factories.items():
        prediction_rows.extend(
            _evaluate_policy(
                policy_name=policy_name,
                policy_factory=policy_factory,
                examples=examples,
                example_metadata=example_metadata,
                split_mode=args.split_mode,
            )
        )

    predictions_path = output_dir / "router_stub_predictions.jsonl"
    with predictions_path.open("w", encoding="utf-8") as handle:
        for row in prediction_rows:
            handle.write(json.dumps(row.to_json_dict(), ensure_ascii=False) + "\n")

    overall_summary = {
        policy_name: _summarize_rows([row for row in prediction_rows if row.policy == policy_name])
        for policy_name in policy_factories
    }
    per_environment_summary: dict[str, dict[str, dict[str, float]]] = {}
    for environment in sorted({row.environment for row in prediction_rows}):
        per_environment_summary[environment] = {
            policy_name: _summarize_rows(
                [
                    row
                    for row in prediction_rows
                    if row.policy == policy_name and row.environment == environment
                ]
            )
            for policy_name in policy_factories
        }

    uses_vote_labels = all("_vote" in path.name for path in input_paths)
    uses_repaired_labels = all(".repaired.labels" in path.name for path in input_paths)
    report_notes = [
        "environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers."
    ]
    if uses_repaired_labels:
        report_notes.append(
            "This report uses repaired vote-based pilot labels regenerated after parser repair and offline raw-JSONL reanalysis."
        )
    elif uses_vote_labels:
        report_notes.append(
            "This report uses refreshed vote-based pilot labels generated after the new B2 selector."
        )
    else:
        report_notes.append(
            "Current label files predate the new B2 vote-based selector and should be regenerated after rerunning pilots."
        )

    summary = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "input_label_files": [str(path) for path in input_paths],
        "allowed_execution_modes": sorted(allowed_execution_modes),
        "split_mode": args.split_mode,
        "example_count": len(examples),
        "environment_counts": dict(sorted(Counter(example.environment for example in examples).items())),
        "warnings": warnings,
        "notes": report_notes,
        "overall": overall_summary,
        "per_environment": per_environment_summary,
    }

    summary_path = output_dir / "router_stub_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report_path = output_dir / "router_stub_report.md"
    _build_report(
        notes=report_notes,
        overall_summary=overall_summary,
        per_environment_summary=per_environment_summary,
        output_path=report_path,
    )

    print("router baseline complete")
    print(f"- examples: {len(examples)}")
    print(f"- split_mode: {args.split_mode}")
    print(f"- output_dir: {output_dir}")
    for policy_name in sorted(overall_summary, key=lambda name: (-overall_summary[name]['mean_utility'], name)):
        metrics = overall_summary[policy_name]
        print(
            f"- {policy_name}: "
            f"utility={metrics['mean_utility']:.3f}, "
            f"regret={metrics['mean_regret']:.3f}, "
            f"acc={metrics['mean_accuracy']:.3f}, "
            f"cost={metrics['mean_cost']:.1f}, "
            f"oracle_match={metrics['oracle_match_rate']:.3f}"
        )
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
