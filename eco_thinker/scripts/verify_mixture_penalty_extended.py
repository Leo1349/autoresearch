"""
Extended Mixture Penalty Verification: S2 -> T4+T6+T7+T11+T12.

Combines per-example utilities for two pool-2 policies (always_b0, always_b1)
across five target environments drawn from three distinct data sources:

  - T4, T6, T7: from the existing holdout protocol
        research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit
  - T11 (Phi-4-mini / BBH-4 structured): from the broad-benchmark T11 run
        research/benchmark_runs/2026-04-23_194103_extended_bench/analysis/phi4_mini/bbh4
  - T12 (Qwen3-8B / StrategyQA structured): from the broad-benchmark T12 run
        research/benchmark_runs/2026-04-27_105325_extended_bench/analysis/qwen3_8b/strategyqa

Reports observed mixture penalty, theoretical lower bound p * delta_c, and
tightness ratio for the extended protocol where the b1-capture fraction
rises from 1/3 (holdout) and 1/5 (mixed) to 3/5.

Usage:
    python -m eco_thinker.scripts.verify_mixture_penalty_extended \
        --output research/local_validation/2026-04-27_mixture_penalty_extended/
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import mean


PROTOCOL = {
    "name": "Extended mixed: S2 -> T4+T6+T7+T11+T12",
    "envs": [
        {
            "label": "T4",
            "source": "research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl",
            "match_environment": "T4",
            "kind": "model-shift (Qwen2.5-3B / GSM8K direct)",
        },
        {
            "label": "T6",
            "source": "research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl",
            "match_environment": "T6",
            "kind": "cross-family (Mistral-7B / GSM8K direct)",
        },
        {
            "label": "T7",
            "source": "research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl",
            "match_environment": "T7",
            "kind": "cross-family holdout (Mistral-7B / GSM8K structured)",
        },
        {
            "label": "T11",
            "source": "research/benchmark_runs/2026-04-23_194103_extended_bench/analysis/phi4_mini/bbh4/source_target_predictions.jsonl",
            "match_environment": "BENCH::bbh4::phi4_mini::structured",
            "kind": "task-type axis (Phi-4-mini / BBH-4 structured)",
        },
        {
            "label": "T12",
            "source": "research/benchmark_runs/2026-04-27_105325_extended_bench/analysis/qwen3_8b/strategyqa/source_target_predictions.jsonl",
            "match_environment": "BENCH::strategyqa::qwen3_8b::structured",
            "kind": "model-family + task axis (Qwen3-8B / StrategyQA structured)",
        },
    ],
}


def _load_jsonl(path: Path) -> list[dict]:
    rows: list[dict] = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _per_env_policy_utilities(spec: dict, repo_root: Path) -> dict[str, dict[str, list[float]]]:
    rows = _load_jsonl(repo_root / spec["source"])
    by_env_policy: dict[str, dict[str, list[float]]] = {}
    target_env = spec["match_environment"]
    label = spec["label"]
    by_env_policy.setdefault(label, {"always_b0": [], "always_b1": []})
    for row in rows:
        if row.get("environment") != target_env:
            continue
        policy = row.get("policy")
        if policy not in ("always_b0", "always_b1"):
            continue
        by_env_policy[label][policy].append(float(row["utility"]))
    return by_env_policy


def _classify_env_b1_capture(b0_util: float, b1_util: float) -> str:
    return "b1-capture" if b1_util > b0_util else "b0-fallback"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Repository root for resolving relative source paths",
    )
    args = parser.parse_args()

    output_dir: Path = args.output
    output_dir.mkdir(parents=True, exist_ok=True)

    env_b0_utils: dict[str, list[float]] = {}
    env_b1_utils: dict[str, list[float]] = {}
    env_meta: dict[str, dict] = {}

    for spec in PROTOCOL["envs"]:
        per = _per_env_policy_utilities(spec, args.repo_root)
        label = spec["label"]
        env_b0_utils[label] = per[label]["always_b0"]
        env_b1_utils[label] = per[label]["always_b1"]
        env_meta[label] = {
            "kind": spec["kind"],
            "source": spec["source"],
            "match_environment": spec["match_environment"],
            "n_b0": len(per[label]["always_b0"]),
            "n_b1": len(per[label]["always_b1"]),
        }

    env_summaries: dict[str, dict] = {}
    for env in env_b0_utils:
        b0u = mean(env_b0_utils[env]) if env_b0_utils[env] else 0.0
        b1u = mean(env_b1_utils[env]) if env_b1_utils[env] else 0.0
        env_summaries[env] = {
            "b0_mean_utility": b0u,
            "b1_mean_utility": b1u,
            "delta_b1_b0": b1u - b0u,
            "type": _classify_env_b1_capture(b0u, b1u),
            **env_meta[env],
        }

    n_envs = len(env_summaries)
    b1_capture_envs = [e for e, s in env_summaries.items() if s["type"] == "b1-capture"]
    b0_fallback_envs = [e for e, s in env_summaries.items() if s["type"] == "b0-fallback"]
    p_b1 = len(b1_capture_envs) / n_envs if n_envs else 0.0

    delta_c = (
        min(env_summaries[e]["delta_b1_b0"] for e in b1_capture_envs)
        if b1_capture_envs
        else 0.0
    )
    delta_f = (
        min(-env_summaries[e]["delta_b1_b0"] for e in b0_fallback_envs)
        if b0_fallback_envs
        else 0.0
    )

    macro_b0 = mean(env_summaries[e]["b0_mean_utility"] for e in env_summaries)
    macro_b1 = mean(env_summaries[e]["b1_mean_utility"] for e in env_summaries)
    best_unified_policy = "always_b0" if macro_b0 >= macro_b1 else "always_b1"
    best_unified_utility = max(macro_b0, macro_b1)

    oracle_utility = mean(
        max(env_summaries[e]["b0_mean_utility"], env_summaries[e]["b1_mean_utility"])
        for e in env_summaries
    )

    observed_mp = oracle_utility - best_unified_utility

    if best_unified_policy == "always_b0":
        lower_bound = p_b1 * max(0.0, delta_c)
        bound_formula = f"p * delta_c = {p_b1:.4f} * {delta_c:.6f}"
    else:
        lower_bound = (1.0 - p_b1) * max(0.0, delta_f)
        bound_formula = f"(1-p) * delta_f = {(1.0 - p_b1):.4f} * {delta_f:.6f}"

    bound_satisfied = observed_mp + 1e-9 >= lower_bound
    tightness = observed_mp / max(lower_bound, 1e-12)

    result = {
        "protocol": PROTOCOL["name"],
        "n_envs": n_envs,
        "envs": env_summaries,
        "p_b1_capture": p_b1,
        "b1_capture_envs": b1_capture_envs,
        "b0_fallback_envs": b0_fallback_envs,
        "delta_c": delta_c,
        "delta_f": delta_f,
        "macro_b0_utility": macro_b0,
        "macro_b1_utility": macro_b1,
        "best_unified_policy": best_unified_policy,
        "best_unified_utility": best_unified_utility,
        "oracle_split_utility": oracle_utility,
        "observed_mixture_penalty": observed_mp,
        "bound_formula": bound_formula,
        "theoretical_lower_bound": lower_bound,
        "bound_satisfied": bound_satisfied,
        "bound_tightness_ratio": tightness,
    }

    out_json = output_dir / "mixture_penalty_extended.json"
    out_json.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        "# Extended Mixture Penalty Verification (P1)",
        "",
        f"**Protocol**: {result['protocol']}",
        "",
        "## Per-environment utilities (always_b0 vs always_b1)",
        "",
        "| Env | Kind | n_b0 | n_b1 | b0 utility | b1 utility | Δ(b1-b0) | Type |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for e, s in env_summaries.items():
        lines.append(
            f"| {e} | {s['kind']} | {s['n_b0']} | {s['n_b1']} | "
            f"{s['b0_mean_utility']:.4f} | {s['b1_mean_utility']:.4f} | "
            f"{s['delta_b1_b0']:+.4f} | {s['type']} |"
        )

    lines += [
        "",
        "## Mixture penalty and theoretical lower bound",
        "",
        "| Quantity | Value |",
        "| --- | ---: |",
        f"| n environments | {n_envs} |",
        f"| b1-capture envs | {', '.join(b1_capture_envs) or '(none)'} |",
        f"| b0-fallback envs | {', '.join(b0_fallback_envs) or '(none)'} |",
        f"| p (b1-capture fraction) | {p_b1:.4f} |",
        f"| delta_c (min b1-capture gain) | {delta_c:.6f} |",
        f"| delta_f (min b0-fallback gain) | {delta_f:.6f} |",
        f"| macro b0 utility | {macro_b0:.4f} |",
        f"| macro b1 utility | {macro_b1:.4f} |",
        f"| best unified policy | {best_unified_policy} |",
        f"| best unified utility | {best_unified_utility:.4f} |",
        f"| oracle split utility | {oracle_utility:.4f} |",
        f"| **observed mixture penalty** | **{observed_mp:.6f}** |",
        f"| bound formula | {bound_formula} |",
        f"| **theoretical lower bound** | **{lower_bound:.6f}** |",
        f"| bound satisfied | {bound_satisfied} |",
        f"| **tightness ratio** | **{tightness:.4f}x** |",
        "",
    ]

    out_md = output_dir / "mixture_penalty_extended.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"protocol: {result['protocol']}")
    print(f"  p = {p_b1:.4f}, delta_c = {delta_c:.6f}, delta_f = {delta_f:.6f}")
    print(f"  best unified: {best_unified_policy} (utility = {best_unified_utility:.4f})")
    print(f"  oracle split utility = {oracle_utility:.4f}")
    print(f"  observed mixture penalty = {observed_mp:.6f}")
    print(f"  theoretical lower bound  = {lower_bound:.6f} ({bound_formula})")
    print(f"  bound satisfied = {bound_satisfied}, tightness = {tightness:.4f}x")
    print(f"\n=> {out_md}")


if __name__ == "__main__":
    main()
