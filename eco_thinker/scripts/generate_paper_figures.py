from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


REPO_ROOT = _repo_root()
sys.path.insert(0, str(REPO_ROOT / "figures"))
from paper_plot_style import get_colors, save_fig, set_publication_style  # noqa: E402


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate paper-grade figures for the finalized shift-robust test-time compute story."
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
        "--taxonomy-summary",
        type=Path,
        default=REPO_ROOT
        / "research"
        / "local_validation"
        / "taxonomy_2026-03-30_balanced256"
        / "target_taxonomy_summary.json",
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
        "--output-dir",
        type=Path,
        default=REPO_ROOT / "figures" / "paper_2026-03-30_balanced256_v2",
    )
    return parser.parse_args()


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _env_budget_paths() -> dict[str, Path]:
    return {
        "T1": REPO_ROOT
        / "research"
        / "local_validation"
        / "merged_labels_2026-03-30"
        / "t1_qwen25_7b_l256.labels.summary.json",
        "T2": REPO_ROOT
        / "research"
        / "local_validation"
        / "merged_labels_2026-03-30"
        / "t2_qwen25_7b_l256.labels.summary.json",
        "T4": REPO_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf"
        / "remote_pilot_t4_qwen25_3b_instruct_vote_l256hf.labels.summary.json",
        "T5": REPO_ROOT
        / "research"
        / "local_validation"
        / "merged_labels_2026-03-30"
        / "t5_qwen25_7b_l256.labels.summary.json",
        "T6": REPO_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256"
        / "remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.summary.json",
        "T7": REPO_ROOT
        / "research"
        / "local_validation"
        / "merged_labels_2026-03-30"
        / "t7_mistral_7b_l256.labels.summary.json",
    }


def _load_budget_profiles() -> dict[str, dict[str, float]]:
    profiles: dict[str, dict[str, float]] = {}
    for env, path in _env_budget_paths().items():
        summary = _read_json(path)
        profiles[env] = {
            "b0": float(summary["oracle_budget_rate"]["b0"]),
            "b1": float(summary["oracle_budget_rate"]["b1"]),
            "b2": float(summary["oracle_budget_rate"]["b2"]),
            "delta_b1_b0_utility": float(summary["utility_mean_by_budget"]["b1"])
            - float(summary["utility_mean_by_budget"]["b0"]),
        }
    return profiles


def _plot_source_composition(stats_summary: dict[str, Any], output_dir: Path) -> list[Path]:
    colors = get_colors()
    data = stats_summary["source_composition"]["target_signatures"]
    setting_order = ["S1-only", "S1+S2", "S2-only"]
    signature_order = ["T1+T2+T4+T5", "T4"]

    fig, axes = plt.subplots(2, 2, figsize=(10, 6.6), sharex="col")
    metric_specs = [("utility", "Mean Utility"), ("regret", "Mean Regret")]

    for row_idx, signature in enumerate(signature_order):
        block = data[signature]
        for col_idx, (metric_key, ylabel) in enumerate(metric_specs):
            ax = axes[row_idx, col_idx]
            xs = np.arange(len(setting_order))
            means = [block["settings"][name][metric_key]["mean"] for name in setting_order]
            lows = [block["settings"][name][metric_key]["ci_low"] for name in setting_order]
            highs = [block["settings"][name][metric_key]["ci_high"] for name in setting_order]
            yerr = np.array(
                [
                    np.array(means) - np.array(lows),
                    np.array(highs) - np.array(means),
                ]
            )
            bar_colors = [colors["neutral"], colors["unified"], colors["oracle"]]
            ax.bar(xs, means, color=bar_colors, width=0.62, yerr=yerr, capsize=3)
            ax.set_ylabel(ylabel)
            ax.set_title(signature)
            ax.set_xticks(xs, setting_order, rotation=0)
            if metric_key == "regret":
                ax.invert_yaxis()
                ax.set_ylabel("Mean Regret (lower is better)")
            for x, mean in zip(xs, means):
                ax.text(x, mean, f"{mean:.3f}", ha="center", va="bottom" if metric_key == "utility" else "top")

    fig.suptitle("Source Composition Matters for Transfer", y=1.02, fontsize=12)
    pdf_path, _ = save_fig(fig, output_dir, "fig_source_composition")
    plt.close(fig)
    return [pdf_path]


def _plot_target_taxonomy(
    taxonomy_summary: dict[str, Any],
    budget_profiles: dict[str, dict[str, float]],
    output_dir: Path,
) -> list[Path]:
    colors = get_colors()
    envs = ["T1", "T2", "T4", "T5", "T6", "T7"]
    taxonomy_entries = taxonomy_summary.get("taxonomy", taxonomy_summary.get("environments", []))
    taxonomy_map = {entry["environment"]: entry for entry in taxonomy_entries}

    fig, axes = plt.subplots(2, 1, figsize=(10, 6.8), sharex=True, height_ratios=[2.2, 1.2])

    x = np.arange(len(envs))
    b0 = np.array([budget_profiles[env]["b0"] for env in envs])
    b1 = np.array([budget_profiles[env]["b1"] for env in envs])
    b2 = np.array([budget_profiles[env]["b2"] for env in envs])
    axes[0].bar(x, b0, label="oracle b0", color=colors["b0"])
    axes[0].bar(x, b1, bottom=b0, label="oracle b1", color=colors["b1"])
    axes[0].bar(x, b2, bottom=b0 + b1, label="oracle b2", color=colors["b2"])
    axes[0].set_ylabel("Oracle Budget Rate")
    axes[0].set_ylim(0.0, 1.18)
    axes[0].legend(
        frameon=False,
        ncol=3,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.11),
    )
    for idx, env in enumerate(envs):
        target_type = taxonomy_map[env].get("pool2_label", taxonomy_map[env].get("target_type", ""))
        axes[0].text(idx, 1.085, target_type.replace("_", "-"), ha="center", va="bottom", fontsize=8)

    delta = np.array([budget_profiles[env]["delta_b1_b0_utility"] for env in envs])
    bar_colors = [colors["b1"] if value > 0 else colors["b0"] for value in delta]
    axes[1].axhline(0.0, color="black", linewidth=0.9)
    axes[1].bar(x, delta, color=bar_colors, width=0.62)
    axes[1].set_ylabel(r"$\Delta u = u(b1) - u(b0)$")
    axes[1].set_xticks(x, envs)
    for idx, value in enumerate(delta):
        va = "bottom" if value >= 0 else "top"
        axes[1].text(idx, value, f"{value:.3f}", ha="center", va=va, fontsize=8)

    fig.suptitle("Target Taxonomy: Only T4 Is a Stable b1-Capture Target", y=0.99, fontsize=12)
    pdf_path, _ = save_fig(fig, output_dir, "fig_target_taxonomy")
    plt.close(fig)
    return [pdf_path]


def _plot_mixture_penalty(stats_summary: dict[str, Any], output_dir: Path) -> list[Path]:
    colors = get_colors()
    blocks = stats_summary["mixture_penalty"]
    labels = ["holdout", "mixed"]
    display = {"holdout": "S2 -> T4+T6+T7", "mixed": "S1+S2 -> T1+T2+T4+T5+T6"}

    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.9))
    metric_keys = [("utility", "Mean Utility"), ("regret", "Mean Regret")]
    width = 0.32
    x = np.arange(len(labels))
    for ax, (metric_key, ylabel) in zip(axes, metric_keys):
        unified_means = [blocks[label]["unified"][metric_key]["mean"] for label in labels]
        unified_low = [blocks[label]["unified"][metric_key]["ci_low"] for label in labels]
        unified_high = [blocks[label]["unified"][metric_key]["ci_high"] for label in labels]
        oracle_means = [blocks[label]["oracle_split"][metric_key]["mean"] for label in labels]
        oracle_low = [blocks[label]["oracle_split"][metric_key]["ci_low"] for label in labels]
        oracle_high = [blocks[label]["oracle_split"][metric_key]["ci_high"] for label in labels]
        ax.bar(
            x - width / 2,
            unified_means,
            width=width,
            color=colors["unified"],
            label="best unified",
            yerr=np.array(
                [
                    np.array(unified_means) - np.array(unified_low),
                    np.array(unified_high) - np.array(unified_means),
                ]
            ),
            capsize=3,
        )
        ax.bar(
            x + width / 2,
            oracle_means,
            width=width,
            color=colors["oracle"],
            label="target-wise oracle split",
            yerr=np.array(
                [
                    np.array(oracle_means) - np.array(oracle_low),
                    np.array(oracle_high) - np.array(oracle_means),
                ]
            ),
            capsize=3,
        )
        ax.set_xticks(x, [display[label] for label in labels], rotation=10, ha="right")
        ax.set_ylabel(ylabel if metric_key == "utility" else "Mean Regret (lower is better)")
        if metric_key == "regret":
            ax.invert_yaxis()
        for idx, label in enumerate(labels):
            gap = blocks[label][f"{metric_key}_gap"]["mean"]
            ax.text(idx, max(unified_means[idx], oracle_means[idx]) if metric_key == "utility" else min(unified_means[idx], oracle_means[idx]), f"gap={gap:.3f}", ha="center", fontsize=8)
    axes[0].legend(frameon=False, loc="best")
    fig.suptitle("Unified Policies Pay a Measurable Mixture Penalty", y=1.03, fontsize=12)
    pdf_path, _ = save_fig(fig, output_dir, "fig_mixture_penalty")
    plt.close(fig)
    return [pdf_path]


def _plot_kshot_sweep(stats_summary: dict[str, Any], output_dir: Path) -> list[Path]:
    colors = get_colors()
    cal = stats_summary["calibration"]
    display = {
        "holdout_pool2": "Holdout: S2 -> T4+T6+T7",
        "mixed_pool2": "Mixed: S1+S2 -> T1+T2+T4+T5+T6",
    }
    fig, axes = plt.subplots(2, 2, figsize=(10.5, 6.2), sharex="col")
    for row_idx, key in enumerate(["holdout_pool2", "mixed_pool2"]):
        block = cal[key]
        ks = np.array(sorted(int(k) for k in block["ks"].keys()))
        util_means = np.array([block["ks"][str(k)]["mean_utility"]["mean"] for k in ks])
        util_low = np.array([block["ks"][str(k)]["mean_utility"]["ci_low"] for k in ks])
        util_high = np.array([block["ks"][str(k)]["mean_utility"]["ci_high"] for k in ks])
        reg_means = np.array([block["ks"][str(k)]["mean_regret"]["mean"] for k in ks])
        reg_low = np.array([block["ks"][str(k)]["mean_regret"]["ci_low"] for k in ks])
        reg_high = np.array([block["ks"][str(k)]["mean_regret"]["ci_high"] for k in ks])

        ax_u = axes[row_idx, 0]
        ax_r = axes[row_idx, 1]

        ax_u.plot(ks, util_means, color=colors["utility"], marker="o", label="pool2 calibration")
        ax_u.fill_between(ks, util_low, util_high, color=colors["utility"], alpha=0.18)
        ax_u.axhline(block["best_unified_mean_utility"], color=colors["unified"], linestyle="--", label="best unified")
        ax_u.set_ylabel("Mean Utility")
        ax_u.set_title(display[key])

        oracle_utility = util_means.max() if key == "holdout_pool2" else util_means.max()
        ax_u.text(ks[-1], util_means[-1], f"{util_means[-1]:.3f}", fontsize=8, ha="left", va="bottom")

        ax_r.plot(ks, reg_means, color=colors["regret"], marker="o", label="pool2 calibration")
        ax_r.fill_between(ks, reg_low, reg_high, color=colors["regret"], alpha=0.18)
        ax_r.axhline(block["best_unified_mean_regret"], color=colors["unified"], linestyle="--", label="best unified")
        ax_r.set_ylabel("Mean Regret (lower is better)")
        ax_r.invert_yaxis()

        if row_idx == 1:
            ax_u.set_xlabel("Calibration size k")
            ax_r.set_xlabel("Calibration size k")

    axes[0, 0].legend(frameon=False, loc="best")
    axes[0, 1].legend(frameon=False, loc="best")
    fig.suptitle("Tiny Calibration Beats Unified Transfer", y=1.02, fontsize=12)
    pdf_path, _ = save_fig(fig, output_dir, "fig_kshot_calibration_sweep")
    plt.close(fig)
    return [pdf_path]


def _plot_selection_behavior(
    holdout_selection: dict[str, Any],
    mixed_selection: dict[str, Any],
    output_dir: Path,
) -> list[Path]:
    colors = get_colors()
    holdout_envs = sorted(
        {env for block in holdout_selection["calibration_results"].values() for env in block["per_environment"].keys()}
    )
    mixed_envs = sorted(
        {env for block in mixed_selection["calibration_results"].values() for env in block["per_environment"].keys()}
    )
    configs = [
        ("holdout", "Holdout: S2 -> T4+T6+T7", holdout_selection, holdout_envs),
        ("mixed", "Mixed: T1+T2+T4+T5+T6", mixed_selection, mixed_envs),
    ]
    ks = ["8", "32"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.3), sharey=True)
    for ax, (_key, title, summary, env_order) in zip(axes, configs):
        x = np.arange(len(env_order))
        width = 0.32
        for offset_idx, k in enumerate(ks):
            freqs = summary["calibration_results"][k]["per_environment"]
            b0 = np.array([freqs[env]["selection_frequency"].get("always_b0", 0.0) for env in env_order])
            b1 = np.array([freqs[env]["selection_frequency"].get("always_b1", 0.0) for env in env_order])
            centers = x + (offset_idx - 0.5) * width
            hatch = None if k == "8" else "//"
            alpha = 0.92 if k == "8" else 0.68
            ax.bar(
                centers,
                b0,
                width=width,
                color=colors["b0"],
                alpha=alpha,
                hatch=hatch,
                edgecolor="white",
                linewidth=0.6,
            )
            ax.bar(
                centers,
                b1,
                width=width,
                bottom=b0,
                color=colors["b1"],
                alpha=alpha,
                hatch=hatch,
                edgecolor="white",
                linewidth=0.6,
            )
        ax.set_title(title)
        ax.set_xticks(x, env_order)
        ax.set_ylim(0.0, 1.05)
        ax.set_ylabel("Selection Frequency")

    legend_handles = [
        Patch(facecolor=colors["b0"], edgecolor="white", label="always_b0"),
        Patch(facecolor=colors["b1"], edgecolor="white", label="always_b1"),
        Patch(facecolor="#7f7f7f", edgecolor="white", label="k=8"),
        Patch(facecolor="#b0b0b0", edgecolor="white", hatch="//", label="k=32"),
    ]
    fig.legend(
        handles=legend_handles,
        frameon=False,
        ncol=4,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.93),
    )

    fig.suptitle("Selection Behavior Tracks Target Type", y=0.99, fontsize=12)
    pdf_path, _ = save_fig(fig, output_dir, "fig_selection_behavior")
    plt.close(fig)
    return [pdf_path]


def _write_latex_includes(output_dir: Path, figure_stems: list[str]) -> None:
    captions = {
        "fig_source_composition": (
            "Source composition matters for transfer. S2 is the only stable positive "
            "source; adding S1 does not improve over S2-only, while S1-only is worse."
        ),
        "fig_target_taxonomy": (
            "Target taxonomy under shift. Among the evaluated targets, only T4 is a "
            "stable b1-capture target; T1/T2/T5/T6/T7 remain on the conservative b0 side."
        ),
        "fig_mixture_penalty": (
            "Unified policies pay a measurable mixture penalty on heterogeneous targets. "
            "Target-wise oracle splitting consistently improves both utility and regret."
        ),
        "fig_kshot_calibration_sweep": (
            "Tiny target calibration beats unified transfer. A small calibration budget "
            "(k around 8) is already enough to recover most of the unified-transfer loss."
        ),
        "fig_selection_behavior": (
            "Selection behavior tracks target type. Calibration consistently flips only T4 "
            "toward b1, while the remaining targets stay on the conservative b0 side."
        ),
    }
    lines = []
    for stem in figure_stems:
        lines.extend(
            [
                f"% === {stem} ===",
                r"\begin{figure}[t]",
                r"    \centering",
                f"    \\includegraphics[width=0.95\\textwidth]{{figures/paper_2026-03-30/{stem}.pdf}}",
                f"    \\caption{{{captions[stem]}}}",
                f"    \\label{{fig:{stem.removeprefix('fig_')}}}",
                r"\end{figure}",
                "",
            ]
        )
    (output_dir / "latex_includes.tex").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    args = _parse_args()
    set_publication_style()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    stats_summary = _read_json(args.stats_summary.resolve())
    taxonomy_summary = _read_json(args.taxonomy_summary.resolve())
    holdout_selection = _read_json(args.holdout_selection_summary.resolve())
    mixed_selection = _read_json(args.mixed_selection_summary.resolve())
    budget_profiles = _load_budget_profiles()

    figure_paths: list[Path] = []
    figure_paths.extend(_plot_source_composition(stats_summary, output_dir))
    figure_paths.extend(_plot_target_taxonomy(taxonomy_summary, budget_profiles, output_dir))
    figure_paths.extend(_plot_mixture_penalty(stats_summary, output_dir))
    figure_paths.extend(_plot_kshot_sweep(stats_summary, output_dir))
    figure_paths.extend(_plot_selection_behavior(holdout_selection, mixed_selection, output_dir))

    stems = [path.stem for path in figure_paths]
    _write_latex_includes(output_dir, stems)

    print("paper figure generation complete")
    print(f"- output_dir: {output_dir}")
    for path in figure_paths:
        print(f"- figure: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
