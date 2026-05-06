from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


REPO_ROOT = _repo_root()


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build appendix-ready tables from the balanced paper-grade result bundle."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPO_ROOT / "research" / "local_validation" / "appendix_tables_2026-03-30_balanced256",
    )
    parser.add_argument(
        "--stats-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "paper_stats_2026-03-30_balanced256_v2"
        / "paper_significance_summary.json",
    )
    parser.add_argument(
        "--source-composition-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "source_composition_formal_2026-03-30_balanced256"
        / "source_composition_summary.json",
    )
    parser.add_argument(
        "--holdout-calibration-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "paper_bundle_t4_t6_t7_2026-03-30_balanced256_explicit"
        / "pool2"
        / "target_calibration_summary.json",
    )
    parser.add_argument(
        "--mixed-calibration-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "paper_bundle_mixed_targets_2026-03-30_balanced256"
        / "pool2"
        / "target_calibration_summary.json",
    )
    parser.add_argument(
        "--holdout-selection-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "paper_bundle_t4_t6_t7_2026-03-30_balanced256_explicit"
        / "pool2"
        / "selection_behavior"
        / "selection_behavior_summary.json",
    )
    parser.add_argument(
        "--mixed-selection-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "paper_bundle_mixed_targets_2026-03-30_balanced256"
        / "pool2"
        / "selection_behavior"
        / "selection_behavior_summary.json",
    )
    parser.add_argument(
        "--environment-summaries",
        nargs="*",
        default=[
            str(REPO_ROOT / "research" / "local_validation" / "merged_labels_2026-03-30" / "s1_qwen25_7b_l256.labels.summary.json"),
            str(REPO_ROOT / "research" / "remote_runs" / "2026-03-25_pilot_s2_qwen25_7b_instruct_vote_l256" / "remote_pilot_s2_qwen25_7b_instruct_vote_l256.labels.summary.json"),
            str(REPO_ROOT / "research" / "local_validation" / "merged_labels_2026-03-30" / "t1_qwen25_7b_l256.labels.summary.json"),
            str(REPO_ROOT / "research" / "local_validation" / "merged_labels_2026-03-30" / "t2_qwen25_7b_l256.labels.summary.json"),
            str(REPO_ROOT / "research" / "remote_runs" / "2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf" / "remote_pilot_t4_qwen25_3b_instruct_vote_l256hf.labels.summary.json"),
            str(REPO_ROOT / "research" / "local_validation" / "merged_labels_2026-03-30" / "t5_qwen25_7b_l256.labels.summary.json"),
            str(REPO_ROOT / "research" / "remote_runs" / "2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256" / "remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.summary.json"),
            str(REPO_ROOT / "research" / "local_validation" / "merged_labels_2026-03-30" / "t7_mistral_7b_l256.labels.summary.json"),
        ],
        help="Environment summary JSON files used to build the environment inventory table.",
    )
    return parser.parse_args()


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _infer_env_name(path: Path) -> str:
    stem = path.stem.lower()
    for candidate in ("s1", "s2", "t1", "t2", "t4", "t5", "t6", "t7"):
        if stem.startswith(candidate) or f"_{candidate}_" in stem or stem.endswith(candidate):
            return candidate.upper()
    for candidate in ("S1", "S2", "T1", "T2", "T4", "T5", "T6", "T7"):
        if candidate in path.name:
            return candidate
    return path.stem


def _environment_inventory(paths: list[Path]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in paths:
        summary = _read_json(path)
        rows.append(
            {
                "environment": _infer_env_name(path),
                "path": str(path),
                "groups": int(summary["total_groups"]),
                "oracle_b0_rate": round(float(summary["oracle_budget_rate"]["b0"]), 6),
                "oracle_b1_rate": round(float(summary["oracle_budget_rate"]["b1"]), 6),
                "oracle_b2_rate": round(float(summary["oracle_budget_rate"]["b2"]), 6),
                "utility_b0": round(float(summary["utility_mean_by_budget"]["b0"]), 6),
                "utility_b1": round(float(summary["utility_mean_by_budget"]["b1"]), 6),
                "utility_b2": round(float(summary["utility_mean_by_budget"]["b2"]), 6),
                "delta_u_b1_b0": round(
                    float(summary["utility_mean_by_budget"]["b1"]) - float(summary["utility_mean_by_budget"]["b0"]),
                    6,
                ),
            }
        )
    return sorted(rows, key=lambda item: item["environment"])


def _source_composition_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    grouped = summary.get("grouped_by_target_signature")
    if grouped is None:
        grouped = {}
        for setting in summary.get("settings", []):
            grouped.setdefault(setting["target_signature"], []).append(setting)
    for target_signature, block in grouped.items():
        for setting in block:
            rows.append(
                {
                    "target_signature": target_signature,
                    "source_label": setting["source_label"],
                    "best_unified_policy": setting["best_unified_policy"],
                    "mean_utility": round(float(setting["best_unified_metrics"]["mean_utility"]), 6),
                    "mean_regret": round(float(setting["best_unified_metrics"]["mean_regret"]), 6),
                    "best_fixed_policy": setting["best_fixed_policy"],
                    "best_fixed_utility": round(float(setting["best_fixed_metrics"]["mean_utility"]), 6),
                    "best_fixed_regret": round(float(setting["best_fixed_metrics"]["mean_regret"]), 6),
                    "gain_vs_fixed": round(float(setting.get("gain_vs_fixed", setting.get("gain_vs_best_fixed", 0.0))), 6),
                    "regret_reduction_vs_fixed": round(
                        float(
                            setting.get(
                                "regret_reduction_vs_fixed",
                                setting.get("regret_reduction_vs_best_fixed", 0.0),
                            )
                        ),
                        6,
                    ),
                }
            )
    return rows


def _bootstrap_rows(stats_summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for split_name, block in stats_summary["mixture_penalty"].items():
        for metric in ("utility_gap", "regret_gap"):
            metric_block = block[metric]
            rows.append(
                {
                    "section": "mixture_penalty",
                    "setting": split_name,
                    "metric": metric,
                    "mean": round(float(metric_block["mean"]), 6),
                    "ci_low": round(float(metric_block["ci_low"]), 6),
                    "ci_high": round(float(metric_block["ci_high"]), 6),
                    "pvalue": float(metric_block["pvalue"]),
                }
            )
    for cal_name, block in stats_summary["calibration"].items():
        for k, k_block in block["ks"].items():
            utility_gain = k_block.get("utility_gain_vs_best_unified", k_block.get("utility_gain_vs_unified"))
            regret_reduction = k_block.get(
                "regret_reduction_vs_best_unified",
                k_block.get("regret_reduction_vs_unified"),
            )
            utility_pvalue = k_block.get(
                "utility_gain_pvalue",
                k_block.get("utility_gain_vs_unified_pvalue", utility_gain.get("pvalue")),
            )
            regret_pvalue = k_block.get(
                "regret_reduction_pvalue",
                k_block.get("regret_reduction_vs_unified_pvalue", regret_reduction.get("pvalue")),
            )
            rows.append(
                {
                    "section": "calibration",
                    "setting": cal_name,
                    "metric": f"k={k}_utility_gain",
                    "mean": round(float(utility_gain["mean"]), 6),
                    "ci_low": round(float(utility_gain["ci_low"]), 6),
                    "ci_high": round(float(utility_gain["ci_high"]), 6),
                    "pvalue": float(utility_pvalue),
                }
            )
            rows.append(
                {
                    "section": "calibration",
                    "setting": cal_name,
                    "metric": f"k={k}_regret_reduction",
                    "mean": round(float(regret_reduction["mean"]), 6),
                    "ci_low": round(float(regret_reduction["ci_low"]), 6),
                    "ci_high": round(float(regret_reduction["ci_high"]), 6),
                    "pvalue": float(regret_pvalue),
                }
            )
    return rows


def _seed_rows(tag: str, summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for k, block in sorted(summary["calibration_results"].items(), key=lambda item: int(item[0])):
        mean_over = block["mean_over_seeds"]
        std_over = block["std_over_seeds"]
        rows.append(
            {
                "setting": tag,
                "k": int(k),
                "mean_utility": round(float(mean_over["mean_utility"]), 6),
                "std_utility": round(float(std_over["mean_utility"]), 6),
                "mean_regret": round(float(mean_over["mean_regret"]), 6),
                "std_regret": round(float(std_over["mean_regret"]), 6),
                "utility_gain_vs_unified": round(float(block["utility_gain_vs_best_unified"]), 6),
                "regret_reduction_vs_unified": round(float(block["regret_reduction_vs_best_unified"]), 6),
            }
        )
    return rows


def _selection_rows(tag: str, summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for k in ("8", "32"):
        if k not in summary["calibration_results"]:
            continue
        per_env = summary["calibration_results"][k]["per_environment"]
        for environment, block in sorted(per_env.items()):
            frequencies = block["selection_frequency"]
            rows.append(
                {
                    "setting": tag,
                    "k": int(k),
                    "environment": environment,
                    "freq_always_b0": round(float(frequencies.get("always_b0", 0.0)), 6),
                    "freq_always_b1": round(float(frequencies.get("always_b1", 0.0)), 6),
                    "utility_gain_vs_best_unified": round(float(block["utility_gain_vs_best_unified"]), 6),
                    "regret_reduction_vs_best_unified": round(float(block["regret_reduction_vs_best_unified"]), 6),
                    "oracle_policy": block.get("oracle_policy", ""),
                    "best_unified_policy": block.get("best_unified_policy", ""),
                }
            )
    return rows


def main() -> int:
    args = _parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    stats_summary = _read_json(args.stats_summary.resolve())
    source_comp_summary = _read_json(args.source_composition_summary.resolve())
    holdout_cal_summary = _read_json(args.holdout_calibration_summary.resolve())
    mixed_cal_summary = _read_json(args.mixed_calibration_summary.resolve())
    holdout_sel_summary = _read_json(args.holdout_selection_summary.resolve())
    mixed_sel_summary = _read_json(args.mixed_selection_summary.resolve())

    env_rows = _environment_inventory([Path(item).resolve() for item in args.environment_summaries])
    source_comp_rows = _source_composition_rows(source_comp_summary)
    bootstrap_rows = _bootstrap_rows(stats_summary)
    seed_rows = _seed_rows("holdout_pool2", holdout_cal_summary) + _seed_rows("mixed_pool2", mixed_cal_summary)
    selection_rows = _selection_rows("holdout_pool2", holdout_sel_summary) + _selection_rows("mixed_pool2", mixed_sel_summary)

    _write_csv(
        output_dir / "environment_inventory.csv",
        env_rows,
        [
            "environment",
            "path",
            "groups",
            "oracle_b0_rate",
            "oracle_b1_rate",
            "oracle_b2_rate",
            "utility_b0",
            "utility_b1",
            "utility_b2",
            "delta_u_b1_b0",
        ],
    )
    _write_csv(
        output_dir / "source_composition_table.csv",
        source_comp_rows,
        [
            "target_signature",
            "source_label",
            "best_unified_policy",
            "mean_utility",
            "mean_regret",
            "best_fixed_policy",
            "best_fixed_utility",
            "best_fixed_regret",
            "gain_vs_fixed",
            "regret_reduction_vs_fixed",
        ],
    )
    _write_csv(
        output_dir / "bootstrap_significance_table.csv",
        bootstrap_rows,
        ["section", "setting", "metric", "mean", "ci_low", "ci_high", "pvalue"],
    )
    _write_csv(
        output_dir / "calibration_seed_sweep_table.csv",
        seed_rows,
        [
            "setting",
            "k",
            "mean_utility",
            "std_utility",
            "mean_regret",
            "std_regret",
            "utility_gain_vs_unified",
            "regret_reduction_vs_unified",
        ],
    )
    _write_csv(
        output_dir / "selection_behavior_table.csv",
        selection_rows,
        [
            "setting",
            "k",
            "environment",
            "freq_always_b0",
            "freq_always_b1",
            "utility_gain_vs_best_unified",
            "regret_reduction_vs_best_unified",
            "oracle_policy",
            "best_unified_policy",
        ],
    )

    lines = [
        "# Appendix Tables",
        "",
        "## A1. Environment Inventory",
        "",
        "| Env | Groups | Oracle b0 | Oracle b1 | Oracle b2 | u(b0) | u(b1) | u(b2) | Δu(b1-b0) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in env_rows:
        lines.append(
            f"| {row['environment']} | {row['groups']} | {row['oracle_b0_rate']:.3f} | {row['oracle_b1_rate']:.3f} | "
            f"{row['oracle_b2_rate']:.3f} | {row['utility_b0']:.3f} | {row['utility_b1']:.3f} | "
            f"{row['utility_b2']:.3f} | {row['delta_u_b1_b0']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## A2. Source Composition",
            "",
            "| Targets | Source | Best Policy | Utility | Regret | Gain vs Fixed | Regret Reduction vs Fixed |",
            "| --- | --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in source_comp_rows:
        lines.append(
            f"| {row['target_signature']} | {row['source_label']} | {row['best_unified_policy']} | "
            f"{row['mean_utility']:.3f} | {row['mean_regret']:.3f} | "
            f"{row['gain_vs_fixed']:.3f} | {row['regret_reduction_vs_fixed']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## A3. Bootstrap / Significance",
            "",
            "| Section | Setting | Metric | Mean | 95% CI | p-value |",
            "| --- | --- | --- | ---: | --- | ---: |",
        ]
    )
    for row in bootstrap_rows:
        lines.append(
            f"| {row['section']} | {row['setting']} | {row['metric']} | {row['mean']:.3f} | "
            f"[{row['ci_low']:.3f}, {row['ci_high']:.3f}] | {row['pvalue']:.4f} |"
        )

    lines.extend(
        [
            "",
            "## A4. Calibration Seed Sweep",
            "",
            "| Setting | K | Utility (mean±std) | Regret (mean±std) | Utility Gain | Regret Reduction |",
            "| --- | ---: | --- | --- | ---: | ---: |",
        ]
    )
    for row in seed_rows:
        lines.append(
            f"| {row['setting']} | {row['k']} | {row['mean_utility']:.3f} ± {row['std_utility']:.3f} | "
            f"{row['mean_regret']:.3f} ± {row['std_regret']:.3f} | "
            f"{row['utility_gain_vs_unified']:.3f} | {row['regret_reduction_vs_unified']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## A5. Selection Behavior at K=8/32",
            "",
            "| Setting | K | Env | freq(b0) | freq(b1) | Gain vs Unified | Regret Reduction | Oracle | Unified |",
            "| --- | ---: | --- | ---: | ---: | ---: | ---: | --- | --- |",
        ]
    )
    for row in selection_rows:
        lines.append(
            f"| {row['setting']} | {row['k']} | {row['environment']} | {row['freq_always_b0']:.3f} | "
            f"{row['freq_always_b1']:.3f} | {row['utility_gain_vs_best_unified']:.3f} | "
            f"{row['regret_reduction_vs_best_unified']:.3f} | {row['oracle_policy']} | {row['best_unified_policy']} |"
        )

    appendix_text = "\n".join(lines)
    appendix_text = appendix_text.replace("mean卤std", "mean±std")
    appendix_text = appendix_text.replace(" 卤 ", " ± ")
    appendix_text = appendix_text.replace("螖u", "Delta u")
    appendix_text = appendix_text.replace("卤", "±").replace("螖", "Δ") + "\n"
    _write_text(output_dir / "appendix_tables.md", appendix_text)

    print("appendix table build complete")
    print(f"- output_dir: {output_dir}")
    print(f"- markdown: {output_dir / 'appendix_tables.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
