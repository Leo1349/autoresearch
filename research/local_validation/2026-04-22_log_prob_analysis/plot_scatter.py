"""Generate log_prob vs utility scatter figure for paper appendix.

Reads per_example_scatter.jsonl and per_env_summary.json from the same directory.
Outputs: fig_logprob_scatter.pdf  and  fig_logprob_scatter.png
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

HERE = Path(__file__).resolve().parent
SCATTER = HERE / "per_example_scatter.jsonl"
SUMMARY = HERE / "per_env_summary.json"

ENVS = ["S2", "T4", "T6", "T7", "T8"]
ENV_LABEL = {
    "S2": "S2  (source, b0-fallback)",
    "T4": "T4  (Qwen2.5-3B, b1-capture)",
    "T6": "T6  (Mistral-7B, b0-fallback)",
    "T7": "T7  (Mistral-7B, b0-fallback)",
    "T8": "T8  (Qwen2.5-1.5B, b0-fallback)",
}
B1_CAPTURE = {"T4"}  # the only b1-capture env

# Load
rows = {env: [] for env in ENVS}
with SCATTER.open("r", encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        rows[r["env"]].append(r)

with SUMMARY.open("r", encoding="utf-8") as f:
    summary = json.load(f)

# Plot
fig, axes = plt.subplots(1, 5, figsize=(14, 3.0), sharey=False)
plt.rcParams.update({"font.size": 8})

for ax, env in zip(axes, ENVS):
    data = rows[env]
    lp = np.array([r["lp_diff"] for r in data])
    du = np.array([r["util_diff"] for r in data])

    # Color: green if Δu > 0 (b1 helps), red if Δu ≤ 0
    colors = np.where(du > 0, "#2ca02c", "#d62728")
    alpha = 0.25
    ax.scatter(lp, du, c=colors, s=6, alpha=alpha, linewidths=0)

    # Mean lines
    mean_lp = summary[env]["mean_lp_diff_b1_minus_b0"]
    mean_du = summary[env]["mean_util_diff_b1_minus_b0"]
    pearson_r = summary[env]["pearson_r(lp_diff, util_diff)"]
    ax.axvline(mean_lp, color="#1f77b4", lw=1.5, linestyle="--", label=f"mean ΔLP={mean_lp:+.3f}")
    ax.axhline(mean_du, color="#ff7f0e", lw=1.5, linestyle=":", label=f"mean Δu={mean_du:+.3f}")
    ax.axhline(0, color="black", lw=0.5, alpha=0.4)
    ax.axvline(0, color="black", lw=0.5, alpha=0.4)

    # Correlation line (optional regression)
    m, b = np.polyfit(lp, du, 1)
    x_range = np.linspace(lp.min(), lp.max(), 100)
    ax.plot(x_range, m * x_range + b, "k-", lw=0.8, alpha=0.5)

    ax.set_title(ENV_LABEL[env], fontsize=7.5, pad=3)
    ax.set_xlabel("ΔLP (log-prob b1−b0)", fontsize=7)
    if env == "S2":
        ax.set_ylabel("Δu (utility b1−b0)", fontsize=7)

    # Annotate
    xr = ax.get_xlim()
    yr = ax.get_ylim()
    ann_x = xr[0] + 0.03 * (xr[1] - xr[0])
    ann_y = yr[1] - 0.06 * (yr[1] - yr[0])
    ax.text(ann_x, ann_y, f"r={pearson_r:+.3f}", fontsize=7, color="#555555", va="top")

# Legend (shared)
patch_green = mpatches.Patch(color="#2ca02c", label="Δu > 0 (b1 helps)")
patch_red   = mpatches.Patch(color="#d62728", label="Δu ≤ 0 (b0 preferred)")
line_blue   = plt.Line2D([0], [0], color="#1f77b4", lw=1.5, linestyle="--", label="mean ΔLP")
line_orange = plt.Line2D([0], [0], color="#ff7f0e", lw=1.5, linestyle=":",  label="mean Δu")
fig.legend(
    handles=[patch_green, patch_red, line_blue, line_orange],
    loc="lower center",
    ncol=4,
    fontsize=7.5,
    frameon=True,
    bbox_to_anchor=(0.5, -0.08),
)

fig.suptitle(
    "Log-probability difference (ΔLP) vs utility difference (Δu) per example\n"
    "Mean ΔLP > 0 in all 5 envs, but mean Δu < 0 in 4/5; correlation is negative for b0-fallback targets",
    fontsize=8,
    y=1.02,
)

plt.tight_layout(rect=[0, 0.04, 1, 1])

out_pdf = HERE / "fig_logprob_scatter.pdf"
out_png = HERE / "fig_logprob_scatter.png"
fig.savefig(out_pdf, bbox_inches="tight", dpi=150)
fig.savefig(out_png, bbox_inches="tight", dpi=150)
print(f"saved → {out_pdf}")
print(f"saved → {out_png}")
