from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

from eco_thinker.budgets import BudgetLevel
from eco_thinker.labels import is_catastrophic_underthinking
from eco_thinker.policies import (
    BestRouteBO1BudgetRouter,
    ConfidenceEarlyStopRouter,
    DeltaSupportCalibratedRouter,
    DeltaUtilityRidgeRouter,
    DeltaThresholdRouter,
    DifficultyBudgetRouter,
    FixedBudgetPolicy,
    GlobalMeanUtilityRouter,
    GroupRobustDeltaThresholdRouter,
    GroupRobustValueRiskFallbackRouter,
    LewisLimConfidenceCoTRouter,
    PerBudgetValueRidgeRouter,
    PromptStyleRuleRouter,
    RouterExample,
    SourceCompositionAwareTwoStageRouter,
    ValueRiskFallbackRouter,
)
from eco_thinker.scripts.run_router_baseline import (
    DEFAULT_ALLOWED_EXECUTION_MODES,
    DEFAULT_INPUT_GLOB,
    DEFAULT_OUTPUT_ROOT,
    EvaluationRow,
    _candidate_source_files_for_row,
    _build_examples,
    _expand_inputs,
    _load_raw_index,
    _read_jsonl,
    _select_budget_map,
    _best_budget_within_enabled,
    _summarize_rows,
)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Train router policies on source environments and evaluate on target environments."
    )
    parser.add_argument(
        "inputs",
        nargs="*",
        default=[DEFAULT_INPUT_GLOB],
        help="Label JSONL files or glob patterns.",
    )
    parser.add_argument(
        "--source-environments",
        required=True,
        help="Comma-separated source environments, e.g. S1,S2.",
    )
    parser.add_argument(
        "--target-environments",
        required=True,
        help="Comma-separated target environments, e.g. T1,T2 or T1,T2,T4.",
    )
    parser.add_argument(
        "--allowed-execution-modes",
        default=",".join(DEFAULT_ALLOWED_EXECUTION_MODES),
        help="Comma-separated execution modes to keep, e.g. pilot,smoke.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for predictions, summary, and markdown report.",
    )
    parser.add_argument(
        "--include-global-mean",
        action="store_true",
        help="Include GlobalMeanUtilityRouter as an extra weak learned baseline.",
    )
    return parser.parse_args()


def _timestamp_slug() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H%M%S")


def _parse_env_set(raw: str) -> set[str]:
    return {item.strip() for item in raw.split(",") if item.strip()}


def _evaluate_source_target_policy(
    *,
    policy_name: str,
    policy_factory,
    train_examples: Sequence[RouterExample],
    test_examples: Sequence[RouterExample],
    test_metadata: Sequence[dict[str, Any]],
) -> list[EvaluationRow]:
    policy = policy_factory(train_examples)
    enabled_budgets = tuple(getattr(policy, "enabled_budgets", tuple(BudgetLevel)))
    rows: list[EvaluationRow] = []
    for test_example, metadata in zip(test_examples, test_metadata):
        if hasattr(policy, "route_example"):
            decision = policy.route_example(test_example)
        else:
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


def _build_report(
    *,
    notes: Sequence[str],
    train_environments: Sequence[str],
    test_environments: Sequence[str],
    train_counts: dict[str, int],
    test_counts: dict[str, int],
    overall_summary: dict[str, dict[str, float]],
    per_environment_summary: dict[str, dict[str, dict[str, float]]],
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
        "# Source-Target Router Report",
        "",
    ]
    for note in notes:
        lines.append(f"> Note: {note}")
    lines.extend(
        [
            "",
            "## Protocol",
            "",
            f"- Train environments: `{', '.join(train_environments)}`",
            f"- Test environments: `{', '.join(test_environments)}`",
            f"- Train counts: `{train_counts}`",
            f"- Test counts: `{test_counts}`",
            "",
            "## Overall Target Summary",
            "",
            "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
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
            f"{metrics['high_regret_rate']:.3f} | "
            f"{metrics['fallback_rate']:.3f} |"
        )

    for environment in sorted(per_environment_summary):
        lines.extend(
            [
                "",
                f"## {environment}",
                "",
                "| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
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
                f"{metrics['high_regret_rate']:.3f} | "
                f"{metrics['fallback_rate']:.3f} |"
            )

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = _parse_args()
    input_paths = _expand_inputs(args.inputs)
    if not input_paths:
        print("No label files found.")
        return 1

    source_environments = sorted(_parse_env_set(args.source_environments))
    target_environments = sorted(_parse_env_set(args.target_environments))
    if not source_environments or not target_environments:
        print("Both source and target environments are required.")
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

    train_pairs = [
        (example, metadata)
        for example, metadata in zip(examples, example_metadata)
        if example.environment in source_environments
    ]
    test_pairs = [
        (example, metadata)
        for example, metadata in zip(examples, example_metadata)
        if example.environment in target_environments
    ]
    if not train_pairs:
        print("No source-environment examples remained after filtering.")
        return 1
    if not test_pairs:
        print("No target-environment examples remained after filtering.")
        return 1

    train_examples = [pair[0] for pair in train_pairs]
    test_examples = [pair[0] for pair in test_pairs]
    test_metadata = [pair[1] for pair in test_pairs]

    output_dir = args.output_dir or (DEFAULT_OUTPUT_ROOT / f"{_timestamp_slug()}_source_target")
    output_dir.mkdir(parents=True, exist_ok=True)

    policy_factories = {
        "always_b0": lambda train: FixedBudgetPolicy(BudgetLevel.B0),
        "always_b1": lambda train: FixedBudgetPolicy(BudgetLevel.B1),
        "always_b2": lambda train: FixedBudgetPolicy(BudgetLevel.B2),
        "best_route_bo1_b0_b1_b2": lambda train: BestRouteBO1BudgetRouter.fit(train),
        "lewis_lim_confidence_cot_b0_b1": lambda train: LewisLimConfidenceCoTRouter.fit(train),
        "difficulty_router_b0_b1_b2": lambda train: DifficultyBudgetRouter.fit(train),
        "confidence_early_stop_b0_b1_b2": lambda train: ConfidenceEarlyStopRouter.fit(train),
        "prompt_style_rule_b0_b1": lambda train: PromptStyleRuleRouter.fit(train),
        "delta_ridge_b0_b1": lambda train: DeltaUtilityRidgeRouter.fit(train),
        "delta_threshold_b0_b1": lambda train: DeltaThresholdRouter.fit(train),
        "group_robust_delta_threshold_b0_b1": lambda train: GroupRobustDeltaThresholdRouter.fit(train),
        "delta_support_guard_b0_b1": lambda train: DeltaSupportCalibratedRouter.fit(train),
        "source_composition_two_stage_b0_b1": lambda train: SourceCompositionAwareTwoStageRouter.fit(train),
        "value_ridge_b0_b1_b2": lambda train: PerBudgetValueRidgeRouter.fit(train),
        "value_risk_fallback": lambda train: ValueRiskFallbackRouter.fit(train),
        "group_robust_value_risk_fallback": lambda train: GroupRobustValueRiskFallbackRouter.fit(train),
    }
    if args.include_global_mean:
        policy_factories["global_mean_utility"] = lambda train: GlobalMeanUtilityRouter.fit(train)

    prediction_rows: list[EvaluationRow] = []
    for policy_name, policy_factory in policy_factories.items():
        prediction_rows.extend(
            _evaluate_source_target_policy(
                policy_name=policy_name,
                policy_factory=policy_factory,
                train_examples=train_examples,
                test_examples=test_examples,
                test_metadata=test_metadata,
            )
        )

    predictions_path = output_dir / "source_target_predictions.jsonl"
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
    notes = [
        "This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.",
        "environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.",
    ]
    if uses_repaired_labels:
        notes.append(
            "Input labels use repaired vote-based pilot labels regenerated after parser repair and offline raw-JSONL reanalysis."
        )
    elif uses_vote_labels:
        notes.append(
            "Input labels use vote-based pilot labels generated after the new B2 selector."
        )

    summary = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "input_label_files": [str(path) for path in input_paths],
        "allowed_execution_modes": sorted(allowed_execution_modes),
        "source_environments": source_environments,
        "target_environments": target_environments,
        "source_example_count": len(train_examples),
        "target_example_count": len(test_examples),
        "source_environment_counts": dict(sorted(Counter(example.environment for example in train_examples).items())),
        "target_environment_counts": dict(sorted(Counter(example.environment for example in test_examples).items())),
        "warnings": warnings,
        "notes": notes,
        "overall": overall_summary,
        "per_environment": per_environment_summary,
    }

    summary_path = output_dir / "source_target_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report_path = output_dir / "source_target_report.md"
    _build_report(
        notes=notes,
        train_environments=source_environments,
        test_environments=target_environments,
        train_counts=summary["source_environment_counts"],
        test_counts=summary["target_environment_counts"],
        overall_summary=overall_summary,
        per_environment_summary=per_environment_summary,
        output_path=report_path,
    )

    print("source-target router complete")
    print(f"- train_envs: {source_environments}")
    print(f"- target_envs: {target_environments}")
    print(f"- train_examples: {len(train_examples)}")
    print(f"- target_examples: {len(test_examples)}")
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
