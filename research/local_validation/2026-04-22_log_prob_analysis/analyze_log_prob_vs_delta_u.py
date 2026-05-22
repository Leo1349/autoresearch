"""Task 3.2: For each environment (S2/T4/T6/T7/T8), analyze whether the
sign/magnitude of ΔLP = mean log_prob(b1) - mean log_prob(b0)
is informative about Δu (b1-b0).

Hypothesis (from v2 plan Prop. draft):
    In accuracy-floor regime, sign(ΔLP) is asymptotically independent of sign(Δα).

Outputs:
    - per_env_summary.json       aggregate statistics per environment
    - per_example_scatter.jsonl  per-example {env, example_id, lp_diff, correct_diff}
    - scatter_report.md          human-readable report (no matplotlib; ASCII)
"""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

COST_WEIGHT = 0.001

ENV_DIRS = {
    "S2": "2026-04-21_pilot_s2_qwen25_7b_instruct_vote_l256logprob",
    "T4": "2026-04-21_pilot_t4_qwen25_3b_instruct_vote_l256logprob",
    "T6": "2026-04-21_pilot_t6_mistral_7b_instruct_v03_vote_l256logprob",
    "T7": "2026-04-21_pilot_t7_mistral_7b_instruct_v03_vote_l256logprob",
    "T8": "2026-04-21_pilot_t8_qwen25_15b_instruct_vote_l256paperimprove",
}


def find_raw_jsonl(env_dir: Path) -> Path:
    candidates = [p for p in env_dir.glob("remote_*.jsonl") if ".labels." not in p.name]
    if not candidates:
        raise FileNotFoundError(f"no raw jsonl in {env_dir}")
    return candidates[0]


def pearson(xs: list[float], ys: list[float]) -> float | None:
    n = len(xs)
    if n < 2:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    denom_x = math.sqrt(sum((x - mx) ** 2 for x in xs))
    denom_y = math.sqrt(sum((y - my) ** 2 for y in ys))
    if denom_x == 0 or denom_y == 0:
        return None
    return num / (denom_x * denom_y)


def analyze_env(env: str, raw_path: Path) -> dict:
    per_example = defaultdict(dict)
    with raw_path.open("r", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            b = rec["budget"]
            ex = rec["example_id"]
            per_example[ex][b] = {
                "log_prob": float(rec.get("log_prob") or 0.0),
                "correct": bool(rec.get("correct")),
                "cost": float(rec.get("cost") or 0.0),
            }

    # collect per-example (lp_diff, correct_diff, util_diff) for b1 vs b0
    scatter_rows = []
    for ex, d in per_example.items():
        if "b0" not in d or "b1" not in d:
            continue
        b0, b1 = d["b0"], d["b1"]
        lp_diff = b1["log_prob"] - b0["log_prob"]
        correct_diff = int(b1["correct"]) - int(b0["correct"])
        util_diff = (int(b1["correct"]) - COST_WEIGHT * b1["cost"]) - (
            int(b0["correct"]) - COST_WEIGHT * b0["cost"]
        )
        scatter_rows.append(
            {
                "env": env,
                "example_id": ex,
                "lp_b0": b0["log_prob"],
                "lp_b1": b1["log_prob"],
                "lp_diff": lp_diff,
                "correct_b0": b0["correct"],
                "correct_b1": b1["correct"],
                "correct_diff": correct_diff,
                "util_diff": util_diff,
            }
        )

    n = len(scatter_rows)
    mean_lp_b0 = statistics.fmean(r["lp_b0"] for r in scatter_rows)
    mean_lp_b1 = statistics.fmean(r["lp_b1"] for r in scatter_rows)
    mean_lp_diff = mean_lp_b1 - mean_lp_b0
    mean_util_diff = statistics.fmean(r["util_diff"] for r in scatter_rows)

    # sign alignment: does sign(lp_diff) agree with sign(util_diff) per example?
    aligned = 0
    lp_pos = 0
    util_pos = 0
    for r in scatter_rows:
        if r["lp_diff"] > 0:
            lp_pos += 1
        if r["util_diff"] > 0:
            util_pos += 1
        if (r["lp_diff"] > 0 and r["util_diff"] > 0) or (
            r["lp_diff"] < 0 and r["util_diff"] < 0
        ):
            aligned += 1

    # Proxy selection rule: "pick b1 iff lp_diff > 0"
    #   compute unconditional baselines and proxy policy utility
    # under realized correctness (per-example):
    always_b0 = statistics.fmean(
        int(r["correct_b0"]) - COST_WEIGHT * (r.get("cost_b0") or 116) for r in scatter_rows
    )
    # Better: recompute using actual cost from d
    # Keep simple: use util_diff to compute
    always_b0_u = statistics.fmean(
        int(r["correct_b0"]) - COST_WEIGHT * (per_example[r["example_id"]]["b0"]["cost"])
        for r in scatter_rows
    )
    always_b1_u = statistics.fmean(
        int(r["correct_b1"]) - COST_WEIGHT * (per_example[r["example_id"]]["b1"]["cost"])
        for r in scatter_rows
    )
    proxy_picked_b1_utils = []
    for r in scatter_rows:
        if r["lp_diff"] > 0:
            u = int(r["correct_b1"]) - COST_WEIGHT * per_example[r["example_id"]]["b1"]["cost"]
        else:
            u = int(r["correct_b0"]) - COST_WEIGHT * per_example[r["example_id"]]["b0"]["cost"]
        proxy_picked_b1_utils.append(u)
    proxy_u = statistics.fmean(proxy_picked_b1_utils)
    best_unified = max(always_b0_u, always_b1_u)

    r_pearson = pearson(
        [x["lp_diff"] for x in scatter_rows], [x["util_diff"] for x in scatter_rows]
    )

    return {
        "environment": env,
        "n_examples": n,
        "mean_log_prob_b0": mean_lp_b0,
        "mean_log_prob_b1": mean_lp_b1,
        "mean_lp_diff_b1_minus_b0": mean_lp_diff,
        "mean_util_diff_b1_minus_b0": mean_util_diff,
        "pearson_r(lp_diff, util_diff)": r_pearson,
        "sign_alignment_rate": aligned / n if n else 0.0,
        "fraction_lp_diff_positive": lp_pos / n if n else 0.0,
        "fraction_util_diff_positive": util_pos / n if n else 0.0,
        "policy_utilities": {
            "always_b0": always_b0_u,
            "always_b1": always_b1_u,
            "best_unified": best_unified,
            "lp_proxy(pick_b1_if_lp_diff>0)": proxy_u,
            "gain_vs_best_unified": proxy_u - best_unified,
        },
        "scatter_rows": scatter_rows,
    }


def write_outputs(results: list[dict], out_dir: Path) -> None:
    summary = {env_result["environment"]: {k: v for k, v in env_result.items() if k != "scatter_rows"}
               for env_result in results}
    with (out_dir / "per_env_summary.json").open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    with (out_dir / "per_example_scatter.jsonl").open("w", encoding="utf-8") as f:
        for env_result in results:
            for r in env_result["scatter_rows"]:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    lines = [
        "# Log-Prob Proxy Scatter Analysis",
        "",
        "Data: 2026-04-21 remote pilot runs on 5 environments.",
        "Per-example: ΔLP = log_prob(b1) − log_prob(b0);  Δu = utility(b1) − utility(b0).",
        "",
        "## Per-environment statistics",
        "",
        "| Env | n | mean LP(b0) | mean LP(b1) | mean ΔLP | mean Δu | Pearson r(ΔLP,Δu) | sign-align | %ΔLP>0 | %Δu>0 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for s in results:
        r_p = s["pearson_r(lp_diff, util_diff)"]
        r_p_str = f"{r_p:+.3f}" if r_p is not None else "n/a"
        lines.append(
            f"| {s['environment']} | {s['n_examples']} "
            f"| {s['mean_log_prob_b0']:+.3f} | {s['mean_log_prob_b1']:+.3f} "
            f"| {s['mean_lp_diff_b1_minus_b0']:+.3f} | {s['mean_util_diff_b1_minus_b0']:+.3f} "
            f"| {r_p_str} "
            f"| {s['sign_alignment_rate']:.3f} "
            f"| {s['fraction_lp_diff_positive']:.3f} | {s['fraction_util_diff_positive']:.3f} |"
        )

    lines += [
        "",
        "## Policy utility (lp_proxy vs baselines)",
        "",
        "| Env | always_b0 | always_b1 | best_unified | lp_proxy | gain vs best_unified |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for s in results:
        p = s["policy_utilities"]
        lines.append(
            f"| {s['environment']} | {p['always_b0']:+.4f} | {p['always_b1']:+.4f} "
            f"| {p['best_unified']:+.4f} | {p['lp_proxy(pick_b1_if_lp_diff>0)']:+.4f} "
            f"| {p['gain_vs_best_unified']:+.4f} |"
        )

    lines += [
        "",
        "## ASCII scatter (binned, ΔLP on x-axis, % correct_diff>0 on y)",
        "",
    ]
    for s in results:
        rows = s["scatter_rows"]
        if not rows:
            continue
        lp_values = [r["lp_diff"] for r in rows]
        lo, hi = min(lp_values), max(lp_values)
        n_bins = 10
        bins = [[] for _ in range(n_bins)]
        for r in rows:
            if hi == lo:
                idx = 0
            else:
                idx = min(n_bins - 1, int((r["lp_diff"] - lo) / (hi - lo) * n_bins))
            bins[idx].append(r["util_diff"])
        lines.append(f"### {s['environment']} (n={s['n_examples']}, ΔLP∈[{lo:+.3f},{hi:+.3f}])")
        lines.append("")
        for i, b in enumerate(bins):
            bin_lo = lo + (hi - lo) * i / n_bins
            bin_hi = lo + (hi - lo) * (i + 1) / n_bins
            if b:
                mean_du = statistics.fmean(b)
                pct_pos = sum(1 for v in b if v > 0) / len(b)
                lines.append(
                    f"  ΔLP∈[{bin_lo:+.3f},{bin_hi:+.3f}]  n={len(b):3d}  meanΔu={mean_du:+.3f}  %Δu>0={pct_pos:.2f}"
                )
            else:
                lines.append(f"  ΔLP∈[{bin_lo:+.3f},{bin_hi:+.3f}]  n=  0  --")
        lines.append("")

    (out_dir / "scatter_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-root", default="E:/pi0421/research/remote_runs")
    ap.add_argument("--output-dir", default="research/local_validation/2026-04-22_log_prob_analysis")
    args = ap.parse_args(argv)

    input_root = Path(args.input_root)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results = []
    for env, subdir in ENV_DIRS.items():
        env_dir = input_root / subdir
        if not env_dir.exists():
            print(f"SKIP {env}", file=sys.stderr)
            continue
        raw_path = find_raw_jsonl(env_dir)
        print(f"[{env}] analyzing {raw_path.name}")
        s = analyze_env(env, raw_path)
        p = s["policy_utilities"]
        print(
            f"    meanΔLP={s['mean_lp_diff_b1_minus_b0']:+.3f} meanΔu={s['mean_util_diff_b1_minus_b0']:+.3f} "
            f"r={s['pearson_r(lp_diff, util_diff)']}  "
            f"lp_proxy_gain={p['gain_vs_best_unified']:+.4f}"
        )
        results.append(s)

    write_outputs(results, out_dir)
    print(f"wrote per_env_summary.json / per_example_scatter.jsonl / scatter_report.md → {out_dir}")


if __name__ == "__main__":
    main()
