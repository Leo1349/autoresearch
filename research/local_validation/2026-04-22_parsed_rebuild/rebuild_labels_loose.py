"""One-off E2-C rebuild: re-parse raw_prediction with extract_final_numeric
and recompute accuracy/utility under "parser-based" (loose) accuracy.

Usage:
    python rebuild_labels_loose.py --input-root E:/pi0421/research/remote_runs \
        --output-dir research/local_validation/2026-04-22_parsed_rebuild

Output:
    - {env}.loose.records.jsonl   (per-record rebuilt labels)
    - {env}.loose.summary.json    (per-env aggregate)
    - compare_taxonomy.json       (exact vs loose comparison table)
    - compare_taxonomy.md         (human-readable table)
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT))

from eco_thinker.parsers.numeric import (
    canonicalize_numeric_text,
    extract_final_numeric,
)

COST_WEIGHT = 0.001
POOL2_MARGIN = 0.02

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


def loose_correct(raw_prediction: str, parsed_target) -> bool:
    predicted = extract_final_numeric(raw_prediction or "")
    if predicted is None:
        return False
    target_str = canonicalize_numeric_text(str(parsed_target))
    return predicted == target_str


def rebuild_env(env: str, env_dir: Path, out_dir: Path) -> dict:
    raw_path = find_raw_jsonl(env_dir)
    per_example = defaultdict(dict)
    records_out = []

    with raw_path.open("r", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            budget = rec["budget"]
            ex = rec["example_id"]
            cost = float(rec["cost"])
            target = rec.get("parsed_target", rec.get("target"))
            is_loose = loose_correct(rec.get("raw_prediction", ""), target)
            is_exact = bool(rec.get("correct"))

            per_example[ex][budget] = {
                "cost": cost,
                "exact_correct": is_exact,
                "loose_correct": is_loose,
                "exact_utility": float(is_exact) - COST_WEIGHT * cost,
                "loose_utility": float(is_loose) - COST_WEIGHT * cost,
            }
            records_out.append(
                {
                    "example_id": ex,
                    "environment": env,
                    "budget": budget,
                    "cost": cost,
                    "parsed_target": target,
                    "exact_correct": is_exact,
                    "loose_correct": is_loose,
                    "exact_utility": float(is_exact) - COST_WEIGHT * cost,
                    "loose_utility": float(is_loose) - COST_WEIGHT * cost,
                }
            )

    # aggregate
    budgets = ["b0", "b1", "b2"]
    agg = {}
    for b in budgets:
        accs_exact, accs_loose = [], []
        utils_exact, utils_loose = [], []
        costs = []
        for ex, data in per_example.items():
            if b not in data:
                continue
            d = data[b]
            accs_exact.append(float(d["exact_correct"]))
            accs_loose.append(float(d["loose_correct"]))
            utils_exact.append(d["exact_utility"])
            utils_loose.append(d["loose_utility"])
            costs.append(d["cost"])
        n = len(accs_exact)
        agg[b] = {
            "n": n,
            "alpha_exact": sum(accs_exact) / n if n else 0.0,
            "alpha_loose": sum(accs_loose) / n if n else 0.0,
            "utility_exact": sum(utils_exact) / n if n else 0.0,
            "utility_loose": sum(utils_loose) / n if n else 0.0,
            "mean_cost": sum(costs) / n if n else 0.0,
        }

    # pool-2 label by loose utility
    delta_u_loose = agg["b1"]["utility_loose"] - agg["b0"]["utility_loose"]
    delta_u_exact = agg["b1"]["utility_exact"] - agg["b0"]["utility_exact"]
    delta_alpha_loose = agg["b1"]["alpha_loose"] - agg["b0"]["alpha_loose"]
    delta_alpha_exact = agg["b1"]["alpha_exact"] - agg["b0"]["alpha_exact"]
    delta_c = agg["b1"]["mean_cost"] - agg["b0"]["mean_cost"]
    lambda_delta_c = COST_WEIGHT * delta_c

    def _label(du):
        if du > POOL2_MARGIN:
            return "target_b1_capture"
        if du < -POOL2_MARGIN:
            return "b0_fallback"
        return "target_mixed"

    pool2_exact = _label(delta_u_exact)
    pool2_loose = _label(delta_u_loose)
    predicts_b0_fallback = delta_alpha_loose <= lambda_delta_c + 1e-12
    observed_b0_fallback = pool2_loose in ("b0_fallback", "target_mixed")
    consistency_loose = predicts_b0_fallback == observed_b0_fallback

    summary = {
        "environment": env,
        "source_file": str(raw_path).replace("\\", "/"),
        "n_examples": len(per_example),
        "by_budget": agg,
        "delta": {
            "delta_alpha_loose": delta_alpha_loose,
            "delta_alpha_exact": delta_alpha_exact,
            "delta_u_loose": delta_u_loose,
            "delta_u_exact": delta_u_exact,
            "delta_c": delta_c,
            "lambda_delta_c": lambda_delta_c,
        },
        "pool2_label_exact": pool2_exact,
        "pool2_label_loose": pool2_loose,
        "universal_condition_predicts_b0_fallback": predicts_b0_fallback,
        "observed_b0_fallback_or_mixed": observed_b0_fallback,
        "universal_condition_consistent_loose": consistency_loose,
    }

    # write per-env outputs
    with (out_dir / f"{env}.loose.records.jsonl").open("w", encoding="utf-8") as f:
        for r in records_out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (out_dir / f"{env}.loose.summary.json").open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    return summary


def compute_mixture_penalty(target_summaries: list[dict], mode: str) -> dict:
    """Compute 4-target mixture penalty under 'loose' or 'exact' accuracy mode."""
    key_u = f"utility_{mode}"
    key_a = f"alpha_{mode}"
    key_du = f"delta_u_{mode}"
    per_env = {}
    for s in target_summaries:
        env = s["environment"]
        u_b0 = s["by_budget"]["b0"][key_u]
        u_b1 = s["by_budget"]["b1"][key_u]
        du = u_b1 - u_b0
        oracle = "always_b1" if u_b1 > u_b0 else "always_b0"
        per_env[env] = {
            "alpha_b0": s["by_budget"]["b0"][key_a],
            "alpha_b1": s["by_budget"]["b1"][key_a],
            "util_b0": u_b0,
            "util_b1": u_b1,
            "delta_u": du,
            "oracle": oracle,
        }
    n = len(per_env)
    always_b0 = sum(e["util_b0"] for e in per_env.values()) / n
    always_b1 = sum(e["util_b1"] for e in per_env.values()) / n
    oracle_split = sum(max(e["util_b0"], e["util_b1"]) for e in per_env.values()) / n
    best_unified = max(always_b0, always_b1)
    best_name = "always_b0" if always_b0 >= always_b1 else "always_b1"
    mixture_penalty = oracle_split - best_unified

    b1_capture = [env for env, e in per_env.items() if e["delta_u"] > 0]
    p_b1 = len(b1_capture) / n
    if b1_capture:
        delta_c_min = min(per_env[env]["delta_u"] for env in b1_capture)
    else:
        delta_c_min = 0.0
    lower_bound = p_b1 * delta_c_min
    tightness = mixture_penalty / lower_bound if lower_bound > 1e-12 else None

    return {
        "mode": mode,
        "best_unified_policy": best_name,
        "best_unified_utility": best_unified,
        "always_b0_utility": always_b0,
        "always_b1_utility": always_b1,
        "oracle_split_utility": oracle_split,
        "mixture_penalty": mixture_penalty,
        "p_b1_capture": p_b1,
        "b1_capture_envs": b1_capture,
        "delta_c_min_over_b1_capture": delta_c_min,
        "lower_bound": lower_bound,
        "bound_formula": f"p*delta_c = {p_b1:.3f}*{delta_c_min:.4f}",
        "tightness_ratio": tightness,
        "per_env": per_env,
    }


def build_compare_table(all_summaries: list[dict], out_dir: Path) -> None:
    compare = {
        "cost_weight": COST_WEIGHT,
        "pool2_margin": POOL2_MARGIN,
        "rows": [],
    }
    for s in all_summaries:
        env = s["environment"]
        a = s["by_budget"]
        d = s["delta"]
        compare["rows"].append(
            {
                "env": env,
                "alpha_b0_exact": a["b0"]["alpha_exact"],
                "alpha_b0_loose": a["b0"]["alpha_loose"],
                "alpha_b1_exact": a["b1"]["alpha_exact"],
                "alpha_b1_loose": a["b1"]["alpha_loose"],
                "delta_alpha_loose": d["delta_alpha_loose"],
                "lambda_delta_c": d["lambda_delta_c"],
                "delta_u_exact": d["delta_u_exact"],
                "delta_u_loose": d["delta_u_loose"],
                "pool2_label_exact": s["pool2_label_exact"],
                "pool2_label_loose": s["pool2_label_loose"],
                "universal_condition_consistent_loose": s["universal_condition_consistent_loose"],
            }
        )

    # mixture penalty on T4+T6+T7+T8 (target environments only)
    target_summaries = [s for s in all_summaries if s["environment"] != "S2"]
    mp_loose = compute_mixture_penalty(target_summaries, "loose")
    mp_exact = compute_mixture_penalty(target_summaries, "exact")
    compare["mixture_penalty_loose_4target"] = mp_loose
    compare["mixture_penalty_exact_4target"] = mp_exact

    with (out_dir / "compare_taxonomy.json").open("w", encoding="utf-8") as f:
        json.dump(compare, f, indent=2, ensure_ascii=False)

    lines = [
        "# Exact vs Loose (parser-based) Accuracy Comparison",
        "",
        f"cost_weight={COST_WEIGHT}  pool2_margin={POOL2_MARGIN}",
        "",
        "## Per-environment",
        "",
        "| Env | α(b0) exact | α(b0) loose | α(b1) exact | α(b1) loose | Δα loose | λΔc | Δu exact | Δu loose | label exact | label loose | universal cond. ok |",
        "|-----|---:|---:|---:|---:|---:|---:|---:|---:|---|---|:---:|",
    ]
    for r in compare["rows"]:
        lines.append(
            f"| {r['env']} | {r['alpha_b0_exact']:.4f} | {r['alpha_b0_loose']:.4f} "
            f"| {r['alpha_b1_exact']:.4f} | {r['alpha_b1_loose']:.4f} "
            f"| {r['delta_alpha_loose']:+.4f} | {r['lambda_delta_c']:+.4f} "
            f"| {r['delta_u_exact']:+.4f} | {r['delta_u_loose']:+.4f} "
            f"| {r['pool2_label_exact']} | {r['pool2_label_loose']} "
            f"| {'✓' if r['universal_condition_consistent_loose'] else '✗'} |"
        )

    lines += [
        "",
        "## 4-target holdout mixture penalty (T4+T6+T7+T8)",
        "",
        "| Mode | best unified | best utility | oracle split | mixture penalty | p | δc_min | lower bound | tightness |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for mp in (mp_exact, mp_loose):
        t = mp["tightness_ratio"]
        t_str = f"{t:.3f}x" if t is not None else "n/a"
        lines.append(
            f"| {mp['mode']} | {mp['best_unified_policy']} | {mp['best_unified_utility']:+.4f} "
            f"| {mp['oracle_split_utility']:+.4f} | {mp['mixture_penalty']:+.4f} "
            f"| {mp['p_b1_capture']:.3f} | {mp['delta_c_min_over_b1_capture']:+.4f} "
            f"| {mp['lower_bound']:+.4f} | {t_str} |"
        )

    (out_dir / "compare_taxonomy.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-root", default="E:/pi0421/research/remote_runs")
    ap.add_argument("--output-dir", default="research/local_validation/2026-04-22_parsed_rebuild")
    args = ap.parse_args(argv)

    input_root = Path(args.input_root)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    all_summaries = []
    for env, subdir in ENV_DIRS.items():
        env_dir = input_root / subdir
        if not env_dir.exists():
            print(f"SKIP {env} (missing {env_dir})", file=sys.stderr)
            continue
        print(f"[{env}] rebuilding from {env_dir}")
        s = rebuild_env(env, env_dir, out_dir)
        print(
            f"    exact α(b0)={s['by_budget']['b0']['alpha_exact']:.4f} "
            f"→ loose={s['by_budget']['b0']['alpha_loose']:.4f} | "
            f"exact α(b1)={s['by_budget']['b1']['alpha_exact']:.4f} "
            f"→ loose={s['by_budget']['b1']['alpha_loose']:.4f} | "
            f"Δu loose={s['delta']['delta_u_loose']:+.4f} | "
            f"label={s['pool2_label_loose']}"
        )
        all_summaries.append(s)

    build_compare_table(all_summaries, out_dir)
    print(f"wrote compare_taxonomy.json / compare_taxonomy.md → {out_dir}")


if __name__ == "__main__":
    main()
