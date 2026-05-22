"""
Publication-quality figure generation for shift-robust TTC paper.

Outputs 10 figures to figures/paper_v2_2026-04-23/ (PDF + PNG).
Run with: /e/anaconda3/python.exe research/figures_v2/plot_all_figures.py
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as ticker
from matplotlib.lines import Line2D
from matplotlib.gridspec import GridSpec
import numpy as np

# ── Paths ──────────────────────────────────────────────────────────────────
ROOT   = Path(__file__).resolve().parent.parent.parent
DATA   = ROOT / "research" / "local_validation"
BENCH  = ROOT / "research" / "benchmark_runs" / "2026-04-07_latest_models_plus_gemma"
OUT    = ROOT / "figures" / "paper_v2_2026-04-23"
OUT.mkdir(parents=True, exist_ok=True)

# ── Style ──────────────────────────────────────────────────────────────────
# Nature-inspired colorblind-friendly palette
C = dict(
    teal   = "#4DBBD5",   # b1-capture / positive
    coral  = "#E64B35",   # b0-fallback / negative
    navy   = "#3C5488",   # primary accent
    green  = "#00A087",   # best method
    orange = "#F39B7F",   # secondary
    purple = "#8491B4",   # tertiary
    gold   = "#B09C85",   # neutral
    gray   = "#A8A8A8",
    dark   = "#2B2D2F",
)

plt.rcParams.update({
    "font.family"       : "sans-serif",
    "font.size"         : 9,
    "axes.titlesize"    : 10,
    "axes.labelsize"    : 9,
    "xtick.labelsize"   : 8,
    "ytick.labelsize"   : 8,
    "legend.fontsize"   : 8,
    "legend.framealpha" : 0.9,
    "axes.spines.top"   : False,
    "axes.spines.right" : False,
    "axes.grid"         : True,
    "grid.color"        : "#E5E5E5",
    "grid.linewidth"    : 0.6,
    "figure.dpi"        : 150,
    "savefig.dpi"       : 200,
    "savefig.bbox"      : "tight",
    "savefig.pad_inches": 0.05,
})

def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf")
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)
    print(f"  saved → {name}")


# ═══════════════════════════════════════════════════════════════════════════
# DATA
# ═══════════════════════════════════════════════════════════════════════════

# ── Taxonomy data (from taxonomy_2026-03-30_balanced256) ──────────────────
TAXONOMY = [
    dict(env="T1", role="target", oracle_b0=0.891, utility_b0=-0.1447, utility_b1=-0.2016,
         label="b0_fallback", group="floor",   desc="Qwen2.5-7B\nGSM8K-struct"),
    dict(env="T2", role="target", oracle_b0=0.965, utility_b0= 0.0599, utility_b1=-0.0248,
         label="b0_fallback", group="ceiling", desc="Qwen2.5-7B\nMATH-500"),
    dict(env="T4", role="target", oracle_b0=0.602, utility_b0=-0.1048, utility_b1= 0.0137,
         label="b1_capture",  group="capture", desc="Qwen2.5-3B\nGSM8K"),
    dict(env="T5", role="target", oracle_b0=0.891, utility_b0=-0.1447, utility_b1=-0.2016,
         label="b0_fallback", group="floor",   desc="Qwen2.5-3B\nGSM8K-struct"),
    dict(env="T6", role="target", oracle_b0=0.957, utility_b0=-0.0639, utility_b1=-0.1190,
         label="b0_fallback", group="ceiling", desc="Mistral-7B\nGSM8K"),
    dict(env="T7", role="target", oracle_b0=0.852, utility_b0=-0.1626, utility_b1=-0.1870,
         label="b0_fallback", group="floor",   desc="Mistral-7B\nGSM8K-struct"),
    dict(env="T8", role="target", oracle_b0=0.851, utility_b0=-0.1075, utility_b1=-0.1650,
         label="b0_fallback", group="floor",   desc="Qwen2.5-1.5B\nGSM8K"),  # from log-prob analysis
]
for e in TAXONOMY:
    e["delta_u"] = e["utility_b1"] - e["utility_b0"]

CEILING_THRESHOLD = 0.904  # alpha*(b0) = 1 - lambda*Delta_c

# ── Source composition ─────────────────────────────────────────────────────
SRC_COMP = dict(
    labels=["S1-only", "S2-only", "S1+S2 (ours)"],
    utility=[-0.0968, -0.0812, -0.0697],
    ci_lo= [-0.1114, -0.1046, -0.0913],
    ci_hi= [-0.0810, -0.0566, -0.0467],
    regret=[0.1503,  0.1347,  0.1231],
    regret_lo=[0.1268, 0.1175, 0.1045],
    regret_hi=[0.1745, 0.1525, 0.1420],
)

# ── Mixture penalty ────────────────────────────────────────────────────────
MIX_PEN = dict(
    holdout=dict(
        unified_u=-0.0795, unified_r=0.1281,
        oracle_u =-0.0539, oracle_r =0.1026,
        gap_u=0.0255, gap_lo_u=0.0119, gap_hi_u=0.0398, pval=3.5e-4,
        gap_r=0.0255, gap_lo_r=0.0122, gap_hi_r=0.0398,
    ),
    mixed=dict(
        unified_u=-0.0763, unified_r=0.1044,
        oracle_u =-0.0536, oracle_r =0.0817,
        gap_u=0.0227, gap_lo_u=0.0132, gap_hi_u=0.0327, pval=5.0e-5,
        gap_r=0.0227, gap_lo_r=0.0133, gap_hi_r=0.0323,
    ),
)

# ── Calibration k-sweep ────────────────────────────────────────────────────
CAL_KS = [2, 4, 8, 16, 24, 32]
CAL_H_GAIN = [0.01765, 0.02396, 0.03596, 0.03811, 0.03869, 0.04207]
CAL_H_LO   = [0.01108, 0.01757, 0.03191, 0.03358, 0.03417, 0.03840]
CAL_H_HI   = [0.02399, 0.03015, 0.03951, 0.04195, 0.04265, 0.04530]
CAL_M_GAIN = [0.00021, 0.00838, 0.01623, 0.02134, 0.02215, 0.02734]
CAL_M_LO   = [-0.00427,0.00376, 0.01244, 0.01783, 0.01856, 0.02535]
CAL_M_HI   = [ 0.00482,0.01296, 0.01964, 0.02433, 0.02541, 0.02908]

# ── Log-prob failure ───────────────────────────────────────────────────────
LOGPROB = {
    "S2": dict(mean_lp=+0.029, mean_du=-0.049, pearson_r=+0.193, label="S2 (source, b0-fallback)"),
    "T4": dict(mean_lp=+0.080, mean_du=+0.014, pearson_r=-0.184, label="T4 (b1-capture)"),
    "T6": dict(mean_lp=+0.134, mean_du=-0.055, pearson_r=-0.328, label="T6 (b0-fallback, ceiling)"),
    "T7": dict(mean_lp=+0.012, mean_du=-0.024, pearson_r=+0.051, label="T7 (b0-fallback, floor)"),
    "T8": dict(mean_lp=+0.164, mean_du=-0.057, pearson_r=-0.178, label="T8 (b0-fallback, floor)"),
}

# ── Broad benchmark ────────────────────────────────────────────────────────
with open(BENCH / "tables_target_labeled_fairness" / "extended_main_table.json") as f:
    BENCH_DATA = json.load(f)["cases"]

BENCH_TASKS  = ["gsm8k", "math500", "strategyqa", "commonsenseqa", "bbh4"]
BENCH_MODELS = ["qwen3_8b", "phi4_mini", "gemma3_4b"]
TASK_LABELS  = ["GSM8K", "MATH-500", "StrategyQA", "CommQA", "BBH-4"]
MODEL_LABELS = ["Qwen3-8B", "Phi-4-mini", "Gemma-3-4B"]
BENCH_METHODS = ["Direct", "Short-CoT", "Difficulty Router",
                 "Confidence / Early-stop", "Unified Value Transfer",
                 "Ours: Tiny Calibration"]
METHOD_SHORT  = ["Direct\n(b0)", "Short-CoT\n(b1)", "Difficulty\nRouter",
                 "Confidence/\nEarly-stop", "Unified\nValue Xfer",
                 "Ours:\nTiny-Cal"]
METHOD_COLORS = [C["gray"], C["purple"], C["orange"], C["gold"],
                 C["navy"],  C["green"]]


# ═══════════════════════════════════════════════════════════════════════════
# FIG 01 — Source Composition Effect
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 01: source composition")
fig, ax = plt.subplots(figsize=(4.2, 3.2))

colors_sc = [C["coral"], C["orange"], C["teal"]]
xs = np.arange(3)
errs_lo = [SRC_COMP["utility"][i] - SRC_COMP["ci_lo"][i] for i in range(3)]
errs_hi = [SRC_COMP["ci_hi"][i] - SRC_COMP["utility"][i] for i in range(3)]

bars = ax.bar(xs, SRC_COMP["utility"], width=0.55,
              color=colors_sc, edgecolor="white", linewidth=0.5,
              yerr=[errs_lo, errs_hi], capsize=4, error_kw=dict(ecolor="#555555", lw=1.2))

ax.set_xticks(xs)
ax.set_xticklabels(SRC_COMP["labels"], fontsize=8.5)
ax.set_ylabel("Mean Utility (↑ better)")
ax.set_title("Source Composition Effect\n(target environments T1+T2+T4+T5)", pad=8)
ax.axhline(0, color="black", lw=0.8, ls="--", alpha=0.4)

for x, y, label in zip(xs, SRC_COMP["utility"], SRC_COMP["labels"]):
    va = "top" if y < 0 else "bottom"
    offset = -0.004 if y < 0 else 0.004
    ax.text(x, y + offset, f"{y:+.4f}", ha="center", va=va, fontsize=7.5, fontweight="bold")

ax.text(2, SRC_COMP["utility"][2] - 0.006,
        "S1+S2 best\n(p=0.113 vs S2-only)", ha="center", va="top", fontsize=6.5, color=C["navy"],
        style="italic")

ax.set_ylim(-0.135, 0.01)
fig.tight_layout()
save(fig, "fig01_source_composition")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 02 — Target Taxonomy Scatter
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 02: target taxonomy")
fig, ax = plt.subplots(figsize=(5.2, 3.8))

CEIL_LINE = CEILING_THRESHOLD

for env_d in TAXONOMY:
    color = C["teal"] if env_d["label"] == "b1_capture" else C["coral"]
    marker = "^" if env_d["label"] == "b1_capture" else "o"
    ax.scatter(env_d["oracle_b0"], env_d["delta_u"],
               c=color, marker=marker, s=90, zorder=5,
               edgecolors="white", linewidths=0.8)
    offsets = {
        "T1": (-0.045, 0.002), "T2": (0.005, 0.002),
        "T4": (0.012, 0.004),  "T5": (-0.03, -0.010),
        "T6": (0.005, 0.002),  "T7": (-0.045, 0.003),
        "T8": (-0.045, -0.010),
    }
    dx, dy = offsets.get(env_d["env"], (0.01, 0.002))
    ax.annotate(env_d["env"], (env_d["oracle_b0"], env_d["delta_u"]),
                xytext=(env_d["oracle_b0"] + dx, env_d["delta_u"] + dy),
                fontsize=7.5, color=C["dark"], ha="center")

ax.axvline(CEIL_LINE, color=C["navy"], lw=1.5, ls="--", alpha=0.8,
           label=f"Ceiling threshold α*(b0)={CEIL_LINE}")
ax.axhline(0.0, color="black", lw=0.8, ls="-", alpha=0.3)

ax.fill_betweenx(ax.get_ylim() if ax.get_ylim()[0] != ax.get_ylim()[1] else [-0.22, 0.14],
                  CEIL_LINE, 1.02, color=C["navy"], alpha=0.06,
                  label="Ceiling regime (Prop. 3)")

ax.set_xlabel("α(b0) — fraction of examples where b0 is optimal")
ax.set_ylabel("Δu = u(b1) − u(b0)")
ax.set_title("Target Environment Taxonomy:\nb1-capture vs. b0-fallback", pad=8)

legend_elems = [
    mpatches.Patch(color=C["teal"],  label="b1-capture (T4)"),
    mpatches.Patch(color=C["coral"], label="b0-fallback (T1,T2,T5,T6,T7,T8)"),
    Line2D([0],[0], color=C["navy"], lw=1.5, ls="--", label=f"Ceiling α*(b0)={CEIL_LINE}"),
]
ax.legend(handles=legend_elems, loc="upper left", fontsize=7.5)

ax.set_xlim(0.54, 1.02)
ax.set_ylim(-0.14, 0.16)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))
fig.tight_layout()
save(fig, "fig02_target_taxonomy")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 03 — Mixture Penalty
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 03: mixture penalty")
fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.4), sharey=False)

for ax, prot_key, prot_label in zip(axes, ["holdout", "mixed"], ["Holdout Protocol", "Mixed Protocol"]):
    d = MIX_PEN[prot_key]
    methods = ["Per-env\nOracle", "Best Unified\n(ours)"]
    utils = [d["oracle_u"], d["unified_u"]]
    colors = [C["green"], C["navy"]]

    xs = np.array([0, 1])
    bars = ax.bar(xs, utils, width=0.52, color=colors, edgecolor="white", linewidth=0.5)

    # annotate bar values
    for x, u in zip(xs, utils):
        va = "bottom" if u >= 0 else "top"
        ax.text(x, u + (0.002 if u >= 0 else -0.002), f"{u:+.4f}",
                ha="center", va=va, fontsize=7.5, fontweight="bold")

    # draw gap annotation
    y_top = max(utils) + 0.003
    ax.annotate("", xy=(1, d["unified_u"]), xytext=(1, d["oracle_u"]),
                arrowprops=dict(arrowstyle="<->", color=C["coral"], lw=1.5))
    ax.text(1.15, (d["oracle_u"] + d["unified_u"]) / 2,
            f"gap={d['gap_u']:.4f}\n[{d['gap_lo_u']:.4f},{d['gap_hi_u']:.4f}]\np={d['pval']:.1e}",
            ha="left", va="center", fontsize=6.5, color=C["coral"])

    ax.set_xticks(xs)
    ax.set_xticklabels(methods, fontsize=8.5)
    ax.set_ylabel("Mean Utility (↑ better)")
    ax.set_title(f"{prot_label}\n(Mixture Penalty, Prop. 1)", pad=6)
    ax.axhline(0, color="black", lw=0.6, ls="--", alpha=0.3)
    ax.set_xlim(-0.5, 1.7)

fig.suptitle("Mixture Penalty: Unified Policy Incurs Irreducible Cost\n"
             "vs. Per-Environment Oracle", fontsize=10, y=1.02)
fig.tight_layout()
save(fig, "fig03_mixture_penalty")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 04 — SASC k-Shot Calibration
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 04: SASC k-shot calibration")
fig, ax = plt.subplots(figsize=(5.5, 3.6))

ks = np.array(CAL_KS)

def plot_protocol(ax, ks, gains, lo, hi, color, label, marker):
    ax.fill_between(ks, lo, hi, alpha=0.18, color=color)
    ax.plot(ks, gains, color=color, marker=marker, markersize=6,
            linewidth=1.8, label=label, zorder=4)
    ax.errorbar(ks, gains,
                yerr=[np.array(gains)-np.array(lo), np.array(hi)-np.array(gains)],
                fmt="none", ecolor=color, alpha=0.5, capsize=3, lw=1)

plot_protocol(ax, ks, CAL_H_GAIN, CAL_H_LO, CAL_H_HI,
              C["navy"], "Holdout Protocol", "o")
plot_protocol(ax, ks, CAL_M_GAIN, CAL_M_LO, CAL_M_HI,
              C["teal"], "Mixed Protocol",   "s")

ax.axvline(8, color="#888888", lw=1.2, ls=":", alpha=0.8)
ax.text(8.5, 0.004, "k=8\n(recommended)", ha="left", va="bottom", fontsize=7, color="#555555")

ax.set_xlabel("Calibration sample size k")
ax.set_ylabel("Utility gain vs. best-unified (↑ better)")
ax.set_title("SASC Calibration Gain vs. Sample Size k\n(pool-2, 50 random seeds each)", pad=8)
ax.legend(loc="lower right")
ax.set_xticks(ks)
ax.set_ylim(-0.01, 0.055)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
fig.tight_layout()
save(fig, "fig04_sasc_calibration")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 05 — Log-prob Failure (5 subplots, redesigned)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 05: log-prob failure summary")
fig, ax = plt.subplots(figsize=(6.5, 3.2))

envs_lp = list(LOGPROB.keys())
mean_lps = [LOGPROB[e]["mean_lp"]  for e in envs_lp]
mean_dus = [LOGPROB[e]["mean_du"]  for e in envs_lp]
rs       = [LOGPROB[e]["pearson_r"] for e in envs_lp]

xs = np.arange(len(envs_lp))
width = 0.35

# ΔLP bars (always positive)
b1 = ax.bar(xs - width/2, mean_lps, width, label="Mean ΔLP (b1−b0)",
            color=C["navy"], alpha=0.85, edgecolor="white")
# Δu bars
colors_du = [C["teal"] if d > 0 else C["coral"] for d in mean_dus]
b2 = ax.bar(xs + width/2, mean_dus, width, label="Mean Δu (b1−b0)",
            color=colors_du, alpha=0.85, edgecolor="white")

# Pearson r as line on twin axis
ax2 = ax.twinx()
ax2.plot(xs, rs, "D--", color=C["orange"], ms=6, lw=1.5, label="Pearson r(ΔLP, Δu)", zorder=5)
ax2.axhline(0, color="#aaaaaa", lw=0.8, ls=":")
ax2.set_ylabel("Pearson r (ΔLP vs. Δu)", color=C["orange"])
ax2.tick_params(axis="y", colors=C["orange"])
ax2.set_ylim(-0.55, 0.55)
ax2.spines["right"].set_visible(True)

ax.set_xticks(xs)
ax.set_xticklabels([LOGPROB[e]["label"] for e in envs_lp], fontsize=7, rotation=12, ha="right")
ax.set_ylabel("Mean Value")
ax.axhline(0, color="black", lw=0.6, ls="--", alpha=0.4)
ax.set_title("Log-prob Proxy Failure in Accuracy-Floor Regime\nΔLP biased positive (entropy gap) but Δu negative in 4/5 envs", pad=8)

lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc="lower left", fontsize=7)
fig.tight_layout()
save(fig, "fig05_logprob_failure_summary")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 06 — Broad Benchmark: Δu heatmap (task × model)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 06: broad benchmark Δu heatmap")
fig, ax = plt.subplots(figsize=(5.5, 3.2))

delta_u_matrix = np.zeros((len(BENCH_MODELS), len(BENCH_TASKS)))
for mi, m in enumerate(BENCH_MODELS):
    for ti, t in enumerate(BENCH_TASKS):
        key = f"{t}::{m}"
        if key in BENCH_DATA:
            d  = BENCH_DATA[key]["Short-CoT"]["utility"]
            b0 = BENCH_DATA[key]["Direct"]["utility"]
            delta_u_matrix[mi, ti] = d - b0

vmax = max(abs(delta_u_matrix.min()), abs(delta_u_matrix.max())) * 1.05
im = ax.imshow(delta_u_matrix, cmap="RdYlGn", vmin=-vmax, vmax=vmax, aspect="auto")
plt.colorbar(im, ax=ax, fraction=0.03, pad=0.02, label="Δu = u(b1)−u(b0)")

ax.set_xticks(range(len(BENCH_TASKS)))
ax.set_yticks(range(len(BENCH_MODELS)))
ax.set_xticklabels(TASK_LABELS, fontsize=8)
ax.set_yticklabels(MODEL_LABELS, fontsize=8)
ax.set_title("b1-Capture vs. b0-Fallback Across Models and Tasks\n(green = b1-capture, red = b0-fallback)", pad=8)

for mi in range(len(BENCH_MODELS)):
    for ti in range(len(BENCH_TASKS)):
        val = delta_u_matrix[mi, ti]
        txt_color = "white" if abs(val) > 0.12 else "black"
        sym = "▲" if val > 0 else "▼"
        ax.text(ti, mi, f"{sym}\n{val:+.3f}", ha="center", va="center",
                fontsize=7, color=txt_color, fontweight="bold")

fig.tight_layout()
save(fig, "fig06_task_model_heatmap")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 07 — Broad Benchmark: Method Comparison (all 3 models)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 07: broad benchmark method comparison")
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.5), sharey=True)

for ax, model, model_label in zip(axes, BENCH_MODELS, MODEL_LABELS):
    n_methods = len(BENCH_METHODS)
    n_tasks   = len(BENCH_TASKS)
    xs = np.arange(n_tasks)
    width = 0.13
    offsets = np.linspace(-(n_methods-1)*width/2, (n_methods-1)*width/2, n_methods)

    for j, (meth, meth_short, col) in enumerate(zip(BENCH_METHODS, METHOD_SHORT, METHOD_COLORS)):
        utils = []
        for t in BENCH_TASKS:
            key = f"{t}::{model}"
            if key in BENCH_DATA and meth in BENCH_DATA[key]:
                utils.append(BENCH_DATA[key][meth]["utility"])
            else:
                utils.append(float("nan"))
        lw = 1.2 if meth == "Ours: Tiny Calibration" else 0.4
        ec = C["dark"] if meth == "Ours: Tiny Calibration" else "white"
        ax.bar(xs + offsets[j], utils, width, color=col, edgecolor=ec,
               linewidth=lw, label=meth_short if ax == axes[0] else "")

    ax.set_xticks(xs)
    ax.set_xticklabels(TASK_LABELS, fontsize=7.5, rotation=20, ha="right")
    ax.set_title(model_label, pad=6)
    ax.axhline(0, color="black", lw=0.6, ls="--", alpha=0.3)
    if ax == axes[0]:
        ax.set_ylabel("Mean Utility")

# shared legend
handles = [mpatches.Patch(color=c, label=l) for c, l in zip(METHOD_COLORS, METHOD_SHORT)]
fig.legend(handles=handles, loc="lower center", ncol=6, fontsize=7,
           bbox_to_anchor=(0.5, -0.08))
fig.suptitle("Method Comparison: Utility Across Tasks and Models", fontsize=10, y=1.01)
fig.tight_layout()
save(fig, "fig07_broad_benchmark_methods")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 08 — Environment Performance Summary (main protocol)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 08: environment summary")
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.4))

ax_u, ax_du = axes
envs = [e["env"] for e in TAXONOMY]
u_b0 = [e["utility_b0"] for e in TAXONOMY]
u_b1 = [e["utility_b1"] for e in TAXONOMY]
du   = [e["delta_u"]    for e in TAXONOMY]
labels = [e["label"]     for e in TAXONOMY]

xs = np.arange(len(envs))
w = 0.35
colors_bar = [C["teal"] if l == "b1_capture" else C["coral"] for l in labels]

# Left: u(b0) vs u(b1)
bars0 = ax_u.bar(xs - w/2, u_b0, w, color=C["navy"],  alpha=0.75,
                  label="u(b0) always_b0", edgecolor="white")
bars1 = ax_u.bar(xs + w/2, u_b1, w, color=C["teal"], alpha=0.75,
                  label="u(b1) always_b1", edgecolor="white")
ax_u.set_xticks(xs)
ax_u.set_xticklabels(envs, fontsize=9)
ax_u.set_ylabel("Mean Utility")
ax_u.set_title("Per-Environment Policy Utilities\n(main protocol)", pad=6)
ax_u.axhline(0, color="black", lw=0.6, ls="--", alpha=0.4)
ax_u.legend(fontsize=7.5)

# Right: Δu = u(b1) - u(b0)
ax_du.bar(xs, du, color=colors_bar, edgecolor="white", linewidth=0.5)
ax_du.axhline(0, color="black", lw=1.0, ls="--", alpha=0.6)
ax_du.set_xticks(xs)
ax_du.set_xticklabels(envs, fontsize=9)
ax_du.set_ylabel("Δu = u(b1) − u(b0)")
ax_du.set_title("Budget Transfer Gain per Environment\n(teal=b1-capture, coral=b0-fallback)", pad=6)

for x, d, lbl in zip(xs, du, labels):
    va = "bottom" if d >= 0 else "top"
    offset = 0.002 if d >= 0 else -0.002
    sym = "✓" if lbl == "b1_capture" else "✗"
    ax_du.text(x, d + offset, sym, ha="center", va=va, fontsize=9,
               color=C["teal"] if lbl == "b1_capture" else C["coral"])

fig.tight_layout()
save(fig, "fig08_env_performance_summary")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 09 — Calibration Convergence Comparison (k vs. regret reduction)
# ═══════════════════════════════════════════════════════════════════════════
# Using utility gain data; also compare to best fixed budget baseline
print("Fig 09: calibration convergence")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.0, 3.4), sharey=False)

for ax, ks, gains, lo, hi, prot, color in [
    (ax1, CAL_KS, CAL_H_GAIN, CAL_H_LO, CAL_H_HI, "Holdout",  C["navy"]),
    (ax2, CAL_KS, CAL_M_GAIN, CAL_M_LO, CAL_M_HI, "Mixed",    C["teal"]),
]:
    ks_arr = np.array(ks)
    gains_arr = np.array(gains)
    lo_arr = np.array(lo)
    hi_arr = np.array(hi)

    ax.fill_between(ks_arr, lo_arr, hi_arr, alpha=0.20, color=color)
    ax.plot(ks_arr, gains_arr, "o-", color=color, lw=2, ms=6, label="SASC (pool-2)", zorder=5)
    ax.errorbar(ks_arr, gains_arr,
                yerr=[gains_arr-lo_arr, hi_arr-gains_arr],
                fmt="none", ecolor=color, alpha=0.45, capsize=3, lw=1)

    ax.axvline(8, color="#888", lw=1.2, ls=":", alpha=0.7)
    ax.text(8.4, max(gains)*0.05, "k=8", ha="left", fontsize=7.5, color="#555")

    ax.axhline(0, color="black", lw=0.7, ls="--", alpha=0.4)
    ax.set_xlabel("k (calibration samples per environment)")
    ax.set_ylabel("Utility gain vs. best-unified")
    ax.set_title(f"{prot} Protocol", pad=6)
    ax.set_xticks(ks)
    ax.set_ylim(-0.012, max(hi_arr) + 0.008)
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))

    # Annotate k=8 gain
    gain_k8 = gains[ks.index(8)]
    ax.annotate(f"+{gain_k8:.4f}\n(k=8)", xy=(8, gain_k8),
                xytext=(12, gain_k8 * 0.6),
                arrowprops=dict(arrowstyle="->", color=color, lw=1),
                fontsize=7, color=color)

fig.suptitle("SASC Calibration Convergence with 95% CI (50 seeds)", fontsize=10, y=1.02)
fig.tight_layout()
save(fig, "fig09_calibration_convergence")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 10 — Ceiling Boundary: α(b0) vs Δu scatter, all data points
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 10: ceiling boundary illustration")
fig, ax = plt.subplots(figsize=(5.5, 3.8))

# Main protocol environments
for e in TAXONOMY:
    color = C["teal"] if e["label"] == "b1_capture" else C["coral"]
    marker = "^" if e["label"] == "b1_capture" else "o"
    ax.scatter(e["oracle_b0"], e["delta_u"],
               c=color, marker=marker, s=100, zorder=6,
               edgecolors=C["dark"], linewidths=0.8, label=None)
    ax.annotate(e["env"], (e["oracle_b0"], e["delta_u"]),
                xytext=(e["oracle_b0"] + 0.01, e["delta_u"] + 0.005),
                fontsize=7.5, color=C["dark"])

# Broad benchmark environments as smaller dots
for m in BENCH_MODELS:
    for t, tlabel in zip(BENCH_TASKS, TASK_LABELS):
        key = f"{t}::{m}"
        if key not in BENCH_DATA:
            continue
        b0_u = BENCH_DATA[key]["Direct"]["utility"]
        b1_u = BENCH_DATA[key]["Short-CoT"]["utility"]
        du = b1_u - b0_u
        # oracle_b0 proxy: fraction of examples best budget is b0
        # Use fallback_safe from Direct as proxy (fraction where Direct >= Short-CoT)
        oracle_b0_proxy = BENCH_DATA[key]["Direct"].get("fallback_safe", 0.5)
        color = C["teal"] if du > 0 else C["coral"]
        ax.scatter(oracle_b0_proxy, du, c=color, marker="x",
                   s=35, alpha=0.6, linewidths=1.2, zorder=4)

ax.axvline(CEILING_THRESHOLD, color=C["navy"], lw=1.8, ls="--",
           label=f"Ceiling threshold α*(b0)={CEILING_THRESHOLD}")
ax.axhline(0, color="black", lw=0.8, ls="-", alpha=0.3)

ax.fill_betweenx([-0.40, 0.40], CEILING_THRESHOLD, 1.02,
                  color=C["navy"], alpha=0.05, label="Ceiling regime")
ax.fill_betweenx([-0.40, 0.0], 0.0, CEILING_THRESHOLD,
                  color=C["coral"], alpha=0.05, label="b0-fallback (floor regime)")
ax.fill_betweenx([0.0, 0.40], 0.0, CEILING_THRESHOLD,
                  color=C["teal"], alpha=0.05, label="b1-capture regime")

ax.set_xlabel("α(b0) — fraction of examples where b0 is optimal")
ax.set_ylabel("Δu = u(b1) − u(b0)")
ax.set_title("Ceiling Boundary: Two-Regime Taxonomy\n(▲ main protocol, × broad benchmark)", pad=8)
ax.set_xlim(-0.05, 1.08)
ax.set_ylim(-0.40, 0.40)

legend_elems = [
    mpatches.Patch(color=C["teal"],  label="b1-capture"),
    mpatches.Patch(color=C["coral"], label="b0-fallback"),
    Line2D([0],[0], color=C["navy"], lw=1.8, ls="--", label=f"Ceiling α*(b0)={CEILING_THRESHOLD}"),
    Line2D([0],[0], marker="^", color="w", markerfacecolor=C["dark"], ms=8, label="Main protocol"),
    Line2D([0],[0], marker="x", color=C["dark"], ms=6, lw=1.2, label="Broad benchmark"),
]
ax.legend(handles=legend_elems, loc="upper left", fontsize=7, ncol=1)
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f"))
fig.tight_layout()
save(fig, "fig10_ceiling_boundary")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 11 — Source Signal: q_S composition
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 11: source signal collapse")
fig, ax = plt.subplots(figsize=(4.5, 3.2))

# Source signal data from paper: S1 collapsed (q_S=0.07), S2 healthy (q_S=0.43)
sources = ["S1 (collapsed)", "S2 (healthy)"]
qs = [0.070, 0.434]
colors_s = [C["coral"], C["teal"]]
xs_s = np.arange(2)

bars_s = ax.bar(xs_s, qs, width=0.45, color=colors_s, edgecolor="white", linewidth=0.5)
ax.axhline(0.5, color=C["navy"], lw=1.5, ls="--", label="q_S = 0.5 (threshold)")
ax.axhline(0.0, color="black", lw=0.6, alpha=0.3)

for x, q, c in zip(xs_s, qs, colors_s):
    ax.text(x, q + 0.015, f"{q:.3f}", ha="center", va="bottom", fontsize=9,
            fontweight="bold", color=c)

ax.text(0, qs[0] / 2, "Source Signal\nCollapse", ha="center", va="center",
        fontsize=8, color="white", fontweight="bold")
ax.text(1, qs[1] / 2, "Signal\nHealthy", ha="center", va="center",
        fontsize=8, color="white", fontweight="bold")

ax.set_xticks(xs_s)
ax.set_xticklabels(sources, fontsize=9)
ax.set_ylabel("q_S = b1-selection rate on source")
ax.set_title("Source Signal Collapse (Prop. 2)\nq_S < 0.5 → router degenerates to always_b0", pad=8)
ax.legend(fontsize=8)
ax.set_ylim(0, 0.62)
fig.tight_layout()
save(fig, "fig11_source_signal_collapse")


# ═══════════════════════════════════════════════════════════════════════════
# FIG 12 — Full Method Comparison: regret (bar chart, 28 environments)
# ═══════════════════════════════════════════════════════════════════════════
print("Fig 12: method comparison regret overview")
fig, ax = plt.subplots(figsize=(7.5, 3.8))

# Aggregate mean regret from broad benchmark (15 envs), averaged over all tasks×models
method_names = ["Direct\n(b0)", "Short-CoT\n(b1)", "Difficulty\nRouter",
                "Confidence/\nEarly-stop", "Unified\nValue Xfer", "Ours:\nTiny-Cal"]
bench_methods_key = ["Direct", "Short-CoT", "Difficulty Router",
                     "Confidence / Early-stop", "Unified Value Transfer",
                     "Ours: Tiny Calibration"]

agg_regrets = []
agg_utils   = []
for mkey in bench_methods_key:
    regs, utils = [], []
    for m in BENCH_MODELS:
        for t in BENCH_TASKS:
            key = f"{t}::{m}"
            if key in BENCH_DATA and mkey in BENCH_DATA[key]:
                regs.append(BENCH_DATA[key][mkey]["regret"])
                utils.append(BENCH_DATA[key][mkey]["utility"])
    agg_regrets.append(np.mean(regs) if regs else float("nan"))
    agg_utils.append(np.mean(utils)  if utils else float("nan"))

xs_m = np.arange(len(method_names))
colors_m = METHOD_COLORS.copy()
ec_list = [C["dark"] if k == "Ours: Tiny Calibration" else "white" for k in bench_methods_key]
lw_list = [1.5 if k == "Ours: Tiny Calibration" else 0.5 for k in bench_methods_key]

bars_m = ax.bar(xs_m, agg_regrets, width=0.52, color=colors_m,
                edgecolor=ec_list, linewidth=lw_list)
for x, r in zip(xs_m, agg_regrets):
    ax.text(x, r + 0.003, f"{r:.3f}", ha="center", va="bottom", fontsize=8, fontweight="bold")

ax.set_xticks(xs_m)
ax.set_xticklabels(method_names, fontsize=8)
ax.set_ylabel("Mean Regret (↓ better)")
ax.set_title("Average Regret Across 15 Broad-Benchmark Environments\n"
             "(3 models × 5 tasks, target-only labeled evaluation)", pad=8)
ax.set_ylim(0, max(agg_regrets) * 1.18)
fig.tight_layout()
save(fig, "fig12_method_comparison_regret")


print("\nAll figures saved to:", OUT)
print("Total figures:", 12)
