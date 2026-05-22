from __future__ import annotations

import argparse
from dataclasses import asdict
import csv
from pathlib import Path
from typing import Iterable

from eco_thinker.analysis.objective_improvements import (
    leave_one_environment_mixture,
    load_jsonl,
    mixture_summary,
    summarize_lambda_sensitivity,
)


DEFAULT_PROTOCOLS = {
    "holdout_explicit": Path(
        "research/router_baselines/"
        "2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/"
        "source_target_predictions.jsonl"
    ),
    "mixed_main": Path(
        "research/router_baselines/"
        "2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/"
        "source_target_predictions.jsonl"
    ),
}

DEFAULT_LAMBDAS = (0.0, 0.0005, 0.001, 0.002, 0.005)
POOL2_POLICIES = ("always_b0", "always_b1")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Analyze lambda sensitivity and leave-one-environment robustness "
            "from source-target prediction artifacts."
        )
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("research/local_validation/objective_improvements_2026-05-18"),
    )
    parser.add_argument(
        "--lambda-grid",
        type=float,
        nargs="+",
        default=list(DEFAULT_LAMBDAS),
    )
    parser.add_argument(
        "--protocol",
        action="append",
        default=[],
        help="Optional NAME=PATH override/addition. Defaults to the paper-grade holdout and mixed protocols.",
    )
    args = parser.parse_args()

    protocols = dict(DEFAULT_PROTOCOLS)
    for item in args.protocol:
        if "=" not in item:
            raise SystemExit(f"--protocol must be NAME=PATH, got: {item}")
        name, raw_path = item.split("=", 1)
        protocols[name] = Path(raw_path)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    report_lines = [
        "# Objective Robustness Analyses",
        "",
        "Generated from existing source-target prediction artifacts. Accuracy columns are the actual budget-level answer accuracies in the prediction rows, not oracle-budget rates.",
        "",
    ]

    for protocol_name, prediction_path in protocols.items():
        rows = load_jsonl(prediction_path)
        protocol_dir = args.output_dir / protocol_name
        protocol_dir.mkdir(parents=True, exist_ok=True)

        lambda_rows = summarize_lambda_sensitivity(rows, lambdas=args.lambda_grid)
        _write_csv(protocol_dir / "lambda_sensitivity.csv", lambda_rows)

        pool2_summary = mixture_summary(rows, policies=POOL2_POLICIES)
        pool2_leave_one = leave_one_environment_mixture(rows, policies=POOL2_POLICIES)
        _write_csv(protocol_dir / "mixture_pool2_summary.csv", [asdict(pool2_summary)])
        _write_csv(protocol_dir / "leave_one_environment_pool2.csv", pool2_leave_one)

        all_policy_summary = mixture_summary(rows)
        all_policy_leave_one = leave_one_environment_mixture(rows)
        _write_csv(protocol_dir / "mixture_all_policies_summary.csv", [asdict(all_policy_summary)])
        _write_csv(protocol_dir / "leave_one_environment_all_policies.csv", all_policy_leave_one)

        report_lines.extend(
            [
                f"## {protocol_name}",
                "",
                f"Prediction artifact: `{prediction_path}`",
                "",
                "### Lambda Sensitivity",
                "",
                _markdown_table(
                    lambda_rows,
                    [
                        "environment",
                        "accuracy_b0",
                        "accuracy_b1",
                        "delta_accuracy",
                        "delta_cost",
                        "lambda_flip",
                        "delta_utility_at_artifact_lambda",
                        "type_at_lambda_0.001",
                        "type_at_lambda_0.002",
                    ],
                ),
                "",
                "### Pool2 Leave-One-Environment Robustness",
                "",
                _summary_sentence(pool2_summary),
                "",
                _markdown_table(
                    pool2_leave_one,
                    [
                        "removed_environment",
                        "remaining_environments",
                        "best_unified_policy",
                        "utility_mixture_penalty",
                        "regret_mixture_penalty",
                        "environment_best_policy",
                    ],
                ),
                "",
                "### All-Policy Leave-One-Environment Robustness",
                "",
                _summary_sentence(all_policy_summary),
                "",
                _markdown_table(
                    all_policy_leave_one,
                    [
                        "removed_environment",
                        "remaining_environments",
                        "best_unified_policy",
                        "utility_mixture_penalty",
                        "regret_mixture_penalty",
                        "environment_best_policy",
                    ],
                ),
                "",
            ]
        )

    (args.output_dir / "analysis_report.md").write_text(
        "\n".join(report_lines) + "\n",
        encoding="utf-8",
    )


def _write_csv(path: Path, records: Iterable[dict]) -> None:
    rows = list(records)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fieldnames: list[str] = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _markdown_table(records: list[dict], columns: list[str]) -> str:
    if not records:
        return "_No rows._"
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    body = [
        "| " + " | ".join(_format_cell(record.get(column, "")) for column in columns) + " |"
        for record in records
    ]
    return "\n".join([header, separator, *body])


def _summary_sentence(summary) -> str:
    return (
        f"Macro best unified is `{summary.best_unified_policy}` "
        f"(utility {summary.best_unified_utility}, regret {summary.best_unified_regret}); "
        f"target-wise split reaches utility {summary.oracle_split_utility}, regret {summary.oracle_split_regret}; "
        f"mixture penalty is {summary.utility_mixture_penalty} utility / {summary.regret_mixture_penalty} regret."
    )


def _format_cell(value) -> str:
    if isinstance(value, float):
        return f"{value:.6g}"
    return str(value)


if __name__ == "__main__":
    main()
