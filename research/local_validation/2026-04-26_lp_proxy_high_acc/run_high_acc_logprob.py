"""Phase F: high-accuracy-regime log-probability proxy check.

The 2026-04-24 plan asks for a focused T4 / S2 analysis that reuses existing
raw pilot artifacts and writes parseable outputs:

- correlation.csv
- scatter.pdf

This script consumes the already parsed 2026-04-22 log-prob scatter artifacts
and materializes the Phase-F directory without re-running remote inference.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[3]
SRC_DIR = ROOT / "research" / "local_validation" / "2026-04-22_log_prob_analysis"
OUT_DIR = ROOT / "research" / "local_validation" / "2026-04-26_lp_proxy_high_acc"
ENVS = ("S2", "T4")


def _load_rows() -> dict[str, list[dict[str, object]]]:
    rows = {env: [] for env in ENVS}
    with (SRC_DIR / "per_example_scatter.jsonl").open("r", encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            row = json.loads(line)
            env = str(row.get("env", ""))
            if env in rows:
                rows[env].append(row)
    return rows


def _pearson(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 2 or float(np.std(x)) == 0.0 or float(np.std(y)) == 0.0:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1])


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = _load_rows()
    summary = json.loads((SRC_DIR / "per_env_summary.json").read_text(encoding="utf-8"))

    corr_path = OUT_DIR / "correlation.csv"
    with corr_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "env",
                "n",
                "mean_lp_diff",
                "mean_util_diff",
                "pearson_r",
                "abs_pearson_r",
                "sign_alignment_rate",
                "fraction_lp_diff_positive",
                "fraction_util_diff_positive",
                "lp_proxy_utility",
                "best_unified_utility",
                "gain_vs_best_unified",
                "strict_threshold_pass_abs_r_lt_0_15",
                "proxy_effective_r_gt_0_4",
            ],
        )
        writer.writeheader()
        for env in ENVS:
            env_summary = summary[env]
            r = float(env_summary["pearson_r(lp_diff, util_diff)"])
            policies = env_summary["policy_utilities"]
            writer.writerow(
                {
                    "env": env,
                    "n": int(env_summary["n_examples"]),
                    "mean_lp_diff": f"{float(env_summary['mean_lp_diff_b1_minus_b0']):.6f}",
                    "mean_util_diff": f"{float(env_summary['mean_util_diff_b1_minus_b0']):.6f}",
                    "pearson_r": f"{r:.6f}",
                    "abs_pearson_r": f"{abs(r):.6f}",
                    "sign_alignment_rate": f"{float(env_summary['sign_alignment_rate']):.6f}",
                    "fraction_lp_diff_positive": f"{float(env_summary['fraction_lp_diff_positive']):.6f}",
                    "fraction_util_diff_positive": f"{float(env_summary['fraction_util_diff_positive']):.6f}",
                    "lp_proxy_utility": f"{float(policies['lp_proxy(pick_b1_if_lp_diff>0)']):.6f}",
                    "best_unified_utility": f"{float(policies['best_unified']):.6f}",
                    "gain_vs_best_unified": f"{float(policies['gain_vs_best_unified']):.6f}",
                    "strict_threshold_pass_abs_r_lt_0_15": str(abs(r) < 0.15).lower(),
                    "proxy_effective_r_gt_0_4": str(abs(r) > 0.4).lower(),
                }
            )

    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.4), sharey=True)
    for ax, env in zip(axes, ENVS):
        data = rows[env]
        lp = np.array([float(row["lp_diff"]) for row in data], dtype=float)
        du = np.array([float(row["util_diff"]) for row in data], dtype=float)
        colors = np.where(du > 0, "#059669", "#DC2626")
        ax.scatter(lp, du, c=colors, s=10, alpha=0.26, linewidths=0)
        ax.axhline(0.0, color="#0F172A", lw=0.8, alpha=0.4)
        ax.axvline(0.0, color="#0F172A", lw=0.8, alpha=0.4)
        ax.axvline(lp.mean(), color="#2563EB", lw=1.2, ls="--")
        ax.axhline(du.mean(), color="#F97316", lw=1.2, ls=":")
        m, b = np.polyfit(lp, du, 1)
        x_grid = np.linspace(float(lp.min()), float(lp.max()), 100)
        ax.plot(x_grid, m * x_grid + b, color="#111827", lw=0.9, alpha=0.55)
        r = _pearson(lp, du)
        gain = float(summary[env]["policy_utilities"]["gain_vs_best_unified"])
        ax.set_title(f"{env}: r={r:+.3f}, proxy gain={gain:+.3f}", fontsize=9)
        ax.set_xlabel("LP diff: log_prob(b1) - log_prob(b0)")
        ax.grid(True, color="#E2E8F0", linewidth=0.6)
    axes[0].set_ylabel("Utility diff: u(b1) - u(b0)")
    fig.suptitle("Phase F: high-accuracy-regime log-prob proxy check", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "scatter.pdf", bbox_inches="tight", dpi=300)
    fig.savefig(OUT_DIR / "scatter.png", bbox_inches="tight", dpi=300)
    plt.close(fig)

    report = [
        "# Phase F High-Accuracy Log-Prob Proxy Check",
        "",
        "Source artifacts: `research/local_validation/2026-04-22_log_prob_analysis/`.",
        "",
        "| Env | Pearson r | |r|<0.15? | LP-proxy gain vs best unified | Interpretation |",
        "|---|---:|---:|---:|---|",
    ]
    for env in ENVS:
        env_summary = summary[env]
        r = float(env_summary["pearson_r(lp_diff, util_diff)"])
        gain = float(env_summary["policy_utilities"]["gain_vs_best_unified"])
        interp = "small correlation, proxy still loses utility"
        if abs(r) >= 0.15:
            interp = "weak but above strict threshold; proxy still loses utility"
        report.append(
            f"| {env} | {r:+.3f} | {str(abs(r) < 0.15).lower()} | {gain:+.4f} | {interp} |"
        )
    report.extend(
        [
            "",
            "Conclusion: the strict |r|<0.15 success threshold is not met on S2/T4,",
            "but both environments remain far below the `r>0.4` success/failure-mode",
            "boundary for an effective proxy, and the LP-based policy loses utility",
            "against the best unified pool2 baseline in both cases.",
            "",
        ]
    )
    (OUT_DIR / "summary.md").write_text("\n".join(report), encoding="utf-8")
    print(f"wrote {corr_path}")
    print(f"wrote {OUT_DIR / 'scatter.pdf'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
