from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from eco_thinker.tasks.specs import get_environment


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Build a paper-ready target taxonomy + calibration-ablation report "
            "from existing local_validation summaries."
        )
    )
    parser.add_argument(
        "--taxonomy-summary",
        action="append",
        default=[],
        help="Calibration summary JSON used for taxonomy, in the form label=path.",
    )
    parser.add_argument(
        "--selection-summary",
        action="append",
        default=[],
        help="Selection behavior summary JSON, in the form label=path.",
    )
    parser.add_argument(
        "--pool-ablation",
        action="append",
        default=[],
        help="Pool ablation calibration summary JSON, in the form label=path.",
    )
    parser.add_argument(
        "--focus-k",
        default="8,32",
        help="Comma-separated calibration sizes to surface in the ablation tables.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Directory for outputs.",
    )
    parser.add_argument(
        "--title",
        default="Target Taxonomy and Calibration Analysis",
        help="Markdown report title.",
    )
    return parser.parse_args()


def _parse_labeled_paths(items: list[str]) -> list[tuple[str, Path]]:
    parsed: list[tuple[str, Path]] = []
    for raw in items:
        if "=" not in raw:
            raise ValueError(f"Invalid argument {raw!r}; expected label=path")
        label, raw_path = raw.split("=", 1)
        parsed.append((label.strip(), Path(raw_path).resolve()))
    return parsed


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _format_metric(value: float) -> str:
    return f"{value:.3f}"


def _taxonomy_label(environment: str, shift_type: str, oracle_policy: str) -> str:
    if oracle_policy == "always_b1":
        if shift_type == "model":
            return "positive-transfer / model-shift / b1-capture"
        return "positive-transfer / b1-capture"
    if "model_cross_family" in shift_type and "prompt" in shift_type:
        return "conservative-failure / cross-family+prompt / b0-fallback"
    if "model_cross_family" in shift_type:
        return "conservative-failure / cross-family / b0-fallback"
    if shift_type == "model+prompt":
        return "conservative-failure / compositional / b0-fallback"
    if shift_type == "prompt":
        return "conservative-failure / prompt / b0-fallback"
    if shift_type == "domain":
        return "conservative-failure / domain / b0-fallback"
    if shift_type == "model":
        return "conservative-failure / model / b0-fallback"
    return f"uncategorized / {environment}"


def _extract_taxonomy(
    taxonomy_payloads: list[tuple[str, dict[str, Any]]],
    selection_payloads: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for label, payload in taxonomy_payloads:
        for environment, policy_stats in payload.get("full_target_best_policies", {}).items():
            spec = get_environment(environment)
            shift_type = str(spec.metadata.get("shift_type", ""))
            entry = merged.setdefault(
                environment,
                {
                    "environment": environment,
                    "shift_type": shift_type,
                    "model": spec.model,
                    "prompt_template": spec.prompt_template,
                    "domain": spec.domain,
                    "oracle_pool2_policy": policy_stats["policy"],
                    "oracle_pool2_utility": float(policy_stats["mean_utility"]),
                    "oracle_pool2_regret": float(policy_stats["mean_regret"]),
                    "taxonomy_source": label,
                },
            )
            entry["oracle_pool2_policy"] = policy_stats["policy"]
            entry["oracle_pool2_utility"] = float(policy_stats["mean_utility"])
            entry["oracle_pool2_regret"] = float(policy_stats["mean_regret"])
            entry["taxonomy_source"] = label

    for environment, entry in merged.items():
        entry["target_type"] = _taxonomy_label(
            environment,
            entry["shift_type"],
            entry["oracle_pool2_policy"],
        )
        for label, payload in selection_payloads.items():
            calibration_results = payload.get("calibration_results", {})
            if "8" in calibration_results and environment in calibration_results["8"].get("per_environment", {}):
                per_env = calibration_results["8"]["per_environment"][environment]
                entry["selection_k8"] = per_env.get("selection_frequency", {})
                entry["utility_gain_k8"] = float(per_env.get("utility_gain_vs_best_unified", 0.0))
                entry["regret_reduction_k8"] = float(per_env.get("regret_reduction_vs_best_unified", 0.0))
            if "32" in calibration_results and environment in calibration_results["32"].get("per_environment", {}):
                per_env = calibration_results["32"]["per_environment"][environment]
                entry["selection_k32"] = per_env.get("selection_frequency", {})
                entry["utility_gain_k32"] = float(per_env.get("utility_gain_vs_best_unified", 0.0))
                entry["regret_reduction_k32"] = float(per_env.get("regret_reduction_vs_best_unified", 0.0))

    return [merged[name] for name in sorted(merged)]


def _extract_ablation(
    labeled_payloads: list[tuple[str, dict[str, Any]]],
    focus_k: list[str],
) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for label, payload in labeled_payloads:
        best_unified = payload["best_unified_policy"]
        oracle = payload["target_wise_oracle_split"]
        row: dict[str, Any] = {
            "label": label,
            "candidate_policies": payload.get("candidate_policies", []),
            "best_unified_policy": best_unified["policy"],
            "best_unified_utility": float(best_unified["mean_utility"]),
            "best_unified_regret": float(best_unified["mean_regret"]),
            "oracle_utility": float(oracle["mean_utility"]),
            "oracle_regret": float(oracle["mean_regret"]),
        }
        utility_gap = float(oracle["mean_utility"]) - float(best_unified["mean_utility"])
        regret_gap = float(best_unified["mean_regret"]) - float(oracle["mean_regret"])
        for k in focus_k:
            metrics = payload.get("calibration_results", {}).get(k, {}).get("mean_over_seeds")
            if not metrics:
                continue
            utility_gain = float(metrics["mean_utility"]) - float(best_unified["mean_utility"])
            regret_reduction = float(best_unified["mean_regret"]) - float(metrics["mean_regret"])
            row[f"k{k}_utility"] = float(metrics["mean_utility"])
            row[f"k{k}_regret"] = float(metrics["mean_regret"])
            row[f"k{k}_utility_gain"] = utility_gain
            row[f"k{k}_regret_reduction"] = regret_reduction
            row[f"k{k}_utility_recovery"] = (utility_gain / utility_gap) if utility_gap > 0 else 0.0
            row[f"k{k}_regret_recovery"] = (regret_reduction / regret_gap) if regret_gap > 0 else 0.0
        results.append(row)
    return results


def _write_markdown(
    *,
    title: str,
    taxonomy_rows: list[dict[str, Any]],
    ablation_rows: list[dict[str, Any]],
    focus_k: list[str],
    output_path: Path,
) -> None:
    lines = [
        f"# {title}",
        "",
        "## Target Taxonomy",
        "",
        "| Env | Shift Type | Prompt | Model | Oracle Pool2 Policy | Target Type | Utility@Oracle | Regret@Oracle | K=8 Selection | K=32 Selection |",
        "| --- | --- | --- | --- | --- | --- | ---: | ---: | --- | --- |",
    ]
    for row in taxonomy_rows:
        lines.append(
            "| "
            + " | ".join(
                [
                    row["environment"],
                    row["shift_type"],
                    row["prompt_template"],
                    row["model"].split("/")[-1],
                    row["oracle_pool2_policy"],
                    row["target_type"],
                    _format_metric(float(row["oracle_pool2_utility"])),
                    _format_metric(float(row["oracle_pool2_regret"])),
                    ", ".join(f"{k}:{v:.2f}" for k, v in sorted(row.get("selection_k8", {}).items())) or "-",
                    ", ".join(f"{k}:{v:.2f}" for k, v in sorted(row.get("selection_k32", {}).items())) or "-",
                ]
            )
            + " |"
        )

    lines.extend(
        [
            "",
            "## Calibration Pool Ablation",
            "",
            "| Label | Policies | Unified | Utility | Regret | Oracle Utility | Oracle Regret | "
            + " | ".join(
                f"K={k} Utility | K={k} Regret | K={k} Utility Recovery | K={k} Regret Recovery"
                for k in focus_k
            )
            + " |",
            "| --- | --- | --- | ---: | ---: | ---: | ---: | "
            + " | ".join("---: | ---: | ---: | ---:" for _ in focus_k)
            + " |",
        ]
    )
    for row in ablation_rows:
        cells = [
            row["label"],
            ", ".join(row["candidate_policies"]),
            row["best_unified_policy"],
            _format_metric(float(row["best_unified_utility"])),
            _format_metric(float(row["best_unified_regret"])),
            _format_metric(float(row["oracle_utility"])),
            _format_metric(float(row["oracle_regret"])),
        ]
        for k in focus_k:
            cells.extend(
                [
                    _format_metric(float(row.get(f"k{k}_utility", 0.0))),
                    _format_metric(float(row.get(f"k{k}_regret", 0.0))),
                    _format_metric(float(row.get(f"k{k}_utility_recovery", 0.0))),
                    _format_metric(float(row.get(f"k{k}_regret_recovery", 0.0))),
                ]
            )
        lines.append("| " + " | ".join(cells) + " |")

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = _parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    focus_k = [item.strip() for item in args.focus_k.split(",") if item.strip()]

    taxonomy_payloads = [(label, _load_json(path)) for label, path in _parse_labeled_paths(args.taxonomy_summary)]
    selection_payloads = {label: _load_json(path) for label, path in _parse_labeled_paths(args.selection_summary)}
    ablation_payloads = [(label, _load_json(path)) for label, path in _parse_labeled_paths(args.pool_ablation)]

    taxonomy_rows = _extract_taxonomy(taxonomy_payloads, selection_payloads)
    ablation_rows = _extract_ablation(ablation_payloads, focus_k)
    summary = {
        "title": args.title,
        "taxonomy": taxonomy_rows,
        "pool_ablation": ablation_rows,
    }
    (output_dir / "target_taxonomy_calibration_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    _write_markdown(
        title=args.title,
        taxonomy_rows=taxonomy_rows,
        ablation_rows=ablation_rows,
        focus_k=focus_k,
        output_path=output_dir / "target_taxonomy_calibration_report.md",
    )
    print(f"Wrote {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
