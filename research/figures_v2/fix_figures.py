"""
Fix specific figures that have layout issues.
Run: /e/anaconda3/python.exe research/figures_v2/fix_figures.py
"""

import json, warnings
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as ticker
import numpy as np
from matplotlib.lines import Line2D

warnings.filterwarnings("ignore")

ROOT  = Path(__file__).resolve().parent.parent.parent
BENCH = ROOT / "research" / "benchmark_runs" / "2026-04-07_latest_models_plus_gemma"
OUT   = ROOT / "figures" / "paper_v2_2026-04-23"

P = dict(
    blue    = "#2563EB",
    emerald = "#059669",
    red     = "#DC2626",
    amber   = "#D97706",
    violet  = "#7C3AED",
    slate   = "#475569",
    silver  = "#94A3B8",
    sky     = "#38BDF8",
    dark    = "#1E293B",
)

plt.rcParams.update({
    "font.family"         : "DejaVu Sans",
    "font.size"           : 9.5,
    "axes.titlesize"      : 11,
    "axes.titleweight"    : "bold",
    "axes.labelsize"      : 9.5,
    "axes.labelcolor"     : P["dark"],
    "axes.edgecolor"      : "#CBD5E1",
    "axes.linewidth"      : 0.8,
    "axes.spines.top"     : False,
    "axes.spines.right"   : False,
    "axes.grid"           : True,
    "axes.grid.axis"      : "y",
    "grid.color"          : "#E2E8F0",
    "grid.linewidth"      : 0.7,
    "xtick.major.size"    : 3.5,
    "ytick.major.size"    : 3.5,
    "xtick.color"         : P["dark"],
    "ytick.color"         : P["dark"],
    "legend.framealpha"   : 0.92,
    "legend.edgecolor"    : "#CBD5E1",
    "legend.fancybox"     : False,
    "figure.facecolor"    : "white",
    "axes.facecolor"      : "white",
    "figure.dpi"          : 130,
    "savefig.dpi"         : 220,
    "savefig.bbox"        : "tight",
    "savefig.pad_inches"  : 0.08,
})

def save(fig, name):
    p = OUT / name
    fig.savefig(str(p) + ".pdf")
    fig.savefig(str(p) + ".png")
    plt.close(fig)
    print(f"  ok  {name}")

TAXONOMY = [
    dict(env="T1", oracle_b0=0.891, u0=-0.1447, u1=-0.2016, label="b0_fallback"),
    dict(env="T2", oracle_b0=0.965, u0= 0.0599, u1=-0.0248, label="b0_fallback"),
    dict(env="T4", oracle_b0=0.602, u0=-0.1048, u1= 0.0137, label="b1_capture"),
    dict(env="T5", oracle_b0=0.891, u0=-0.1447, u1=-0.2016, label="b0_fallback"),
    dict(env="T6", oracle_b0=0.957, u0=-0.0639, u1=-0.1190, label="b0_fallback"),
    dict(env="T7", oracle_b0=0.852, u0=-0.1626, u1=-0.1870, label="b0_fallback"),
    dict(env="T8", oracle_b0=0.851, u0=-0.1075, u1=-0.1650, label="b0_fallback"),
]
for e in TAXONOMY:
    e["du"] = e["u1"] - e["u0"]
CEIL = 0.904

KS     = [2,  4,     8,     16,    24,    32]
H_GAIN = [0.01765, 0.02396, 0.03596, 0.03811, 0.03869, 0.04207]
H_LO   = [0.01108, 0.01757, 0.03191, 0.03358, 0.03417, 0.03840]
H_HI   = [0.02399, 0.03015, 0.03951, 0.04195, 0.04265, 0.04530]
M_GAIN = [0.00021, 0.00838, 0.01623, 0.02134, 0.02215, 0.02734]
M_LO   = [-0.00427,0.00376, 0.01244, 0.01783, 0.01856, 0.02535]
M_HI   = [ 0.00482,0.01296, 0.01964, 0.02433, 0.02541, 0.02908]

with open(BENCH/"tables_target_labeled_fairness"/"extended_main_table.json") as f:
    BD = json.load(f)["cases"]
TASKS  = ["gsm8k","math500","strategyqa","commonsenseqa","bbh4"]
MODELS = ["qwen3_8b","phi4_mini","gemma3_4b"]


# ═══════════════════════════════════════════════════════════════════════════
# FIG 08 — Per-env Δu  (FIXED: no text overlap)
# ═══════════════════════════════════════════════════════════════════════════
print("Fix Fig 08 – Per-Env Δu")
fig, ax = plt.subplots(figsize=(7.2, 3.8))

envs = [e["env"] for e in TAXONOMY]
dus  = [e["du"]  for e in TAXONOMY]
caps = [e["label"] == "b1_capture" for e in TAXONOMY]
bar_cols = [P["emerald"] if c else P["red"] for c in caps]

ax.bar(envs, dus, color=bar_cols, zorder=3, edgecolor="white",
       linewidth=0, width=0.58)
ax.set_axisbelow(True)
ax.axhline(0, color=P["dark"], lw=1.0, alpha=0.5)

ymin, ymax = min(dus) * 1.45, max(dus) * 1.60

# Separate labels per environment to avoid overlap
label_offset = {
    "T1": (-0.008, "top"),
    "T2": (-0.008, "top"),
    "T4": (+0.006, "bottom"),
    "T5": (-0.008, "top"),
    "T6": (-0.008, "top"),
    "T7": (-0.008, "top"),
    "T8": (-0.008, "top"),
}
for env, du, c_flag, col in zip(envs, dus, caps, bar_cols):
    off, va = label_offset[env]
    ax.text(env, du + off, f"{du:+.3f}",
            ha="center", va=va, fontsize=9,
            color=col, fontweight="bold")

ax.set_ylabel("Δu = u(b1) − u(b0)  (↑ b1 preferred)")
ax.set_title("Budget Transfer Gain Δu per Target Environment\n"
             "(main protocol — T4 is the sole b1-capture environment)", pad=9)
ax.set_ylim(ymin, ymax)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))

p1 = mpatches.Patch(color=P["emerald"], label="b1-capture")
p2 = mpatches.Patch(color=P["red"],     label="b0-fallback")
ax.legend(handles=[p1, p2], loc="upper right", fontsize=9)
ax.grid(axis="y")
fig.tight_layout()
save(fig, "fig08_env_delta_u")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 09 — u(b0) vs u(b1)  (FIXED: annotation arrow, better colors)
# ═══════════════════════════════════════════════════════════════════════════
print("Fix Fig 09 – Policy Utilities")
fig, ax = plt.subplots(figsize=(7.0, 4.0))

envs_list = [e["env"] for e in TAXONOMY]
u0s = [e["u0"] for e in TAXONOMY]
u1s = [e["u1"] for e in TAXONOMY]
xs_e = np.arange(len(envs_list))
w = 0.37

ax.bar(xs_e - w/2, u0s, w, color=P["slate"], label="u(b0) — always_b0",
       zorder=3, edgecolor="white", linewidth=0)
ax.bar(xs_e + w/2, u1s, w, color=P["sky"],   label="u(b1) — always_b1",
       zorder=3, edgecolor="white", linewidth=0)
ax.set_axisbelow(True)
ax.axhline(0, color=P["dark"], lw=0.8, alpha=0.35)

# Add value labels only for T4 (the interesting env)
t4i = envs_list.index("T4")
for idx, (u0, u1) in enumerate(zip(u0s, u1s)):
    if idx == t4i:
        ax.text(idx - w/2, u0 - 0.006, f"{u0:.3f}", ha="center", va="top",
                fontsize=8, color=P["slate"], fontweight="bold")
        ax.text(idx + w/2, u1 + 0.005, f"{u1:.3f}", ha="center", va="bottom",
                fontsize=8.5, color=P["emerald"], fontweight="bold")

ax.set_xticks(xs_e)
ax.set_xticklabels(envs_list, fontsize=9.5)
ax.set_ylabel("Mean Utility")
ax.set_title("Policy Utilities per Target Environment\n"
             "T4 is the only env. where u(b1) > u(b0)  →  b1-capture", pad=9)
ax.legend(loc="lower left", fontsize=9)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))

# correct annotation: T4's u(b1) bar is at xs_e[t4i] + w/2
ax.annotate(
    "T4: b1-capture\nu(b1) = +0.014 > u(b0)",
    xy=(xs_e[t4i] + w/2, u1s[t4i]),
    xytext=(xs_e[t4i] + 2.2, 0.055),
    fontsize=8, color=P["emerald"], fontweight="bold",
    arrowprops=dict(arrowstyle="->", color=P["emerald"], lw=1.1,
                    connectionstyle="arc3,rad=-0.15"),
)
ax.grid(axis="y")
fig.tight_layout()
save(fig, "fig09_policy_utilities")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 10 — Calibration Convergence  (FIXED: single panel, marginal as inset)
# ═══════════════════════════════════════════════════════════════════════════
print("Fix Fig 10 – Calibration Convergence")
fig, ax = plt.subplots(figsize=(6.2, 4.0))

ks_a = np.array(KS)

def draw_curve(ax_, ks, g, lo, hi, color, label, marker):
    g, lo, hi = map(np.array, (g, lo, hi))
    ax_.fill_between(ks, lo, hi, color=color, alpha=0.13)
    ax_.plot(ks, g, f"{marker}-", color=color, lw=2.0, ms=7,
             markeredgecolor="white", markeredgewidth=1.0, label=label, zorder=5)
    ax_.errorbar(ks, g, yerr=[g-lo, hi-g], fmt="none",
                 ecolor=color, alpha=0.55, capsize=3.5, lw=1.2, zorder=4)

draw_curve(ax, ks_a, H_GAIN, H_LO, H_HI, P["blue"],    "Holdout Protocol", "o")
draw_curve(ax, ks_a, M_GAIN, M_LO, M_HI, P["emerald"], "Mixed Protocol",   "s")

ax.axvline(8, color=P["slate"], lw=1.2, ls=":", alpha=0.7)
ax.text(8.5, -0.008, "k = 8\n(default)", ha="left", fontsize=8, color=P["slate"])

g_h8, g_m8 = H_GAIN[KS.index(8)], M_GAIN[KS.index(8)]
ax.annotate(f"Holdout +{g_h8:.3f}", xy=(8, g_h8), xytext=(12.5, g_h8 + 0.004),
            fontsize=8, color=P["blue"],
            arrowprops=dict(arrowstyle="->", color=P["blue"], lw=0.9))
ax.annotate(f"Mixed +{g_m8:.3f}", xy=(8, g_m8), xytext=(12.5, g_m8 - 0.006),
            fontsize=8, color=P["emerald"],
            arrowprops=dict(arrowstyle="->", color=P["emerald"], lw=0.9))

# inset: marginal gain bar chart
ax_in = ax.inset_axes([0.60, 0.08, 0.36, 0.38])
dks = ks_a[1:]
h_dg = np.diff(np.array(H_GAIN))
m_dg = np.diff(np.array(M_GAIN))
bar_w = 1.5
ax_in.bar(dks - bar_w/2, h_dg, bar_w, color=P["blue"],    alpha=0.75, label="Holdout")
ax_in.bar(dks + bar_w/2, m_dg, bar_w, color=P["emerald"], alpha=0.75, label="Mixed")
ax_in.axhline(0, color=P["dark"], lw=0.5, alpha=0.4)
ax_in.set_xlabel("k", fontsize=7)
ax_in.set_ylabel("Marginal\ngain", fontsize=7, linespacing=1.2)
ax_in.set_title("Marginal Δgain", fontsize=7.5, pad=3)
ax_in.set_xticks(dks)
ax_in.tick_params(labelsize=6.5)
ax_in.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
ax_in.set_facecolor("#F8FAFC")
for sp in ["top","right"]: ax_in.spines[sp].set_visible(False)
ax_in.grid(axis="y", color="#E2E8F0", linewidth=0.5)

ax.axhline(0, color=P["dark"], lw=0.7, ls="--", alpha=0.3)
ax.set_xlabel("Calibration sample size  k")
ax.set_ylabel("Utility gain vs. best-unified  (↑ better)")
ax.set_title("SASC Calibration Gain vs. k\n(pool-{b0,b1}, 50 seeds, 95% CI shaded)", pad=9)
ax.legend(loc="upper left", fontsize=9)
ax.set_xticks(KS)
ax.set_ylim(-0.015, max(H_HI) + 0.014)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
ax.grid(axis="both", color="#E2E8F0", linewidth=0.6)
fig.tight_layout()
save(fig, "fig10_calibration_convergence")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 11 — Source Signal Collapse  (FIXED: text not overlapping title)
# ═══════════════════════════════════════════════════════════════════════════
print("Fix Fig 11 – Source Signal Collapse")
fig, ax = plt.subplots(figsize=(5.2, 3.2))

src_items = [
    ("S1  (collapsed,\nLlama3 prompt)", 0.070, False),
    ("S2  (healthy,\nQwen2.5-7B)", 0.434, True),
]
ys_s  = np.arange(len(src_items))
lbls  = [x[0] for x in src_items]
qs    = [x[1] for x in src_items]
heals = [x[2] for x in src_items]
cols  = [P["red"] if not h else P["emerald"] for h in heals]

ax.barh(ys_s, qs, color=cols, height=0.38, zorder=3, edgecolor="white")
ax.axvline(0.5, color=P["blue"], lw=2.0, ls="--", label="Threshold  q_S = 0.5")
ax.set_axisbelow(True)

# value labels: inside for long bars, outside (right) for short bars
for y, q, c, col in zip(ys_s, qs, cols, cols):
    if q >= 0.18:   # fits inside
        ax.text(q / 2, y, f"q_S = {q:.3f}",
                va="center", ha="center", fontsize=10,
                fontweight="bold", color="white")
    else:           # too short — place label to the right of the bar
        ax.text(q + 0.02, y, f"q_S = {q:.3f}",
                va="center", ha="left", fontsize=9.5,
                fontweight="bold", color=col)

# status annotations to the right of bars
ax.text(0.52, 1.0, "functional\n(q_S ≈ 0.43)", ha="left", va="center",
        fontsize=8, color=P["emerald"], style="italic")
ax.text(0.52, 0.0, "collapsed\n(q_S = 0.07)", ha="left", va="center",
        fontsize=8, color=P["red"], style="italic")

ax.set_yticks(ys_s)
ax.set_yticklabels(lbls, fontsize=9.5)
ax.set_xlabel("b1-selection rate on source environment  q_S")
ax.set_title("Source Signal Collapse (Prop. 2)\n"
             "q_S < 0.5  →  router degenerates to always_b0", pad=10)
ax.legend(loc="upper center", fontsize=9, bbox_to_anchor=(0.5, -0.16))
ax.set_xlim(0, 0.74)
ax.grid(axis="x")
ax.grid(axis="y", visible=False)
ax.spines["left"].set_visible(False)
ax.tick_params(left=False)
fig.tight_layout()
save(fig, "fig11_source_signal_collapse")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 12 — Global Scatter  (FIXED: annotation positions, no overlap)
# ═══════════════════════════════════════════════════════════════════════════
print("Fix Fig 12 – Global Scatter")
fig, ax = plt.subplots(figsize=(6.2, 4.5))

# broad benchmark (smaller, background)
for m in MODELS:
    for t in TASKS:
        k = f"{t}::{m}"
        if k not in BD: continue
        du_b = BD[k]["Short-CoT"]["utility"] - BD[k]["Direct"]["utility"]
        fs   = BD[k]["Direct"].get("fallback_safe", 0.5)
        col  = P["emerald"] if du_b > 0 else P["red"]
        ax.scatter(fs, du_b, c=col, marker="D", s=35, alpha=0.45,
                   edgecolors="white", linewidths=0.4, zorder=3)

# main protocol (larger, foreground)
ann_offsets = {
    "T1": (-0.040,  0.005),
    "T2": ( 0.010,  0.003),
    "T4": ( 0.015,  0.010),
    "T5": (-0.040, -0.015),
    "T6": ( 0.010,  0.003),
    "T7": (-0.050,  0.008),
    "T8": (-0.050, -0.015),
}
for e in TAXONOMY:
    is_cap = e["label"] == "b1_capture"
    col  = P["emerald"] if is_cap else P["red"]
    mk   = "*" if is_cap else "o"
    sz   = 260 if is_cap else 80
    ax.scatter(e["oracle_b0"], e["du"], c=col, marker=mk, s=sz, zorder=6,
               edgecolors="white", linewidths=1.2)
    dx, dy = ann_offsets.get(e["env"], (0.012, 0.008))
    ax.annotate(e["env"],
                xy=(e["oracle_b0"], e["du"]),
                xytext=(e["oracle_b0"] + dx, e["du"] + dy),
                fontsize=8.5, fontweight="bold",
                color=P["emerald"] if is_cap else P["dark"])

ax.axvline(CEIL, color=P["blue"], lw=1.8, ls="--", zorder=4)
ax.axhline(0, color=P["dark"], lw=0.7, alpha=0.3)

ax.fill_betweenx([-0.45, 0.42], CEIL, 1.06, color=P["red"],     alpha=0.05)
ax.fill_betweenx([ 0.00, 0.42], -0.06, CEIL, color=P["emerald"], alpha=0.05)

# region text — placed in open space
ax.text(0.70, 0.35, "b1-capture\nregion", ha="center", va="top",
        fontsize=8.5, color=P["emerald"], style="italic", alpha=0.8)
ax.text(0.97, 0.37, "Ceiling\nregime", ha="center", va="top",
        fontsize=8.5, color=P["red"], style="italic", alpha=0.8)
ax.text(0.70, -0.32, "floor region\n(both b0,b1 low)", ha="center",
        fontsize=8, color=P["silver"], style="italic")

# threshold label on the line
ax.text(CEIL + 0.005, -0.43, f"α*(b0) = {CEIL}", ha="left", va="bottom",
        fontsize=8, color=P["blue"])

leg = [
    Line2D([0],[0], marker="*", color="w", markerfacecolor=P["emerald"],
           ms=13, label="Main protocol — b1-capture"),
    Line2D([0],[0], marker="o", color="w", markerfacecolor=P["red"],
           ms=8,  label="Main protocol — b0-fallback"),
    Line2D([0],[0], marker="D", color="w", markerfacecolor=P["emerald"],
           ms=7, alpha=0.7, label="Broad benchmark — b1-capture"),
    Line2D([0],[0], marker="D", color="w", markerfacecolor=P["red"],
           ms=7, alpha=0.7, label="Broad benchmark — b0-fallback"),
    Line2D([0],[0], color=P["blue"], lw=1.8, ls="--", label=f"Ceiling threshold"),
]
ax.legend(handles=leg, loc="lower left", fontsize=7.8, ncol=1, framealpha=0.92)
ax.set_xlabel("α(b0)  —  fraction of examples where b0 is oracle-optimal")
ax.set_ylabel("Δu = u(b1) − u(b0)")
ax.set_title("Two-Regime Taxonomy: Ceiling Boundary (Prop. 3 + Remark 1)\n"
             "★ main protocol  ◆ broad benchmark (15 envs., 3 models × 5 tasks)", pad=9)
ax.set_xlim(-0.06, 1.08)
ax.set_ylim(-0.46, 0.44)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))
ax.grid(axis="both", color="#E2E8F0", linewidth=0.6)
fig.tight_layout()
save(fig, "fig12_global_scatter")


print(f"\nFixed figures saved to: {OUT}")
