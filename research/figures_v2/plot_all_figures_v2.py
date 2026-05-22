"""
Publication-quality figures v2 — redesigned for clarity and aesthetics.
Run: /e/anaconda3/python.exe research/figures_v2/plot_all_figures_v2.py
Output: figures/paper_v2_2026-04-23/ (overwrite previous)
"""

import json
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as ticker
import matplotlib.patheffects as pe
from matplotlib.lines import Line2D
import numpy as np

warnings.filterwarnings("ignore")

# ─── paths ────────────────────────────────────────────────────────────────
ROOT  = Path(__file__).resolve().parent.parent.parent
BENCH = ROOT / "research" / "benchmark_runs" / "2026-04-07_latest_models_plus_gemma"
OUT   = ROOT / "figures" / "paper_v2_2026-04-23"
OUT.mkdir(parents=True, exist_ok=True)

# ─── global style ─────────────────────────────────────────────────────────
# Flat-UI / Material-Design inspired — works on screen and print
P = dict(
    blue    = "#2563EB",   # royal blue — our method / main accent
    emerald = "#059669",   # green  — b1-capture / positive
    red     = "#DC2626",   # red    — b0-fallback / negative
    amber   = "#D97706",   # amber  — secondary comparison
    violet  = "#7C3AED",   # violet — third baseline
    slate   = "#475569",   # dark gray — neutral bars / text
    silver  = "#94A3B8",   # light gray — annotations / grid
    sky     = "#38BDF8",   # sky blue — second line
    bg      = "#FAFAFA",   # near-white panel background
    dark    = "#1E293B",   # almost black — text
)

# seaborn-style clean tick theme, manually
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
    "axes.grid.axis"      : "y",      # horizontal grid only
    "grid.color"          : "#E2E8F0",
    "grid.linewidth"      : 0.7,
    "grid.alpha"          : 0.8,
    "xtick.major.size"    : 3.5,
    "xtick.major.width"   : 0.8,
    "ytick.major.size"    : 3.5,
    "ytick.major.width"   : 0.8,
    "xtick.color"         : P["dark"],
    "ytick.color"         : P["dark"],
    "legend.framealpha"   : 0.92,
    "legend.edgecolor"    : "#CBD5E1",
    "legend.fancybox"     : False,
    "legend.frameon"      : True,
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

def label_bar(ax, x, y, fmt="{:.4f}", offset_frac=0.03, **kwargs):
    """Label a bar with value, positioned just above/below it."""
    yrange = ax.get_ylim()
    dy = (yrange[1] - yrange[0]) * offset_frac
    va = "bottom" if y >= 0 else "top"
    dy_adj = dy if y >= 0 else -dy
    kw = dict(ha="center", va=va, fontsize=8.5, fontweight="bold", color=P["dark"])
    kw.update(kwargs)
    ax.text(x, y + dy_adj, fmt.format(y), **kw)

def sig_bracket(ax, x1, x2, y, gap, gap_lo, gap_hi, pval, color=None):
    """Draw a significance bracket between x1 and x2 at height y."""
    color = color or P["red"]
    tick = (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.012
    ax.plot([x1, x1, x2, x2], [y, y + tick, y + tick, y],
            lw=1.2, color=color, solid_capstyle="round")
    pstr = f"p={pval:.0e}" if pval < 0.001 else f"p={pval:.3f}"
    ax.text((x1 + x2) / 2, y + tick * 1.5,
            f"gap={gap:.4f} [{gap_lo:.4f}, {gap_hi:.4f}]\n{pstr}",
            ha="center", va="bottom", fontsize=7.5, color=color,
            linespacing=1.4)

# ═══════════════════════════════════════════════════════════════════════════
# DATA (hardcoded from JSON files read previously)
# ═══════════════════════════════════════════════════════════════════════════

# -- Taxonomy ---------------------------------------------------------------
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
CEIL = 0.904   # ceiling threshold

# -- Source composition -----------------------------------------------------
SRC = dict(
    names=["S1-only\n(collapsed)", "S2-only\n(healthy)", "S1+S2\n(combined)"],
    u    =[-0.0968,  -0.0812,  -0.0697],
    lo   =[-0.1114,  -0.1046,  -0.0913],
    hi   =[-0.0810,  -0.0566,  -0.0467],
)

# -- Mixture penalty --------------------------------------------------------
MIX = dict(
    holdout=dict(u_oracle=-0.0539, u_unified=-0.0795,
                 gap=0.0255, lo=0.0119, hi=0.0398, p=3.5e-4),
    mixed  =dict(u_oracle=-0.0536, u_unified=-0.0763,
                 gap=0.0227, lo=0.0132, hi=0.0327, p=5.0e-5),
)

# -- Calibration k-sweep ----------------------------------------------------
KS     = [2,  4,     8,     16,    24,    32]
H_GAIN = [0.01765, 0.02396, 0.03596, 0.03811, 0.03869, 0.04207]
H_LO   = [0.01108, 0.01757, 0.03191, 0.03358, 0.03417, 0.03840]
H_HI   = [0.02399, 0.03015, 0.03951, 0.04195, 0.04265, 0.04530]
M_GAIN = [0.00021, 0.00838, 0.01623, 0.02134, 0.02215, 0.02734]
M_LO   = [-0.00427,0.00376, 0.01244, 0.01783, 0.01856, 0.02535]
M_HI   = [ 0.00482,0.01296, 0.01964, 0.02433, 0.02541, 0.02908]

# -- Log-prob ---------------------------------------------------------------
LP = {
    "S2":dict(mlp=0.029, mdu=-0.049, r= 0.193, cap=False),
    "T4":dict(mlp=0.080, mdu= 0.014, r=-0.184, cap=True),
    "T6":dict(mlp=0.134, mdu=-0.055, r=-0.328, cap=False),
    "T7":dict(mlp=0.012, mdu=-0.024, r= 0.051, cap=False),
    "T8":dict(mlp=0.164, mdu=-0.057, r=-0.178, cap=False),
}

# -- Broad benchmark --------------------------------------------------------
with open(BENCH/"tables_target_labeled_fairness"/"extended_main_table.json") as f:
    BD = json.load(f)["cases"]

TASKS  = ["gsm8k","math500","strategyqa","commonsenseqa","bbh4"]
MODELS = ["qwen3_8b","phi4_mini","gemma3_4b"]
TLABEL = ["GSM8K","MATH-500","StrategyQA","CommQA","BBH-4"]
MLABEL = ["Qwen3-8B","Phi-4-mini","Gemma-3-4B"]
BENCH_METHODS = [
    ("Direct",                    "Direct (b0)",      P["silver"]),
    ("Short-CoT",                 "Short-CoT (b1)",   P["slate"]),
    ("Difficulty Router",         "Diff. Router",     P["amber"]),
    ("Confidence / Early-stop",   "Conf/Early-stop",  P["violet"]),
    ("Unified Value Transfer",    "Unified Xfer",     P["sky"]),
    ("Ours: Tiny Calibration",    "Ours (SASC)",      P["blue"]),
]


# ═══════════════════════════════════════════════════════════════════════════
# FIG 01 — Source Composition (lollipop / Cleveland dot)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 01 – Source Composition")
fig, ax = plt.subplots(figsize=(5.0, 3.2))

colors_src = [P["red"], P["amber"], P["emerald"]]
ys = np.arange(3)
names = SRC["names"]
us    = SRC["u"]
los   = SRC["lo"]
his   = SRC["hi"]

# horizontal lines from 0 to point
for y, u, lo, hi, c in zip(ys, us, los, his, colors_src):
    ax.hlines(y, lo, hi, colors=c, lw=2.5, alpha=0.35, zorder=2)
    ax.scatter(u, y, s=130, color=c, zorder=5, edgecolors="white", linewidths=1.0)
    # value label
    ax.text(u - 0.003, y, f"{u:+.4f}",
            ha="right", va="center", fontsize=8.5, fontweight="bold", color=c)

ax.set_yticks(ys)
ax.set_yticklabels(names, fontsize=9)
ax.set_xlabel("Mean Utility  (↑ higher is better)")
ax.set_title("Effect of Source Composition on Utility\n"
             "(targets: T1, T2, T4, T5 — balanced 256 examples each)", pad=9)
ax.axvline(0, color=P["dark"], lw=0.9, ls="--", alpha=0.35)

# add CI whisker explanation
ax.annotate("95% CI", xy=(his[0], 0), xytext=(his[0]+0.005, 0.35),
            fontsize=7, color=P["silver"], ha="left",
            arrowprops=dict(arrowstyle="->", color=P["silver"], lw=0.8))

ax.set_xlim(min(los) - 0.020, max(his) + 0.030)
ax.set_ylim(-0.5, 2.5)
ax.axes.get_xaxis().set_major_formatter(ticker.FormatStrFormatter("%.3f"))
ax.grid(axis="x", color="#E2E8F0", linewidth=0.7)
ax.grid(axis="y", visible=False)
fig.tight_layout()
save(fig, "fig01_source_composition")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 02 — Target Taxonomy Scatter (redesigned)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 02 – Target Taxonomy")
fig, ax = plt.subplots(figsize=(5.8, 4.2))

# background region shading
ax.axvspan(CEIL, 1.01, color=P["red"],    alpha=0.06, zorder=0, label="Ceiling regime")
ax.axvspan(0.50, CEIL, ymin=0.5, ymax=1.0,
           color=P["emerald"], alpha=0.06, zorder=0, label="b1-capture zone")
ax.axvspan(0.50, CEIL, ymin=0.0, ymax=0.5,
           color=P["silver"],  alpha=0.06, zorder=0)

ax.axvline(CEIL, color=P["blue"], lw=1.6, ls="--", zorder=1,
           label=f"Ceiling threshold α*(b0) = {CEIL}")
ax.axhline(0.0, color=P["dark"], lw=0.9, alpha=0.35, zorder=1)

label_xy = {
    "T1": (-0.033, +0.009), "T2": (+0.006, +0.004),
    "T4": (+0.010, +0.009), "T5": (-0.033, -0.013),
    "T6": (+0.006, +0.004), "T7": (-0.050, +0.004),
    "T8": (-0.050, -0.012),
}

for e in TAXONOMY:
    is_cap = e["label"] == "b1_capture"
    c  = P["emerald"] if is_cap else P["red"]
    mk = "*"  if is_cap else "o"
    sz = 220  if is_cap else 80
    ax.scatter(e["oracle_b0"], e["du"], c=c, marker=mk, s=sz, zorder=5,
               edgecolors="white", linewidths=1.0)
    dx, dy = label_xy.get(e["env"], (0.01, 0.006))
    ax.annotate(
        e["env"],
        xy=(e["oracle_b0"], e["du"]),
        xytext=(e["oracle_b0"] + dx, e["du"] + dy),
        fontsize=8.5, fontweight="bold",
        color=P["emerald"] if is_cap else P["dark"],
    )

ax.set_xlabel("α(b0)  —  fraction of examples where b0 is oracle-optimal")
ax.set_ylabel("Δu = u(b1) − u(b0)")
ax.set_title("Target Environment Taxonomy\nb1-capture ★ vs. b0-fallback ●", pad=10)
ax.set_xlim(0.52, 1.01)
ax.set_ylim(-0.13, 0.18)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))

# region labels
ax.text(0.955, 0.155, "Ceiling\nregime", ha="center", fontsize=7.5,
        color=P["red"], style="italic", alpha=0.85)
ax.text(0.73, 0.15, "b1-capture\nzone", ha="center", fontsize=7.5,
        color=P["emerald"], style="italic", alpha=0.85)
ax.text(0.73, -0.095, "floor regime\n(both low)", ha="center", fontsize=7.5,
        color=P["silver"], style="italic")

legend_elems = [
    Line2D([0],[0], marker="*", color="w", markerfacecolor=P["emerald"],
           markersize=13, label="b1-capture (T4)"),
    Line2D([0],[0], marker="o", color="w", markerfacecolor=P["red"],
           markersize=8,  label="b0-fallback (T1,T2,T5–T8)"),
    Line2D([0],[0], color=P["blue"], lw=1.6, ls="--",
           label=f"Ceiling α*(b0) = {CEIL}"),
]
ax.legend(handles=legend_elems, loc="lower left", fontsize=8, framealpha=0.95)
ax.grid(axis="both", color="#E2E8F0", linewidth=0.6)
fig.tight_layout()
save(fig, "fig02_target_taxonomy")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 03 — Mixture Penalty (significance-bracket style)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 03 – Mixture Penalty")
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), sharey=False)

for ax, prot, title in [
    (axes[0], "holdout", "Holdout Protocol"),
    (axes[1], "mixed",   "Mixed Protocol"),
]:
    d = MIX[prot]
    xs = [0, 1]
    us = [d["u_oracle"], d["u_unified"]]
    bar_colors = [P["emerald"], P["blue"]]
    bars = ax.bar(xs, us, width=0.42, color=bar_colors,
                  zorder=3, edgecolor="white", linewidth=0)

    # gridlines on top of bars looks bad → draw bars over grid
    ax.set_axisbelow(True)

    # value labels
    for x, u, c in zip(xs, us, bar_colors):
        yrange = ax.get_ylim() if ax.get_ylim()[0] != 0 else (-0.1, 0.01)
        offset = 0.002
        ax.text(x, u - offset, f"{u:.4f}",
                ha="center", va="top", fontsize=9, fontweight="bold", color="white",
                zorder=4)

    ax.set_xticks(xs)
    ax.set_xticklabels(["Per-env Oracle\n(upper bound)", "Best Unified\n(our method)"],
                       fontsize=9)
    ax.set_ylabel("Mean Utility  (↑ better)")
    ax.set_title(title, pad=8)
    ax.axhline(0, color=P["dark"], lw=0.7, ls="--", alpha=0.3, zorder=2)
    ax.set_ylim(min(us) * 1.18, 0.005)
    ax.set_axisbelow(True)
    ax.grid(axis="y")

    # significance bracket above both bars
    y_bracket = min(us) * 1.10
    p = d["p"]
    pstr = f"p = {p:.1e}" if p < 0.001 else f"p = {p:.3f}"
    ax.annotate("", xy=(0, y_bracket), xytext=(1, y_bracket),
                arrowprops=dict(arrowstyle="-", color=P["dark"], lw=1.0))
    ax.text(0.5, y_bracket * 0.97,
            f"Mixture penalty = {d['gap']:.4f}\n95% CI [{d['lo']:.4f}, {d['hi']:.4f}]  {pstr}",
            ha="center", va="top", fontsize=7.8, color=P["dark"],
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#CBD5E1", lw=0.8))

fig.suptitle("Mixture Penalty (Prop. 1): Unified Policy is Suboptimal vs. Per-Env Oracle",
             fontsize=10.5, fontweight="bold", y=1.02)
fig.tight_layout()
save(fig, "fig03_mixture_penalty")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 04 — SASC Calibration Curves
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 04 – SASC Calibration")
fig, ax = plt.subplots(figsize=(5.8, 3.8))

ks_arr = np.array(KS)

def draw_curve(ax, ks, g, lo, hi, color, label, marker):
    g, lo, hi = map(np.array, (g, lo, hi))
    ax.fill_between(ks, lo, hi, color=color, alpha=0.15)
    ax.plot(ks, g, f"{marker}-", color=color, lw=2.0, ms=7,
            markeredgecolor="white", markeredgewidth=1.0,
            label=label, zorder=5)
    ax.errorbar(ks, g, yerr=[g-lo, hi-g], fmt="none",
                ecolor=color, alpha=0.6, capsize=3.5, lw=1.2, zorder=4)

draw_curve(ax, ks_arr, H_GAIN, H_LO, H_HI, P["blue"],  "Holdout Protocol", "o")
draw_curve(ax, ks_arr, M_GAIN, M_LO, M_HI, P["emerald"], "Mixed Protocol",   "s")

ax.axvline(8, color=P["slate"], lw=1.2, ls=":", alpha=0.7, zorder=3)
ax.text(8.6, 0.002, "k = 8\n(default)", ha="left", va="bottom",
        fontsize=7.8, color=P["slate"])

# annotate k=8 gains
g_h8 = H_GAIN[KS.index(8)]
g_m8 = M_GAIN[KS.index(8)]
ax.annotate(f"+{g_h8:.3f}", xy=(8, g_h8), xytext=(13, g_h8 - 0.002),
            fontsize=7.5, color=P["blue"],
            arrowprops=dict(arrowstyle="->", color=P["blue"], lw=0.9))
ax.annotate(f"+{g_m8:.3f}", xy=(8, g_m8), xytext=(13, g_m8 + 0.004),
            fontsize=7.5, color=P["emerald"],
            arrowprops=dict(arrowstyle="->", color=P["emerald"], lw=0.9))

ax.axhline(0, color=P["dark"], lw=0.7, ls="--", alpha=0.35)
ax.set_xlabel("Calibration sample size  k")
ax.set_ylabel("Utility gain vs. best-unified  (↑ better)")
ax.set_title("SASC Calibration Gain vs. Sample Size k\n(pool-{b0,b1}, 50 random seeds, 95% CI shaded)",
             pad=9)
ax.legend(loc="lower right", fontsize=9)
ax.set_xticks(KS)
ax.set_ylim(-0.015, max(H_HI) + 0.012)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
ax.grid(axis="both", color="#E2E8F0", linewidth=0.6)
fig.tight_layout()
save(fig, "fig04_sasc_calibration")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 05 — Log-prob Failure (split: left = summary bars, right = r scatter)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 05 – Log-prob Failure")
fig, (ax_bar, ax_r) = plt.subplots(1, 2, figsize=(8.5, 3.5),
                                    gridspec_kw={"width_ratios":[3,2]})
envs_lp = list(LP.keys())
n = len(envs_lp)
xs = np.arange(n)
w  = 0.36

# --- left: ΔLP vs Δu bars ---
bar_lp = ax_bar.bar(xs - w/2, [LP[e]["mlp"] for e in envs_lp], w,
                    color=P["slate"], label="Mean ΔLP (b1−b0, always > 0)",
                    zorder=3, edgecolor="white")
bar_du_colors = [P["emerald"] if LP[e]["cap"] else P["red"] for e in envs_lp]
bar_du = ax_bar.bar(xs + w/2, [LP[e]["mdu"] for e in envs_lp], w,
                    color=bar_du_colors, label="Mean Δu (b1−b0)",
                    zorder=3, edgecolor="white")

ax_bar.set_axisbelow(True)
ax_bar.axhline(0, color=P["dark"], lw=0.8, alpha=0.4)
ax_bar.set_xticks(xs)
ax_bar.set_xticklabels(envs_lp, fontsize=9)
ax_bar.set_ylabel("Mean value")
ax_bar.set_title("Log-prob Proxy Failure\nΔLP biased positive; Δu negative in 4/5 envs", pad=9)
ax_bar.set_ylim(-0.10, 0.22)

# value labels
for x, e in zip(xs, envs_lp):
    mlp, mdu = LP[e]["mlp"], LP[e]["mdu"]
    ax_bar.text(x - w/2, mlp + 0.004, f"{mlp:+.3f}", ha="center", va="bottom",
                fontsize=7, color=P["slate"], fontweight="bold")
    ax_bar.text(x + w/2, mdu + (0.004 if mdu>=0 else -0.004),
                f"{mdu:+.3f}", ha="center",
                va="bottom" if mdu>=0 else "top",
                fontsize=7, color=P["emerald"] if LP[e]["cap"] else P["red"],
                fontweight="bold")

leg_elems = [
    mpatches.Patch(color=P["slate"],   label="Mean ΔLP (always > 0)"),
    mpatches.Patch(color=P["emerald"], label="Mean Δu > 0  (b1-capture)"),
    mpatches.Patch(color=P["red"],     label="Mean Δu < 0  (b0-fallback)"),
]
ax_bar.legend(handles=leg_elems, loc="upper right", fontsize=7.5)

# --- right: Pearson r dot chart ---
rs = [LP[e]["r"] for e in envs_lp]
dot_colors = [P["emerald"] if LP[e]["cap"] else P["red"] for e in envs_lp]
ys_r = np.arange(n)
ax_r.scatter(rs, ys_r, c=dot_colors, s=100, zorder=5,
             edgecolors="white", linewidths=0.8)
for y, r, e in zip(ys_r, rs, envs_lp):
    ax_r.hlines(y, 0, r, colors=dot_colors[y], lw=2.0, alpha=0.5, zorder=3)
    ax_r.text(r + (0.012 if r >= 0 else -0.012), y,
              f"r={r:+.3f}", va="center",
              ha="left" if r >= 0 else "right",
              fontsize=8, color=P["dark"])

ax_r.axvline(0, color=P["dark"], lw=0.8, alpha=0.45)
ax_r.set_yticks(ys_r)
ax_r.set_yticklabels(envs_lp, fontsize=9)
ax_r.set_xlabel("Pearson r (ΔLP, Δu)")
ax_r.set_title("Correlation:\nΔLP vs. Δu per example", pad=9)
ax_r.set_xlim(-0.52, 0.40)
ax_r.grid(axis="x", color="#E2E8F0", linewidth=0.6)
ax_r.grid(axis="y", visible=False)
ax_r.spines["left"].set_visible(False)
ax_r.tick_params(left=False)

fig.suptitle("prop:logprob_floor_failure — Entropy Gap Drives ΔLP Bias, Not Answer Correctness",
             fontsize=9.5, fontweight="bold", y=1.02)
fig.tight_layout()
save(fig, "fig05_logprob_failure")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 06 — Task × Model Heatmap (Δu)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 06 – Task×Model Heatmap")
fig, ax = plt.subplots(figsize=(6.0, 3.2))

mat = np.zeros((len(MODELS), len(TASKS)))
for mi, m in enumerate(MODELS):
    for ti, t in enumerate(TASKS):
        k = f"{t}::{m}"
        if k in BD:
            mat[mi, ti] = BD[k]["Short-CoT"]["utility"] - BD[k]["Direct"]["utility"]

vmax = 0.35
im = ax.imshow(mat, cmap="RdYlGn", vmin=-vmax, vmax=vmax, aspect="auto")

cb = plt.colorbar(im, ax=ax, fraction=0.028, pad=0.03)
cb.set_label("Δu = u(b1) − u(b0)", fontsize=8.5)
cb.ax.tick_params(labelsize=8)
cb.outline.set_linewidth(0.5)

ax.set_xticks(range(len(TASKS)));  ax.set_xticklabels(TLABEL, fontsize=9)
ax.set_yticks(range(len(MODELS))); ax.set_yticklabels(MLABEL, fontsize=9)
ax.set_title("b1-Capture vs. b0-Fallback: Task × Model Overview\n"
             "(green = b1-capture ▲, red = b0-fallback ▼)", pad=9)

for mi in range(len(MODELS)):
    for ti in range(len(TASKS)):
        v = mat[mi, ti]
        sym = "▲" if v > 0 else "▼"
        tc  = "white" if abs(v) > 0.17 else P["dark"]
        ax.text(ti, mi, f"{sym} {v:+.2f}", ha="center", va="center",
                fontsize=8.5, color=tc, fontweight="bold")

# draw grid lines between cells
for x in np.arange(-0.5, len(TASKS), 1):
    ax.axvline(x, color="white", lw=1.5)
for y in np.arange(-0.5, len(MODELS), 1):
    ax.axhline(y, color="white", lw=1.5)

ax.tick_params(which="both", length=0)
fig.tight_layout()
save(fig, "fig06_task_model_heatmap")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 07 — Method Comparison: regret heatmap (method × task, avg over models)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 07 – Method Comparison Heatmap")
MKEYS = [m[0] for m in BENCH_METHODS]
MSHORT = ["Direct\n(b0)", "Short-CoT\n(b1)", "Diff.\nRouter",
          "Conf/\nEarly-stop", "Unified\nXfer", "Ours\n(SASC)"]

# Build regret matrix: shape (n_methods, n_tasks), averaged over 3 models
reg_mat = np.zeros((len(MKEYS), len(TASKS)))
for mi_m, mkey in enumerate(MKEYS):
    for ti, t in enumerate(TASKS):
        vals = []
        for mod in MODELS:
            k = f"{t}::{mod}"
            if k in BD and mkey in BD[k]:
                vals.append(BD[k][mkey]["regret"])
        reg_mat[mi_m, ti] = np.mean(vals) if vals else np.nan

fig, ax = plt.subplots(figsize=(7.2, 3.8))
vmin_r, vmax_r = 0.06, 0.50
im = ax.imshow(reg_mat, cmap="YlOrRd", vmin=vmin_r, vmax=vmax_r, aspect="auto")
cb = plt.colorbar(im, ax=ax, fraction=0.028, pad=0.03)
cb.set_label("Mean Regret (↓ lower = better)", fontsize=8.5)
cb.ax.tick_params(labelsize=8)
cb.outline.set_linewidth(0.5)

ax.set_xticks(range(len(TASKS)));   ax.set_xticklabels(TLABEL, fontsize=9.5)
ax.set_yticks(range(len(MKEYS)));   ax.set_yticklabels(MSHORT, fontsize=9)
ax.set_title("Mean Regret by Method and Task\n"
             "(averaged over 3 model families — darker = higher regret = worse)", pad=9)

best_per_task = reg_mat.argmin(axis=0)  # index of best method per task
for mi_m in range(len(MKEYS)):
    for ti in range(len(TASKS)):
        v = reg_mat[mi_m, ti]
        is_best = (mi_m == best_per_task[ti])
        is_ours = (MKEYS[mi_m] == "Ours: Tiny Calibration")
        tc = "white" if v > 0.30 else P["dark"]
        star = "★" if is_best else ""
        ax.text(ti, mi_m, f"{v:.3f}{star}", ha="center", va="center",
                fontsize=8, color=tc,
                fontweight="bold" if is_ours else "normal")

# highlight ours row
ax.add_patch(mpatches.FancyBboxPatch(
    (-0.5, len(MKEYS)-1.5), len(TASKS), 1.0,
    boxstyle="square,pad=0", fill=False,
    edgecolor=P["blue"], lw=2.0, zorder=10))

for x in np.arange(-0.5, len(TASKS), 1):
    ax.axvline(x, color="white", lw=1.2)
for y in np.arange(-0.5, len(MKEYS), 1):
    ax.axhline(y, color="white", lw=1.2)
ax.tick_params(which="both", length=0)
fig.tight_layout()
save(fig, "fig07_method_comparison_heatmap")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 08 — Per-Environment Δu Strip Chart
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 08 – Per-Env Δu")
fig, ax = plt.subplots(figsize=(6.5, 3.4))

envs = [e["env"] for e in TAXONOMY]
dus  = [e["du"]  for e in TAXONOMY]
caps = [e["label"] == "b1_capture" for e in TAXONOMY]
bar_cols = [P["emerald"] if c else P["red"] for c in caps]

bars = ax.bar(envs, dus, color=bar_cols, zorder=3, edgecolor="white", linewidth=0)
ax.set_axisbelow(True)
ax.axhline(0, color=P["dark"], lw=1.0, alpha=0.5)

for env, du, c_flag, col in zip(envs, dus, caps, bar_cols):
    va = "bottom" if du >= 0 else "top"
    offset = 0.003 if du >= 0 else -0.003
    sym = "b1-capture ★" if c_flag else "b0-fallback"
    ax.text(env, du + offset, f"{du:+.3f}\n({sym})",
            ha="center", va=va, fontsize=7.5,
            color=col, fontweight="bold", linespacing=1.3)

ax.set_ylabel("Δu = u(b1) − u(b0)  (↑ means b1 preferred)")
ax.set_title("Budget Transfer Gain Δu per Target Environment\n"
             "(main protocol, 256 examples each)", pad=9)
ax.set_ylim(min(dus) * 1.30, max(dus) * 1.55)

# legend patches
p1 = mpatches.Patch(color=P["emerald"], label="b1-capture: b1 preferred")
p2 = mpatches.Patch(color=P["red"],     label="b0-fallback: b0 preferred")
ax.legend(handles=[p1, p2], loc="lower right", fontsize=8.5)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
ax.grid(axis="y")
fig.tight_layout()
save(fig, "fig08_env_delta_u")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 09 — Policy Utilities: u(b0) vs u(b1) per environment
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 09 – u(b0) vs u(b1)")
fig, ax = plt.subplots(figsize=(6.5, 3.8))

envs = [e["env"] for e in TAXONOMY]
u0s  = [e["u0"]  for e in TAXONOMY]
u1s  = [e["u1"]  for e in TAXONOMY]
xs_e = np.arange(len(envs))
w = 0.36

bars0 = ax.bar(xs_e - w/2, u0s, w, color=P["slate"], label="u(b0) — always_b0",
               zorder=3, edgecolor="white")
bars1 = ax.bar(xs_e + w/2, u1s, w, color=P["sky"],   label="u(b1) — always_b1",
               zorder=3, edgecolor="white")
ax.set_axisbelow(True)
ax.axhline(0, color=P["dark"], lw=0.8, alpha=0.35)

ax.set_xticks(xs_e)
ax.set_xticklabels(envs, fontsize=9.5)
ax.set_ylabel("Mean Utility")
ax.set_title("Policy Utilities u(b0) vs. u(b1) per Target Environment\n"
             "(T4 is the only environment where u(b1) > u(b0))", pad=9)
ax.legend(loc="lower right", fontsize=9)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))

# mark T4 as special
t4_idx = envs.index("T4")
ax.annotate("b1-capture:\nu(b1) > u(b0)",
            xy=(t4_idx + w/2, u1s[t4_idx]),
            xytext=(t4_idx + 1.5, 0.06),
            fontsize=7.8, color=P["emerald"],
            arrowprops=dict(arrowstyle="->", color=P["emerald"], lw=1.0))
ax.grid(axis="y")
fig.tight_layout()
save(fig, "fig09_policy_utilities")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 10 — Calibration Convergence (split panels, two metrics)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 10 – Calibration Convergence")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 3.8))

for ax, gs, los, his, mg, ml, mh, prot_name in [
    (ax1, H_GAIN, H_LO, H_HI, M_GAIN, M_LO, M_HI, "Utility Gain"),
]:
    break  # just grab the vars

for ax, ks, data_pairs, ylabel, title_suf in [
    (ax1, KS,
     [(H_GAIN, H_LO, H_HI, P["blue"],    "Holdout"),
      (M_GAIN, M_LO, M_HI, P["emerald"], "Mixed")],
     "Utility gain vs. best-unified",
     "Utility Gain"),
    (ax2, KS,
     [(H_GAIN, H_LO, H_HI, P["blue"],    "Holdout"),
      (M_GAIN, M_LO, M_HI, P["emerald"], "Mixed")],
     "Marginal gain (gain[k] − gain[k-1])",
     "Marginal Gain"),
]:
    prev_k = None
    for g, lo, hi, col, lbl in data_pairs:
        ks_a = np.array(ks); g_a = np.array(g); lo_a = np.array(lo); hi_a = np.array(hi)
        if title_suf == "Utility Gain":
            ax.fill_between(ks_a, lo_a, hi_a, color=col, alpha=0.14)
            ax.plot(ks_a, g_a, "o-", color=col, lw=2.0, ms=6.5,
                    markeredgecolor="white", markeredgewidth=1.0, label=lbl, zorder=5)
        else:  # marginal
            dg = np.diff(g_a)
            dks = ks_a[1:]
            ax.bar(dks - (5 if lbl=="Holdout" else -5)/2, dg, width=4,
                   color=col, alpha=0.75, label=lbl, zorder=3, edgecolor="white")

    ax.axvline(8, color=P["slate"], lw=1.1, ls=":", alpha=0.6, zorder=3)
    ax.text(8.5, ax.get_ylim()[0] + (ax.get_ylim()[1]-ax.get_ylim()[0])*0.05,
            "k=8", fontsize=7.5, color=P["slate"])
    ax.set_xlabel("Calibration sample size  k")
    ax.set_ylabel(ylabel)
    ax.set_title(title_suf, pad=7)
    ax.legend(fontsize=9)
    ax.set_xticks(KS)
    ax.axhline(0, color=P["dark"], lw=0.7, ls="--", alpha=0.3)
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
    ax.grid(axis="both", color="#E2E8F0", linewidth=0.6)

fig.suptitle("SASC Calibration Convergence  (pool-{b0,b1}, 50 seeds, 95% CI)",
             fontsize=10.5, fontweight="bold", y=1.02)
fig.tight_layout()
save(fig, "fig10_calibration_convergence")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 11 — Source Signal Collapse (Prop. 2)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 11 – Source Signal Collapse")
fig, ax = plt.subplots(figsize=(4.8, 3.4))

src_data = {
    "S1\n(Llama3 prompt\ncollapse)": dict(qs=0.070, healthy=False),
    "S2\n(Qwen2.5-7B\nhealthy)":     dict(qs=0.434, healthy=True),
}
ys_s = np.arange(len(src_data))
labels_s = list(src_data.keys())
qs_s = [v["qs"] for v in src_data.values()]
cols_s = [P["red"] if not v["healthy"] else P["emerald"]
          for v in src_data.values()]

bars_s = ax.barh(ys_s, qs_s, color=cols_s, height=0.42,
                 zorder=3, edgecolor="white")
ax.axvline(0.5, color=P["blue"], lw=1.8, ls="--",
           label="Threshold q_S = 0.5", zorder=4)
ax.set_axisbelow(True)

for y, q, c in zip(ys_s, qs_s, cols_s):
    ax.text(q + 0.01, y, f"q_S = {q:.3f}",
            va="center", fontsize=9.5, fontweight="bold", color=c)

ax.set_yticks(ys_s)
ax.set_yticklabels(labels_s, fontsize=9, linespacing=1.3)
ax.set_xlabel("b1-selection rate on source  q_S")
ax.set_title("Source Signal Collapse (Prop. 2)\n"
             "q_S < 0.5 → router degenerates to always_b0", pad=9)
ax.legend(loc="upper right", fontsize=9)
ax.set_xlim(0, 0.68)

ax.text(0.055, -0.35, "q_S < 0.5 → collapse", ha="left",
        fontsize=7.5, color=P["red"], style="italic")
ax.text(0.45,  1.35, "q_S ≈ 0.43 → functional", ha="center",
        fontsize=7.5, color=P["emerald"], style="italic")

ax.grid(axis="x")
ax.grid(axis="y", visible=False)
ax.spines["left"].set_visible(False)
ax.tick_params(left=False)
fig.tight_layout()
save(fig, "fig11_source_signal_collapse")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 12 — Global Δu Scatter: main protocol + broad benchmark
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 12 – Global Δu Scatter")
fig, ax = plt.subplots(figsize=(5.8, 4.2))

# broad benchmark
for m in MODELS:
    for t in TASKS:
        k = f"{t}::{m}"
        if k not in BD:
            continue
        b0u = BD[k]["Direct"]["utility"]
        b1u = BD[k]["Short-CoT"]["utility"]
        du_b = b1u - b0u
        fs  = BD[k]["Direct"].get("fallback_safe", 0.5)  # α(b0) proxy
        col = P["emerald"] if du_b > 0 else P["red"]
        ax.scatter(fs, du_b, c=col, marker="D", s=40, alpha=0.50,
                   edgecolors="white", linewidths=0.5, zorder=3)

# main protocol
for e in TAXONOMY:
    is_cap = e["label"] == "b1_capture"
    col  = P["emerald"] if is_cap else P["red"]
    mk   = "*" if is_cap else "o"
    sz   = 250 if is_cap else 90
    ax.scatter(e["oracle_b0"], e["du"], c=col, marker=mk, s=sz, zorder=6,
               edgecolors="white", linewidths=1.2)
    dx = 0.015; dy = 0.012
    ax.annotate(e["env"], (e["oracle_b0"], e["du"]),
                xytext=(e["oracle_b0"] + dx, e["du"] + dy),
                fontsize=8.5, fontweight="bold",
                color=P["emerald"] if is_cap else P["dark"])

ax.axvline(CEIL, color=P["blue"], lw=1.8, ls="--", zorder=4,
           label=f"Ceiling threshold α*(b0)={CEIL}")
ax.axhline(0, color=P["dark"], lw=0.8, alpha=0.35)

# region labels
ax.fill_betweenx([-0.45, 0.40], CEIL, 1.05, color=P["red"],  alpha=0.05)
ax.fill_betweenx([0.00, 0.40], -0.05, CEIL, color=P["emerald"], alpha=0.05)

ax.text(0.97, 0.33, "Ceiling\nregime", ha="center", va="top", fontsize=8,
        color=P["red"], style="italic")
ax.text(0.68, 0.32, "b1-capture\nregion", ha="center", va="top", fontsize=8,
        color=P["emerald"], style="italic")
ax.text(0.68, -0.35, "floor region\n(both b0,b1 low)", ha="center", fontsize=8,
        color=P["silver"], style="italic")

leg = [
    Line2D([0],[0], marker="*", color="w", markerfacecolor=P["emerald"],
           ms=13, label="Main protocol — b1-capture"),
    Line2D([0],[0], marker="o", color="w", markerfacecolor=P["red"],
           ms=8,  label="Main protocol — b0-fallback"),
    Line2D([0],[0], marker="D", color="w", markerfacecolor=P["emerald"],
           ms=7, alpha=0.7, label="Broad benchmark — b1-capture"),
    Line2D([0],[0], marker="D", color="w", markerfacecolor=P["red"],
           ms=7, alpha=0.7, label="Broad benchmark — b0-fallback"),
    Line2D([0],[0], color=P["blue"], lw=1.8, ls="--",
           label=f"Ceiling α*(b0) = {CEIL}"),
]
ax.legend(handles=leg, loc="lower left", fontsize=7.5, ncol=1, framealpha=0.92)
ax.set_xlabel("α(b0)  —  fraction of examples where b0 is optimal")
ax.set_ylabel("Δu = u(b1) − u(b0)")
ax.set_title("Two-Regime Taxonomy: Ceiling Boundary (Prop. 3 + Remark 1)\n"
             "★ main protocol  ◆ broad benchmark (15 env.)", pad=9)
ax.set_xlim(-0.05, 1.06)
ax.set_ylim(-0.45, 0.42)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))
ax.grid(axis="both", color="#E2E8F0", linewidth=0.6)
fig.tight_layout()
save(fig, "fig12_global_scatter")


print(f"\nAll 12 figures saved → {OUT}")
