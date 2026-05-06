from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _parse_args() -> argparse.Namespace:
    repo_root = _repo_root()
    parser = argparse.ArgumentParser(
        description=(
            "Compute paper-grade statistical significance summaries for the finalized "
            "source composition, mixture penalty, and few-shot calibration results."
        )
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=repo_root / "research" / "local_validation" / "paper_stats_2026-03-30",
    )
    parser.add_argument(
        "--source-composition-summary",
        type=Path,
        default=repo_root
        / "research"
        / "local_validation"
        / "source_composition_formal_2026-03-30"
        / "source_composition_summary.json",
    )
    parser.add_argument(
        "--holdout-summary",
        type=Path,
        default=repo_root
        / "research"
        / "router_baselines"
        / "2026-03-26_source_target_s2only_qwen_l256_t4_t6_t7_holdout"
        / "source_target_summary.json",
    )
    parser.add_argument(
        "--mixed-summary",
        type=Path,
        default=repo_root
        / "research"
        / "router_baselines"
        / "2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware"
        / "source_target_summary.json",
    )
    parser.add_argument(
        "--holdout-calibration-summary",
        type=Path,
        default=repo_root
        / "research"
        / "local_validation"
        / "paper_bundle_t4_t6_t7_2026-03-30"
        / "pool2"
        / "target_calibration_summary.json",
    )
    parser.add_argument(
        "--mixed-calibration-summary",
        type=Path,
        default=repo_root
        / "research"
        / "local_validation"
        / "paper_bundle_mixed_targets_2026-03-30"
        / "pool2"
        / "target_calibration_summary.json",
    )
    parser.add_argument("--bootstrap-samples", type=int, default=10000)
    parser.add_argument("--permutation-samples", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=20260330)
    return parser.parse_args()


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            raw = line.strip()
            if raw:
                rows.append(json.loads(raw))
    return rows


def _policy_sort_key(item: tuple[str, dict[str, Any]]) -> tuple[float, float, float, str]:
    policy, metrics = item
    return (
        -float(metrics["mean_utility"]),
        float(metrics["mean_regret"]),
        -float(metrics.get("oracle_match_rate", 0.0)),
        policy,
    )


def _bootstrap_mean_ci(values: np.ndarray, n_boot: int, rng: np.random.Generator) -> dict[str, float]:
    if values.size == 0:
        return {"mean": 0.0, "ci_low": 0.0, "ci_high": 0.0}
    if values.size == 1:
        value = float(values[0])
        return {"mean": value, "ci_low": value, "ci_high": value}
    indices = rng.integers(0, values.size, size=(n_boot, values.size))
    means = values[indices].mean(axis=1)
    return {
        "mean": float(values.mean()),
        "ci_low": float(np.quantile(means, 0.025)),
        "ci_high": float(np.quantile(means, 0.975)),
    }


def _paired_sign_flip_pvalue(
    deltas: np.ndarray,
    n_perm: int,
    rng: np.random.Generator,
) -> float:
    if deltas.size == 0:
        return 1.0
    observed = abs(float(deltas.mean()))
    if observed == 0.0:
        return 1.0
    signs = rng.choice(np.array([-1.0, 1.0]), size=(n_perm, deltas.size))
    sampled = np.abs((signs * deltas).mean(axis=1))
    pvalue = (float((sampled >= observed).sum()) + 1.0) / (n_perm + 1.0)
    return pvalue


def _prediction_rows_by_policy_key(path: Path) -> dict[str, dict[tuple[str, str], dict[str, Any]]]:
    rows_by_policy: dict[str, dict[tuple[str, str], dict[str, Any]]] = {}
    for row in _read_jsonl(path):
        policy = str(row["policy"])
        key = (str(row["environment"]), str(row["example_id"]))
        rows_by_policy.setdefault(policy, {})[key] = row
    return rows_by_policy


def _selected_policy_stats(
    predictions_path: Path,
    selected_policy: str,
) -> dict[str, Any]:
    rows_by_policy = _prediction_rows_by_policy_key(predictions_path)
    selected_rows = list(rows_by_policy[selected_policy].values())
    utility = np.array([float(row["utility"]) for row in selected_rows], dtype=float)
    regret = np.array([float(row["regret"]) for row in selected_rows], dtype=float)
    return {
        "policy": selected_policy,
        "rows": selected_rows,
        "utility": utility,
        "regret": regret,
    }


def _compare_selected_settings(
    lhs_predictions_path: Path,
    lhs_policy: str,
    rhs_predictions_path: Path,
    rhs_policy: str,
    n_boot: int,
    n_perm: int,
    rng: np.random.Generator,
) -> dict[str, Any]:
    lhs_map = _prediction_rows_by_policy_key(lhs_predictions_path)[lhs_policy]
    rhs_map = _prediction_rows_by_policy_key(rhs_predictions_path)[rhs_policy]
    common_keys = sorted(set(lhs_map).intersection(rhs_map))
    lhs_utility = np.array([float(lhs_map[key]["utility"]) for key in common_keys], dtype=float)
    rhs_utility = np.array([float(rhs_map[key]["utility"]) for key in common_keys], dtype=float)
    lhs_regret = np.array([float(lhs_map[key]["regret"]) for key in common_keys], dtype=float)
    rhs_regret = np.array([float(rhs_map[key]["regret"]) for key in common_keys], dtype=float)
    utility_delta = lhs_utility - rhs_utility
    regret_reduction = rhs_regret - lhs_regret
    return {
        "count": len(common_keys),
        "utility_delta": _bootstrap_mean_ci(utility_delta, n_boot, rng),
        "utility_pvalue": _paired_sign_flip_pvalue(utility_delta, n_perm, rng),
        "regret_reduction": _bootstrap_mean_ci(regret_reduction, n_boot, rng),
        "regret_pvalue": _paired_sign_flip_pvalue(regret_reduction, n_perm, rng),
    }


def _analyze_source_composition(
    summary_path: Path,
    n_boot: int,
    n_perm: int,
    rng: np.random.Generator,
) -> dict[str, Any]:
    summary = _read_json(summary_path)
    grouped = summary["grouped_by_target_signature"]
    result: dict[str, Any] = {"target_signatures": {}}
    for target_signature, settings in grouped.items():
        signature_result: dict[str, Any] = {"settings": {}, "comparisons": {}}
        indexed_settings: dict[str, dict[str, Any]] = {}
        for setting in settings:
            summary_file = Path(setting["summary_path"])
            predictions_path = summary_file.with_name("source_target_predictions.jsonl")
            selected = _selected_policy_stats(predictions_path, str(setting["best_unified_policy"]))
            setting_result = {
                "policy": selected["policy"],
                "count": len(selected["rows"]),
                "utility": _bootstrap_mean_ci(selected["utility"], n_boot, rng),
                "regret": _bootstrap_mean_ci(selected["regret"], n_boot, rng),
            }
            signature_result["settings"][setting["source_label"]] = setting_result
            indexed_settings[setting["source_label"]] = {
                "predictions_path": predictions_path,
                "policy": str(setting["best_unified_policy"]),
            }

        if "S2-only" in indexed_settings and "S1-only" in indexed_settings:
            signature_result["comparisons"]["S2-only_vs_S1-only"] = _compare_selected_settings(
                indexed_settings["S2-only"]["predictions_path"],
                indexed_settings["S2-only"]["policy"],
                indexed_settings["S1-only"]["predictions_path"],
                indexed_settings["S1-only"]["policy"],
                n_boot,
                n_perm,
                rng,
            )
        if "S2-only" in indexed_settings and "S1+S2" in indexed_settings:
            signature_result["comparisons"]["S2-only_vs_S1+S2"] = _compare_selected_settings(
                indexed_settings["S2-only"]["predictions_path"],
                indexed_settings["S2-only"]["policy"],
                indexed_settings["S1+S2"]["predictions_path"],
                indexed_settings["S1+S2"]["policy"],
                n_boot,
                n_perm,
                rng,
            )

        result["target_signatures"][target_signature] = signature_result
    return result


def _best_policy_from_summary_section(section: dict[str, dict[str, Any]]) -> tuple[str, dict[str, Any]]:
    return sorted(section.items(), key=_policy_sort_key)[0]


def _collect_policy_rows(
    rows_by_policy: dict[str, dict[tuple[str, str], dict[str, Any]]],
    policy_by_environment: dict[str, str],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for environment, policy in policy_by_environment.items():
        policy_rows = rows_by_policy[policy]
        rows.extend(
            row for (env_name, _example_id), row in policy_rows.items() if env_name == environment
        )
    return rows


def _metric_array(rows: list[dict[str, Any]], key: str) -> np.ndarray:
    return np.array([float(row[key]) for row in rows], dtype=float)


def _analyze_mixture_penalty(
    summary_path: Path,
    label: str,
    n_boot: int,
    n_perm: int,
    rng: np.random.Generator,
) -> dict[str, Any]:
    summary = _read_json(summary_path)
    predictions_path = summary_path.with_name("source_target_predictions.jsonl")
    rows_by_policy = _prediction_rows_by_policy_key(predictions_path)

    best_unified_policy, best_unified_metrics = _best_policy_from_summary_section(summary["overall"])
    per_environment_best: dict[str, str] = {}
    for environment, policy_section in summary["per_environment"].items():
        best_policy, _ = _best_policy_from_summary_section(policy_section)
        per_environment_best[environment] = best_policy

    unified_rows = list(rows_by_policy[best_unified_policy].values())
    oracle_rows = _collect_policy_rows(rows_by_policy, per_environment_best)

    unified_utility = _metric_array(unified_rows, "utility")
    unified_regret = _metric_array(unified_rows, "regret")
    oracle_utility = _metric_array(oracle_rows, "utility")
    oracle_regret = _metric_array(oracle_rows, "regret")

    unified_index = {
        (str(row["environment"]), str(row["example_id"])): row for row in unified_rows
    }
    oracle_index = {
        (str(row["environment"]), str(row["example_id"])): row for row in oracle_rows
    }
    common_keys = sorted(set(unified_index).intersection(oracle_index))
    utility_gap = np.array(
        [
            float(oracle_index[key]["utility"]) - float(unified_index[key]["utility"])
            for key in common_keys
        ],
        dtype=float,
    )
    regret_gap = np.array(
        [
            float(unified_index[key]["regret"]) - float(oracle_index[key]["regret"])
            for key in common_keys
        ],
        dtype=float,
    )

    return {
        "label": label,
        "best_unified_policy": best_unified_policy,
        "per_environment_oracle_policy": per_environment_best,
        "count": len(common_keys),
        "unified": {
            "utility": _bootstrap_mean_ci(unified_utility, n_boot, rng),
            "regret": _bootstrap_mean_ci(unified_regret, n_boot, rng),
            "reported_metrics": {
                "mean_utility": float(best_unified_metrics["mean_utility"]),
                "mean_regret": float(best_unified_metrics["mean_regret"]),
            },
        },
        "oracle_split": {
            "utility": _bootstrap_mean_ci(oracle_utility, n_boot, rng),
            "regret": _bootstrap_mean_ci(oracle_regret, n_boot, rng),
        },
        "utility_gap": {
            **_bootstrap_mean_ci(utility_gap, n_boot, rng),
            "pvalue": _paired_sign_flip_pvalue(utility_gap, n_perm, rng),
        },
        "regret_gap": {
            **_bootstrap_mean_ci(regret_gap, n_boot, rng),
            "pvalue": _paired_sign_flip_pvalue(regret_gap, n_perm, rng),
        },
    }


def _analyze_calibration_significance(
    summary_path: Path,
    label: str,
    n_boot: int,
    n_perm: int,
    rng: np.random.Generator,
) -> dict[str, Any]:
    summary = _read_json(summary_path)
    best_unified = summary["best_unified_policy"]
    result: dict[str, Any] = {
        "label": label,
        "best_unified_policy": best_unified["policy"],
        "best_unified_mean_utility": float(best_unified["mean_utility"]),
        "best_unified_mean_regret": float(best_unified["mean_regret"]),
        "ks": {},
    }
    for k, k_result in sorted(summary["calibration_results"].items(), key=lambda item: int(item[0])):
        seed_details = k_result["seed_details"]
        utility_values = np.array([float(item["mean_utility"]) for item in seed_details], dtype=float)
        regret_values = np.array([float(item["mean_regret"]) for item in seed_details], dtype=float)
        utility_gain = utility_values - float(best_unified["mean_utility"])
        regret_reduction = float(best_unified["mean_regret"]) - regret_values
        result["ks"][k] = {
            "num_seeds": len(seed_details),
            "mean_utility": _bootstrap_mean_ci(utility_values, n_boot, rng),
            "mean_regret": _bootstrap_mean_ci(regret_values, n_boot, rng),
            "utility_gain_vs_unified": {
                **_bootstrap_mean_ci(utility_gain, n_boot, rng),
                "pvalue": _paired_sign_flip_pvalue(utility_gain, n_perm, rng),
            },
            "regret_reduction_vs_unified": {
                **_bootstrap_mean_ci(regret_reduction, n_boot, rng),
                "pvalue": _paired_sign_flip_pvalue(regret_reduction, n_perm, rng),
            },
        }
    return result


def _write_markdown_report(path: Path, summary: dict[str, Any]) -> None:
    lines: list[str] = [
        "# Paper-Grade Statistical Significance Summary",
        "",
        "## Source Composition",
        "",
    ]
    for target_signature, block in summary["source_composition"]["target_signatures"].items():
        lines.extend(
            [
                f"### {target_signature}",
                "",
                "| Setting | Policy | Utility Mean | 95% CI | Regret Mean | 95% CI |",
                "| --- | --- | ---: | --- | ---: | --- |",
            ]
        )
        for label, setting in block["settings"].items():
            lines.append(
                f"| {label} | {setting['policy']} | "
                f"{setting['utility']['mean']:.3f} | "
                f"[{setting['utility']['ci_low']:.3f}, {setting['utility']['ci_high']:.3f}] | "
                f"{setting['regret']['mean']:.3f} | "
                f"[{setting['regret']['ci_low']:.3f}, {setting['regret']['ci_high']:.3f}] |"
            )
        lines.append("")
        if block["comparisons"]:
            lines.extend(
                [
                    "| Comparison | Utility Delta | 95% CI | p-value | Regret Reduction | 95% CI | p-value |",
                    "| --- | ---: | --- | ---: | ---: | --- | ---: |",
                ]
            )
            for name, comp in block["comparisons"].items():
                lines.append(
                    f"| {name} | "
                    f"{comp['utility_delta']['mean']:.3f} | "
                    f"[{comp['utility_delta']['ci_low']:.3f}, {comp['utility_delta']['ci_high']:.3f}] | "
                    f"{comp['utility_pvalue']:.4f} | "
                    f"{comp['regret_reduction']['mean']:.3f} | "
                    f"[{comp['regret_reduction']['ci_low']:.3f}, {comp['regret_reduction']['ci_high']:.3f}] | "
                    f"{comp['regret_pvalue']:.4f} |"
                )
            lines.append("")

    lines.extend(["## Mixture Penalty", ""])
    for label, block in summary["mixture_penalty"].items():
        lines.extend(
            [
                f"### {label}",
                "",
                f"- Best unified policy: `{block['best_unified_policy']}`",
                "",
                "| Metric | Unified Mean | 95% CI | Oracle Split Mean | 95% CI | Gap Mean | 95% CI | p-value |",
                "| --- | ---: | --- | ---: | --- | ---: | --- | ---: |",
                (
                    f"| Utility | {block['unified']['utility']['mean']:.3f} | "
                    f"[{block['unified']['utility']['ci_low']:.3f}, {block['unified']['utility']['ci_high']:.3f}] | "
                    f"{block['oracle_split']['utility']['mean']:.3f} | "
                    f"[{block['oracle_split']['utility']['ci_low']:.3f}, {block['oracle_split']['utility']['ci_high']:.3f}] | "
                    f"{block['utility_gap']['mean']:.3f} | "
                    f"[{block['utility_gap']['ci_low']:.3f}, {block['utility_gap']['ci_high']:.3f}] | "
                    f"{block['utility_gap']['pvalue']:.4f} |"
                ),
                (
                    f"| Regret | {block['unified']['regret']['mean']:.3f} | "
                    f"[{block['unified']['regret']['ci_low']:.3f}, {block['unified']['regret']['ci_high']:.3f}] | "
                    f"{block['oracle_split']['regret']['mean']:.3f} | "
                    f"[{block['oracle_split']['regret']['ci_low']:.3f}, {block['oracle_split']['regret']['ci_high']:.3f}] | "
                    f"{block['regret_gap']['mean']:.3f} | "
                    f"[{block['regret_gap']['ci_low']:.3f}, {block['regret_gap']['ci_high']:.3f}] | "
                    f"{block['regret_gap']['pvalue']:.4f} |"
                ),
                "",
            ]
        )

    lines.extend(["## Few-Shot Target Calibration", ""])
    for label, block in summary["calibration"].items():
        lines.extend(
            [
                f"### {label}",
                "",
                f"- Best unified policy: `{block['best_unified_policy']}`",
                "",
                "| K | Utility Mean | 95% CI | Utility Gain | 95% CI | p-value | Regret Mean | 95% CI | Regret Reduction | 95% CI | p-value |",
                "| ---: | ---: | --- | ---: | --- | ---: | ---: | --- | ---: | --- | ---: |",
            ]
        )
        for k, entry in sorted(block["ks"].items(), key=lambda item: int(item[0])):
            lines.append(
                f"| {k} | "
                f"{entry['mean_utility']['mean']:.3f} | "
                f"[{entry['mean_utility']['ci_low']:.3f}, {entry['mean_utility']['ci_high']:.3f}] | "
                f"{entry['utility_gain_vs_unified']['mean']:.3f} | "
                f"[{entry['utility_gain_vs_unified']['ci_low']:.3f}, {entry['utility_gain_vs_unified']['ci_high']:.3f}] | "
                f"{entry['utility_gain_vs_unified']['pvalue']:.4f} | "
                f"{entry['mean_regret']['mean']:.3f} | "
                f"[{entry['mean_regret']['ci_low']:.3f}, {entry['mean_regret']['ci_high']:.3f}] | "
                f"{entry['regret_reduction_vs_unified']['mean']:.3f} | "
                f"[{entry['regret_reduction_vs_unified']['ci_low']:.3f}, {entry['regret_reduction_vs_unified']['ci_high']:.3f}] | "
                f"{entry['regret_reduction_vs_unified']['pvalue']:.4f} |"
            )
        lines.append("")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = _parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(args.seed)

    summary = {
        "source_composition": _analyze_source_composition(
            args.source_composition_summary.resolve(),
            args.bootstrap_samples,
            args.permutation_samples,
            rng,
        ),
        "mixture_penalty": {
            "holdout": _analyze_mixture_penalty(
                args.holdout_summary.resolve(),
                "holdout",
                args.bootstrap_samples,
                args.permutation_samples,
                rng,
            ),
            "mixed": _analyze_mixture_penalty(
                args.mixed_summary.resolve(),
                "mixed",
                args.bootstrap_samples,
                args.permutation_samples,
                rng,
            ),
        },
        "calibration": {
            "holdout_pool2": _analyze_calibration_significance(
                args.holdout_calibration_summary.resolve(),
                "holdout_pool2",
                args.bootstrap_samples,
                args.permutation_samples,
                rng,
            ),
            "mixed_pool2": _analyze_calibration_significance(
                args.mixed_calibration_summary.resolve(),
                "mixed_pool2",
                args.bootstrap_samples,
                args.permutation_samples,
                rng,
            ),
        },
    }

    json_path = output_dir / "paper_significance_summary.json"
    md_path = output_dir / "paper_significance_report.md"
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    _write_markdown_report(md_path, summary)

    print("paper significance analysis complete")
    print(f"- output_dir: {output_dir}")
    print(f"- summary: {json_path}")
    print(f"- report: {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
