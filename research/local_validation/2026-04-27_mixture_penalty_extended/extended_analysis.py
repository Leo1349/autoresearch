"""
Extended-protocol follow-up analyses (P1 follow-ups).

Task A: Bootstrap 95% CI for observed mixture penalty (utility) in 5-env protocol.
Task B: Regret-domain mixture penalty + lower bound + tightness.
Task C: Subset sensitivity — for every C(5, k) subset (k in {3,4,5}), compute observed MP,
        theoretical lower bound, and predicted slack from disadvantaged-set heterogeneity:
            slack = (1-p) * (mean_disadvantaged_delta - min_disadvantaged_delta)   [if best=always_b1]
            slack = p     * (mean_b1capture_delta    - min_b1capture_delta)        [if best=always_b0]
        Verify observed MP = lower_bound + slack to within numerical precision.

Run from repo root:
    .venv/Scripts/python.exe research/local_validation/2026-04-27_mixture_penalty_extended/extended_analysis.py
"""
from __future__ import annotations

import json
import random
from itertools import combinations
from pathlib import Path
from statistics import mean

REPO_ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = Path(__file__).resolve().parent

ENV_SPECS = [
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
]


def load_per_env_metrics() -> dict[str, dict[str, dict[str, list[float]]]]:
    """For each env, return {policy: {metric: [values...]}} for utility and regret."""
    data: dict[str, dict[str, dict[str, list[float]]]] = {}
    for spec in ENV_SPECS:
        path = REPO_ROOT / spec["source"]
        target_env = spec["match_environment"]
        env_data = {"always_b0": {"utility": [], "regret": []},
                    "always_b1": {"utility": [], "regret": []}}
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                row = json.loads(line)
                if row.get("environment") != target_env:
                    continue
                policy = row.get("policy")
                if policy not in ("always_b0", "always_b1"):
                    continue
                env_data[policy]["utility"].append(float(row["utility"]))
                env_data[policy]["regret"].append(float(row["regret"]))
        data[spec["label"]] = env_data
    return data


def _macro_mean(values_per_env: dict[str, float]) -> float:
    return mean(values_per_env.values()) if values_per_env else 0.0


def compute_metrics(
    env_metric: dict[str, dict[str, list[float]]],
    metric: str,
    higher_is_better: bool,
) -> dict:
    """Compute per-env mean, classify, and compute MP + lower bound + tightness."""
    env_b0 = {e: mean(v["always_b0"][metric]) for e, v in env_metric.items()}
    env_b1 = {e: mean(v["always_b1"][metric]) for e, v in env_metric.items()}

    if higher_is_better:
        env_delta = {e: env_b1[e] - env_b0[e] for e in env_b0}
        env_type = {e: ("b1-capture" if env_delta[e] > 0 else "b0-fallback") for e in env_b0}
        env_oracle = {e: max(env_b0[e], env_b1[e]) for e in env_b0}
    else:
        env_delta = {e: env_b0[e] - env_b1[e] for e in env_b0}  # b0-better has positive delta
        env_type = {e: ("b1-capture" if env_b1[e] < env_b0[e] else "b0-fallback") for e in env_b0}
        env_oracle = {e: min(env_b0[e], env_b1[e]) for e in env_b0}

    n = len(env_b0)
    b1_capture_envs = [e for e in env_b0 if env_type[e] == "b1-capture"]
    b0_fallback_envs = [e for e in env_b0 if env_type[e] == "b0-fallback"]
    p = len(b1_capture_envs) / n if n else 0.0

    macro_b0 = _macro_mean(env_b0)
    macro_b1 = _macro_mean(env_b1)

    if higher_is_better:
        if macro_b0 >= macro_b1:
            best_unified_policy, best_unified_value = "always_b0", macro_b0
        else:
            best_unified_policy, best_unified_value = "always_b1", macro_b1
        oracle_value = _macro_mean(env_oracle)
        observed_mp = oracle_value - best_unified_value
    else:
        if macro_b0 <= macro_b1:
            best_unified_policy, best_unified_value = "always_b0", macro_b0
        else:
            best_unified_policy, best_unified_value = "always_b1", macro_b1
        oracle_value = _macro_mean(env_oracle)
        observed_mp = best_unified_value - oracle_value  # MP positive for regret too

    if higher_is_better:
        b1_cap_gains = [env_b1[e] - env_b0[e] for e in b1_capture_envs]
        b0_fallback_gains = [env_b0[e] - env_b1[e] for e in b0_fallback_envs]
    else:
        b1_cap_gains = [env_b0[e] - env_b1[e] for e in b1_capture_envs]
        b0_fallback_gains = [env_b1[e] - env_b0[e] for e in b0_fallback_envs]

    delta_c = min(b1_cap_gains) if b1_cap_gains else 0.0
    delta_f = min(b0_fallback_gains) if b0_fallback_gains else 0.0

    if best_unified_policy == "always_b0":
        if b1_cap_gains:
            disadv_mean = mean(b1_cap_gains)
            disadv_min = delta_c
        else:
            disadv_mean = disadv_min = 0.0
        lower_bound = p * max(0.0, delta_c)
        slack_predicted = p * max(0.0, disadv_mean - disadv_min)
        bound_formula = f"p * delta_c = {p:.4f} * {delta_c:.6f}"
    else:
        if b0_fallback_gains:
            disadv_mean = mean(b0_fallback_gains)
            disadv_min = delta_f
        else:
            disadv_mean = disadv_min = 0.0
        lower_bound = (1.0 - p) * max(0.0, delta_f)
        slack_predicted = (1.0 - p) * max(0.0, disadv_mean - disadv_min)
        bound_formula = f"(1-p) * delta_f = {(1.0-p):.4f} * {delta_f:.6f}"

    predicted_mp = lower_bound + slack_predicted
    bound_satisfied = observed_mp + 1e-9 >= lower_bound
    tightness = observed_mp / max(lower_bound, 1e-12)
    slack_residual = observed_mp - predicted_mp

    return {
        "metric": metric,
        "higher_is_better": higher_is_better,
        "n_envs": n,
        "envs": list(env_b0.keys()),
        "env_b0_mean": env_b0,
        "env_b1_mean": env_b1,
        "env_delta": env_delta,
        "env_type": env_type,
        "p_b1_capture": p,
        "b1_capture_envs": b1_capture_envs,
        "b0_fallback_envs": b0_fallback_envs,
        "delta_c": delta_c,
        "delta_f": delta_f,
        "disadv_mean": disadv_mean,
        "disadv_min": disadv_min,
        "best_unified_policy": best_unified_policy,
        "best_unified_value": best_unified_value,
        "oracle_value": oracle_value,
        "observed_mp": observed_mp,
        "lower_bound": lower_bound,
        "bound_formula": bound_formula,
        "slack_predicted": slack_predicted,
        "predicted_mp": predicted_mp,
        "slack_residual": slack_residual,
        "tightness": tightness,
        "bound_satisfied": bound_satisfied,
    }


# ----------------------------------------------------------------------------
# Task A: Bootstrap CI for observed mixture penalty (utility, full 5-env)
# ----------------------------------------------------------------------------

def bootstrap_mixture_penalty(
    env_metric: dict[str, dict[str, dict[str, list[float]]]],
    metric: str,
    higher_is_better: bool,
    n_bootstrap: int = 2000,
    seed: int = 20260427,
) -> dict:
    """Bootstrap MP by resampling examples within each env (same n per env)."""
    rng = random.Random(seed)

    # Pre-compute index lists (assume same n_b0 == n_b1 within env).
    env_n = {}
    env_pairs: dict[str, list[tuple[float, float]]] = {}
    for env, by_pol in env_metric.items():
        v0 = by_pol["always_b0"][metric]
        v1 = by_pol["always_b1"][metric]
        # Pair by index (same example_id ordering across policies after extraction).
        n_pair = min(len(v0), len(v1))
        env_n[env] = n_pair
        env_pairs[env] = list(zip(v0[:n_pair], v1[:n_pair]))

    bootstrap_mps: list[float] = []
    for b in range(n_bootstrap):
        env_b0_means: dict[str, float] = {}
        env_b1_means: dict[str, float] = {}
        for env, pairs in env_pairs.items():
            n_pair = env_n[env]
            sample_idx = [rng.randrange(n_pair) for _ in range(n_pair)]
            v0_sum = 0.0
            v1_sum = 0.0
            for i in sample_idx:
                p0, p1 = pairs[i]
                v0_sum += p0
                v1_sum += p1
            env_b0_means[env] = v0_sum / n_pair
            env_b1_means[env] = v1_sum / n_pair

        macro_b0 = mean(env_b0_means.values())
        macro_b1 = mean(env_b1_means.values())

        if higher_is_better:
            best_unified = max(macro_b0, macro_b1)
            oracle = mean(max(env_b0_means[e], env_b1_means[e]) for e in env_b0_means)
            mp = oracle - best_unified
        else:
            best_unified = min(macro_b0, macro_b1)
            oracle = mean(min(env_b0_means[e], env_b1_means[e]) for e in env_b0_means)
            mp = best_unified - oracle
        bootstrap_mps.append(mp)

    bootstrap_mps.sort()
    lo = bootstrap_mps[int(0.025 * n_bootstrap)]
    hi = bootstrap_mps[int(0.975 * n_bootstrap) - 1]
    return {
        "metric": metric,
        "n_bootstrap": n_bootstrap,
        "seed": seed,
        "mean_mp": mean(bootstrap_mps),
        "ci95_low": lo,
        "ci95_high": hi,
    }


# ----------------------------------------------------------------------------
# Task C: Subset sensitivity — all C(5,k) subsets for k in {3,4,5}
# ----------------------------------------------------------------------------

def subset_sensitivity(
    env_metric: dict[str, dict[str, dict[str, list[float]]]],
    metric: str,
    higher_is_better: bool,
) -> list[dict]:
    all_envs = list(env_metric.keys())
    results: list[dict] = []
    for k in (3, 4, 5):
        for combo in combinations(all_envs, k):
            sub_metric = {e: env_metric[e] for e in combo}
            r = compute_metrics(sub_metric, metric, higher_is_better)
            r["envs_label"] = "+".join(combo)
            r["k"] = k
            results.append(r)
    return results


# ----------------------------------------------------------------------------
# Driver
# ----------------------------------------------------------------------------

def main() -> None:
    env_metric = load_per_env_metrics()

    # Full 5-env analysis (utility + regret)
    full_utility = compute_metrics(env_metric, "utility", higher_is_better=True)
    full_regret = compute_metrics(env_metric, "regret", higher_is_better=False)

    # Bootstrap CI for utility-domain MP
    boot_util = bootstrap_mixture_penalty(env_metric, "utility", True, n_bootstrap=2000)
    boot_regret = bootstrap_mixture_penalty(env_metric, "regret", False, n_bootstrap=2000)

    # Subset sensitivity for utility
    subsets_util = subset_sensitivity(env_metric, "utility", True)
    subsets_regret = subset_sensitivity(env_metric, "regret", False)

    output = {
        "full_5env_utility": full_utility,
        "full_5env_regret": full_regret,
        "bootstrap_utility": boot_util,
        "bootstrap_regret": boot_regret,
        "subsets_utility": subsets_util,
        "subsets_regret": subsets_regret,
    }

    out_json = OUTPUT_DIR / "extended_analysis.json"
    out_json.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Pretty-print summary
    print("=" * 78)
    print("Task A: Bootstrap 95% CI for observed mixture penalty (n=2000)")
    print("=" * 78)
    print(f"  Utility:  observed MP = {full_utility['observed_mp']:.6f}  "
          f"CI95 = [{boot_util['ci95_low']:.6f}, {boot_util['ci95_high']:.6f}]  "
          f"boot_mean = {boot_util['mean_mp']:.6f}")
    print(f"  Regret:   observed MP = {full_regret['observed_mp']:.6f}  "
          f"CI95 = [{boot_regret['ci95_low']:.6f}, {boot_regret['ci95_high']:.6f}]  "
          f"boot_mean = {boot_regret['mean_mp']:.6f}")
    print()

    print("=" * 78)
    print("Task B: Regret-domain mixture penalty (compare to utility-domain)")
    print("=" * 78)
    for label, r in [("Utility", full_utility), ("Regret", full_regret)]:
        print(f"  {label}:")
        print(f"    p={r['p_b1_capture']:.4f}, best={r['best_unified_policy']}, "
              f"obs MP={r['observed_mp']:.6f}, lower={r['lower_bound']:.6f}, "
              f"slack_pred={r['slack_predicted']:.6f}, pred MP={r['predicted_mp']:.6f}")
        print(f"    residual = obs - pred = {r['slack_residual']:+.2e}, "
              f"tightness = {r['tightness']:.4f}x")
    print()

    print("=" * 78)
    print("Task C: Subset sensitivity — slack formula validation across all C(5,k)")
    print("=" * 78)
    print(f"{'k':<2} {'envs':<24} {'p':>6} {'best':>10} {'obs MP':>9} {'lower':>9} "
          f"{'slack_p':>9} {'pred MP':>9} {'resid':>10} {'tight':>7}")
    for r in subsets_util:
        print(f"{r['k']:<2} {r['envs_label']:<24} {r['p_b1_capture']:>6.3f} "
              f"{r['best_unified_policy']:>10} {r['observed_mp']:>9.5f} "
              f"{r['lower_bound']:>9.5f} {r['slack_predicted']:>9.5f} "
              f"{r['predicted_mp']:>9.5f} {r['slack_residual']:>+10.2e} "
              f"{r['tightness']:>6.3f}x")
    print()

    # Verify slack formula across all subsets: max |residual|
    max_resid = max(abs(r["slack_residual"]) for r in subsets_util)
    print(f"  Max |observed - predicted| across {len(subsets_util)} utility subsets: {max_resid:.3e}")
    max_resid_r = max(abs(r["slack_residual"]) for r in subsets_regret)
    print(f"  Max |observed - predicted| across {len(subsets_regret)} regret  subsets: {max_resid_r:.3e}")

    print(f"\n=> {out_json}")


if __name__ == "__main__":
    main()
