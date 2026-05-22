"""Regenerate the paper target-taxonomy figure with the T11 overlay.

This is a narrow Phase-B3 script for the 2026-04-24 experiment plan. It keeps
the original T1-T8 points unchanged and overlays T11 as a broad-benchmark-
derived, 256-example validation point.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "figures" / "paper_structure_aware_sequential_v2_2026-04-13"
MIRROR_DIR = ROOT / "research" / "local_validation" / "2026-04-24_t11_calib_sweep"

COLORS = {
    "dark": "#0F172A",
    "slate": "#475569",
    "silver": "#94A3B8",
    "blue": "#2563EB",
    "sky": "#0EA5E9",
    "emerald": "#059669",
    "red": "#DC2626",
}

plt.rcParams.update(
    {
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "font.size": 9,
        "axes.titlesize": 11,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": "#E2E8F0",
        "grid.linewidth": 0.6,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
    }
)


TAXONOMY = [
    dict(env="T1", oracle_b0=0.891, u0=-0.1447, u1=-0.2016, label="b0_fallback"),
    dict(env="T2", oracle_b0=0.965, u0=0.0599, u1=-0.0248, label="b0_fallback"),
    dict(env="T4", oracle_b0=0.602, u0=-0.1048, u1=0.0137, label="b1_capture"),
    dict(env="T5", oracle_b0=0.891, u0=-0.1447, u1=-0.2016, label="b0_fallback"),
    dict(env="T6", oracle_b0=0.957, u0=-0.0639, u1=-0.1190, label="b0_fallback"),
    dict(env="T7", oracle_b0=0.852, u0=-0.1626, u1=-0.1870, label="b0_fallback"),
    dict(env="T8", oracle_b0=0.851, u0=-0.1075, u1=-0.1650, label="b0_fallback"),
]
for item in TAXONOMY:
    item["du"] = item["u1"] - item["u0"]

# T11 = Phi-4-mini / BBH-4 structured target, n=256.
T11 = dict(
    env="T11",
    oracle_b0=0.03125,
    u0=-0.10148046875,
    u1=0.11281640625,
    label="b1_capture_broad_overlay",
)
T11["du"] = T11["u1"] - T11["u0"]

CEIL = 0.904


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    MIRROR_DIR.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(6.2, 4.4))

    ax.axvspan(CEIL, 1.01, color=COLORS["red"], alpha=0.06, zorder=0)
    ax.axvspan(
        0.00,
        CEIL,
        ymin=0.5,
        ymax=1.0,
        color=COLORS["emerald"],
        alpha=0.06,
        zorder=0,
    )
    ax.axvspan(
        0.00,
        CEIL,
        ymin=0.0,
        ymax=0.5,
        color=COLORS["silver"],
        alpha=0.06,
        zorder=0,
    )

    ax.axvline(
        CEIL,
        color=COLORS["blue"],
        lw=1.6,
        ls="--",
        zorder=1,
        label=f"Ceiling threshold = {CEIL}",
    )
    ax.axhline(0.0, color=COLORS["dark"], lw=0.9, alpha=0.35, zorder=1)

    label_xy = {
        "T1": (-0.033, +0.009),
        "T2": (+0.006, +0.004),
        "T4": (-0.050, +0.008),
        "T5": (-0.033, -0.013),
        "T6": (+0.006, +0.004),
        "T7": (-0.050, +0.004),
        "T8": (-0.050, -0.012),
    }

    for item in TAXONOMY:
        is_cap = item["label"] == "b1_capture"
        color = COLORS["emerald"] if is_cap else COLORS["red"]
        marker = "*" if is_cap else "o"
        size = 220 if is_cap else 80
        ax.scatter(
            item["oracle_b0"],
            item["du"],
            c=color,
            marker=marker,
            s=size,
            zorder=5,
            edgecolors="white",
            linewidths=1.0,
        )
        dx, dy = label_xy.get(item["env"], (0.01, 0.006))
        ax.annotate(
            item["env"],
            xy=(item["oracle_b0"], item["du"]),
            xytext=(item["oracle_b0"] + dx, item["du"] + dy),
            fontsize=8.5,
            fontweight="bold",
            color=COLORS["emerald"] if is_cap else COLORS["dark"],
        )

    ax.scatter(
        T11["oracle_b0"],
        T11["du"],
        c=COLORS["sky"],
        marker="D",
        s=135,
        zorder=6,
        edgecolors="white",
        linewidths=1.1,
    )
    ax.annotate(
        "T11\n(BBH-4, n=256)",
        xy=(T11["oracle_b0"], T11["du"]),
        xytext=(T11["oracle_b0"] + 0.045, T11["du"] + 0.010),
        fontsize=8.2,
        fontweight="bold",
        color=COLORS["blue"],
        arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=0.9),
    )

    ax.set_xlabel("alpha(b0) screening score")
    ax.set_ylabel("Delta u = u(b1) - u(b0)")
    ax.set_title("Target Environment Taxonomy\nmain T1-T8 points plus T11 broad-benchmark overlay")
    ax.set_xlim(0.00, 1.01)
    ax.set_ylim(-0.13, 0.255)
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))

    ax.text(
        0.955,
        0.225,
        "Ceiling\nregime",
        ha="center",
        fontsize=7.5,
        color=COLORS["red"],
        style="italic",
        alpha=0.85,
    )
    ax.text(
        0.43,
        0.225,
        "b1-capture\nzone",
        ha="center",
        fontsize=7.5,
        color=COLORS["emerald"],
        style="italic",
        alpha=0.85,
    )
    ax.text(
        0.43,
        -0.095,
        "floor regime\n(both low)",
        ha="center",
        fontsize=7.5,
        color=COLORS["silver"],
        style="italic",
    )

    legend_elems = [
        Line2D(
            [0],
            [0],
            marker="*",
            color="w",
            markerfacecolor=COLORS["emerald"],
            markersize=13,
            label="main b1-capture (T4)",
        ),
        Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            markerfacecolor=COLORS["red"],
            markersize=8,
            label="main b0-fallback",
        ),
        Line2D(
            [0],
            [0],
            marker="D",
            color="w",
            markerfacecolor=COLORS["sky"],
            markersize=8,
            label="T11 overlay",
        ),
        Line2D(
            [0],
            [0],
            color=COLORS["blue"],
            lw=1.6,
            ls="--",
            label=f"ceiling threshold = {CEIL}",
        ),
    ]
    ax.legend(handles=legend_elems, loc="lower left", framealpha=0.95)

    fig.tight_layout()
    for out_dir in (OUT_DIR, MIRROR_DIR):
        fig.savefig(out_dir / "fig_target_taxonomy.pdf")
        fig.savefig(out_dir / "fig_target_taxonomy.png")
    plt.close(fig)
    print(f"saved {OUT_DIR / 'fig_target_taxonomy.pdf'}")
    print(f"saved {MIRROR_DIR / 'fig_target_taxonomy.pdf'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
