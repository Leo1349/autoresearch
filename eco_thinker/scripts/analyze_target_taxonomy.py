from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path
from typing import Any

from eco_thinker.tasks.specs import DEFAULT_ENVIRONMENTS


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Build a paper-ready taxonomy summary from label-summary JSON files. "
            "The taxonomy is defined over fixed-budget utility preferences and "
            "task metadata in eco_thinker.tasks.specs."
        )
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="Label summary JSON files, directories, or glob patterns.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Directory for markdown and JSON outputs.",
    )
    parser.add_argument(
        "--environments",
        default="",
        help="Optional comma-separated environment allowlist.",
    )
    parser.add_argument(
        "--pool2-margin",
        type=float,
        default=0.02,
        help="Minimum absolute utility gap between b0 and b1 required for a hard pool2 class.",
    )
    return parser.parse_args()


def _expand_inputs(raw_inputs: list[str]) -> list[Path]:
    results: list[Path] = []
    seen: set[Path] = set()
    for raw in raw_inputs:
        matches = glob.glob(raw, recursive=True) if any(ch in raw for ch in "*?[]") else [raw]
        for match in matches:
            path = Path(match)
            if path.is_dir():
                candidates = sorted(path.rglob("*.labels.summary.json"))
            elif path.exists():
                candidates = [path]
            else:
                candidates = []
            for candidate in candidates:
                resolved = candidate.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    results.append(resolved)
    return results


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _infer_environment(path: Path, payload: dict[str, Any]) -> str:
    input_files = payload.get("input_files") or []
    for input_file in input_files:
        raw = str(input_file)
        lower = raw.lower()
        for environment in DEFAULT_ENVIRONMENTS:
            token = f"_{environment.lower()}_"
            if token in lower or lower.endswith(f"_{environment.lower()}.jsonl"):
                return environment
    lower_name = path.name.lower()
    for environment in DEFAULT_ENVIRONMENTS:
        token = f"_{environment.lower()}_"
        if token in lower_name or lower_name.startswith(environment.lower()):
            return environment
    raise ValueError(f"Unable to infer environment for {path}")


def _mean(metrics: dict[str, Any], budget: str) -> float:
    return float((metrics or {}).get(budget, 0.0))


def _sort_budget_items(utility_by_budget: dict[str, float]) -> list[tuple[str, float]]:
    return sorted(
        utility_by_budget.items(),
        key=lambda item: (-item[1], item[0]),
    )


def _classify_pool2(
    *,
    role: str,
    utility_b0: float,
    utility_b1: float,
    margin_threshold: float,
) -> tuple[str, str]:
    gap = utility_b1 - utility_b0
    if abs(gap) < margin_threshold:
        return ("source_mixed" if role == "source" else "target_mixed", "utility gap too small")
    if gap > 0:
        if role == "source":
            return ("positive_b1_source", "b1 utility exceeds b0")
        return ("b1_capture", "b1 utility exceeds b0")
    if role == "source":
        return ("control_b0_source", "b0 utility exceeds b1")
    return ("b0_fallback", "b0 utility exceeds b1")


def main() -> int:
    args = _parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    allowlist = {item.strip() for item in args.environments.split(",") if item.strip()}
    rows: list[dict[str, Any]] = []

    for path in _expand_inputs(args.inputs):
        payload = _load_json(path)
        environment = _infer_environment(path, payload)
        if allowlist and environment not in allowlist:
            continue
        spec = DEFAULT_ENVIRONMENTS.get(environment)
        if spec is None:
            continue

        utility_by_budget = {
            budget: float(value)
            for budget, value in (payload.get("utility_mean_by_budget") or {}).items()
        }
        oracle_rate = {
            budget: float(value)
            for budget, value in (payload.get("oracle_budget_rate") or {}).items()
        }
        accuracy_by_budget = {
            budget: float(value)
            for budget, value in (payload.get("accuracy_mean_by_budget") or {}).items()
        }
        cost_by_budget = {
            budget: float(value)
            for budget, value in (payload.get("cost_mean_by_budget") or {}).items()
        }

        ranked = _sort_budget_items(utility_by_budget)
        best_budget, best_utility = ranked[0]
        second_budget, second_utility = ranked[1] if len(ranked) > 1 else ("", best_utility)
        utility_b0 = _mean(utility_by_budget, "b0")
        utility_b1 = _mean(utility_by_budget, "b1")
        utility_b2 = _mean(utility_by_budget, "b2")
        pool2_label, pool2_reason = _classify_pool2(
            role=str(spec.metadata.get("shift_role", "")),
            utility_b0=utility_b0,
            utility_b1=utility_b1,
            margin_threshold=args.pool2_margin,
        )
        rows.append(
            {
                "environment": environment,
                "role": spec.metadata.get("shift_role", ""),
                "shift_type": spec.metadata.get("shift_type", ""),
                "target_group": spec.metadata.get("target_group", ""),
                "family": spec.metadata.get("family", ""),
                "prompt_template": spec.prompt_template,
                "domain": spec.domain,
                "pool2_label": pool2_label,
                "pool2_reason": pool2_reason,
                "best_budget": best_budget,
                "best_utility": best_utility,
                "runner_up_budget": second_budget,
                "runner_up_utility": second_utility,
                "utility_gap_top2": best_utility - second_utility,
                "utility_b0": utility_b0,
                "utility_b1": utility_b1,
                "utility_b2": utility_b2,
                "pool2_gap_b1_minus_b0": utility_b1 - utility_b0,
                "oracle_b0": _mean(oracle_rate, "b0"),
                "oracle_b1": _mean(oracle_rate, "b1"),
                "oracle_b2": _mean(oracle_rate, "b2"),
                "accuracy_b0": _mean(accuracy_by_budget, "b0"),
                "accuracy_b1": _mean(accuracy_by_budget, "b1"),
                "accuracy_b2": _mean(accuracy_by_budget, "b2"),
                "cost_b0": _mean(cost_by_budget, "b0"),
                "cost_b1": _mean(cost_by_budget, "b1"),
                "cost_b2": _mean(cost_by_budget, "b2"),
                "mean_oracle_margin": float(payload.get("mean_oracle_margin", 0.0)),
                "summary_path": str(path),
            }
        )

    rows.sort(key=lambda row: (row["role"], row["environment"]))
    summary = {
        "pool2_margin": args.pool2_margin,
        "environments": rows,
        "counts_by_pool2_label": {},
    }
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["pool2_label"]] = counts.get(row["pool2_label"], 0) + 1
    summary["counts_by_pool2_label"] = counts

    (output_dir / "target_taxonomy_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Target Taxonomy Report",
        "",
        f"- Pool2 margin threshold: `{args.pool2_margin:.3f}`",
        "",
        "## Counts by Pool2 Label",
        "",
        "| Label | Count |",
        "| --- | ---: |",
    ]
    for label, count in sorted(counts.items()):
        lines.append(f"| {label} | {count} |")
    lines.extend(
        [
            "",
            "## Environment Table",
            "",
            "| Env | Role | Shift | Group | Family | Prompt | Domain | Pool2 Label | Best Budget | Gap b1-b0 | Oracle b0 | Oracle b1 | Mean Oracle Margin |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in rows:
        lines.append(
            f"| {row['environment']} | {row['role']} | {row['shift_type'] or '-'} | "
            f"{row['target_group'] or '-'} | {row['family'] or '-'} | {row['prompt_template']} | "
            f"{row['domain']} | {row['pool2_label']} | {row['best_budget']} | "
            f"{row['pool2_gap_b1_minus_b0']:.3f} | {row['oracle_b0']:.3f} | "
            f"{row['oracle_b1']:.3f} | {row['mean_oracle_margin']:.3f} |"
        )

    (output_dir / "target_taxonomy_report.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("target taxonomy analysis complete")
    print(f"- output_dir: {output_dir}")
    for row in rows:
        print(
            f"- {row['environment']}: pool2_label={row['pool2_label']} "
            f"best_budget={row['best_budget']} gap={row['pool2_gap_b1_minus_b0']:.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
