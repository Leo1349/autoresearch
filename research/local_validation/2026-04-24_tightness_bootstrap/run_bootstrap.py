"""
Phase E — 50x bootstrap of mixture-penalty tightness for the S2 -> T4+T6+T7+T8 holdout.

Reproduces the pool-2 mixture-penalty tightness ratio reported in
research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/
mixture_penalty_refresh.json (1.000), and resamples each environment's 256
examples with replacement 50 times, recomputing:

    - empirical mixture penalty (utility) = oracle_split_utility - best_unified_utility
    - delta_c                              = min_{b1-capture env} (b1_mean - b0_mean)
    - lower bound                          = p * delta_c
    - tightness ratio                      = empirical_penalty / lower_bound

Pool restricted to {always_b0, always_b1} to match the Proposition-1 setting.
b1-capture set is fixed to {T4} (per the paper's classification).
"""

from __future__ import annotations

import json
import random
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


JSONL_PATH = Path(
    r"E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep"
    r"\research\paper_improvement\2026-04-21_remote_sync"
    r"\2026-04-21_phase23_analysis\source_target_holdout"
    r"\source_target_predictions.jsonl"
)

OUT_DIR = Path(
    r"E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep"
    r"\research\local_validation\2026-04-24_tightness_bootstrap"
)

ENVS = ["T4", "T6", "T7", "T8"]
B1_CAPTURE = {"T4"}
P = len(B1_CAPTURE) / len(ENVS)  # = 0.25
N_BOOT = 50
SEED = 20260424


def load_pool2_utilities(path: Path):
    """Returns dict env -> {b0: np.array, b1: np.array}, indexed-aligned by example_id order."""
    by_env_pol: dict[str, dict[str, dict[str, float]]] = {
        env: {"always_b0": {}, "always_b1": {}} for env in ENVS
    }
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            env = r["environment"]
            pol = r["policy"]
            if env in by_env_pol and pol in by_env_pol[env]:
                by_env_pol[env][pol][r["example_id"]] = float(r["utility"])

    out: dict[str, dict[str, np.ndarray]] = {}
    for env in ENVS:
        b0_map = by_env_pol[env]["always_b0"]
        b1_map = by_env_pol[env]["always_b1"]
        keys = sorted(set(b0_map) & set(b1_map))
        b0 = np.array([b0_map[k] for k in keys], dtype=np.float64)
        b1 = np.array([b1_map[k] for k in keys], dtype=np.float64)
        out[env] = {"b0": b0, "b1": b1, "n": len(keys)}
    return out


def compute_tightness(env_data, b0_indices_per_env: dict[str, np.ndarray] | None = None):
    """Compute pool-2 mixture penalty + lower bound (paper-style).

    If b0_indices_per_env is provided, use those indices to subset both b0 and b1
    utility vectors per environment (paired sampling so the same example is
    used for both budget arms in a bootstrap iteration).
    """
    env_b0_mean = {}
    env_b1_mean = {}
    for env in ENVS:
        b0 = env_data[env]["b0"]
        b1 = env_data[env]["b1"]
        if b0_indices_per_env is not None:
            idx = b0_indices_per_env[env]
            b0 = b0[idx]
            b1 = b1[idx]
        env_b0_mean[env] = float(b0.mean())
        env_b1_mean[env] = float(b1.mean())

    # Macro-averages over environments
    b0_macro = float(np.mean([env_b0_mean[e] for e in ENVS]))
    b1_macro = float(np.mean([env_b1_mean[e] for e in ENVS]))
    best_unified_utility = max(b0_macro, b1_macro)
    best_unified_policy = "always_b0" if b0_macro >= b1_macro else "always_b1"

    # Oracle split: per env best of (b0_mean, b1_mean)
    oracle_per_env = [max(env_b0_mean[e], env_b1_mean[e]) for e in ENVS]
    oracle_split_utility = float(np.mean(oracle_per_env))

    empirical_penalty = oracle_split_utility - best_unified_utility

    # Lower bound: pi* = always_b0 (paper case) -> p * delta_c
    # delta_c = min over b1-capture envs of (b1_mean - b0_mean)
    deltas_b1c = [env_b1_mean[e] - env_b0_mean[e] for e in B1_CAPTURE]
    delta_c = min(deltas_b1c) if deltas_b1c else 0.0

    if best_unified_policy == "always_b0":
        lower_bound = P * max(0.0, delta_c)
    else:
        # If best unified flips to always_b1 in a bootstrap iter, use (1-p)*delta_f
        deltas_fb = [env_b0_mean[e] - env_b1_mean[e] for e in ENVS if e not in B1_CAPTURE]
        delta_f = min(deltas_fb) if deltas_fb else 0.0
        lower_bound = (1.0 - P) * max(0.0, delta_f)

    return {
        "empirical_penalty": empirical_penalty,
        "lower_bound": lower_bound,
        "delta_c": delta_c,
        "best_unified_policy": best_unified_policy,
        "best_unified_utility": best_unified_utility,
        "oracle_split_utility": oracle_split_utility,
        "env_b0_mean": env_b0_mean,
        "env_b1_mean": env_b1_mean,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    env_data = load_pool2_utilities(JSONL_PATH)
    print("Loaded data:")
    for env in ENVS:
        print(f"  {env}: n={env_data[env]['n']}")

    # ---- Baseline (no resampling) ----
    baseline = compute_tightness(env_data)
    baseline_ratio = baseline["empirical_penalty"] / max(baseline["lower_bound"], 1e-12)
    print("\nBaseline:")
    print(f"  best_unified_policy   = {baseline['best_unified_policy']}")
    print(f"  best_unified_utility  = {baseline['best_unified_utility']:.6f}")
    print(f"  oracle_split_utility  = {baseline['oracle_split_utility']:.6f}")
    print(f"  empirical_penalty     = {baseline['empirical_penalty']:.6f}")
    print(f"  delta_c (T4)          = {baseline['delta_c']:.6f}")
    print(f"  lower_bound (p*dc)    = {baseline['lower_bound']:.6f}")
    print(f"  tightness_ratio       = {baseline_ratio:.6f}")

    # Sanity check vs published 0.003491
    assert abs(baseline["empirical_penalty"] - 0.0034912109375) < 1e-6, (
        f"baseline mismatch: got {baseline['empirical_penalty']}"
    )

    # ---- Bootstrap ----
    rng = np.random.default_rng(SEED)
    rows = []
    for it in range(N_BOOT):
        idx_per_env = {
            env: rng.integers(0, env_data[env]["n"], size=env_data[env]["n"])
            for env in ENVS
        }
        res = compute_tightness(env_data, b0_indices_per_env=idx_per_env)
        # Avoid division by zero / negative lower bound
        if res["lower_bound"] > 1e-9:
            ratio = res["empirical_penalty"] / res["lower_bound"]
        else:
            ratio = float("nan")
        rows.append(
            {
                "iter": it,
                "empirical_penalty": res["empirical_penalty"],
                "lower_bound": res["lower_bound"],
                "delta_c": res["delta_c"],
                "best_unified_policy": res["best_unified_policy"],
                "tightness_ratio": ratio,
            }
        )

    # ---- CSV ----
    csv_path = OUT_DIR / "tightness_bootstrap.csv"
    with csv_path.open("w", encoding="utf-8") as fh:
        fh.write("iter,empirical_penalty,lower_bound,delta_c,best_unified_policy,tightness_ratio\n")
        for r in rows:
            fh.write(
                f"{r['iter']},{r['empirical_penalty']:.8f},{r['lower_bound']:.8f},"
                f"{r['delta_c']:.8f},{r['best_unified_policy']},{r['tightness_ratio']:.8f}\n"
            )

    # ---- Summary stats ----
    ratios = np.array([r["tightness_ratio"] for r in rows], dtype=np.float64)
    finite = ratios[np.isfinite(ratios)]
    summary = {
        "input_jsonl": str(JSONL_PATH),
        "n_bootstrap": N_BOOT,
        "seed": SEED,
        "envs": ENVS,
        "b1_capture": sorted(B1_CAPTURE),
        "p_b1_capture": P,
        "baseline": {
            "empirical_penalty": baseline["empirical_penalty"],
            "lower_bound": baseline["lower_bound"],
            "delta_c": baseline["delta_c"],
            "tightness_ratio": baseline_ratio,
            "best_unified_policy": baseline["best_unified_policy"],
        },
        "bootstrap_tightness_ratio": {
            "mean": float(finite.mean()) if finite.size else None,
            "median": float(np.median(finite)) if finite.size else None,
            "std": float(finite.std(ddof=1)) if finite.size > 1 else None,
            "min": float(finite.min()) if finite.size else None,
            "max": float(finite.max()) if finite.size else None,
            "p2_5": float(np.percentile(finite, 2.5)) if finite.size else None,
            "p97_5": float(np.percentile(finite, 97.5)) if finite.size else None,
            "frac_in_0_95_to_1_05": float(
                np.mean((finite >= 0.95) & (finite <= 1.05))
            ) if finite.size else None,
            "n_finite": int(finite.size),
            "n_nonfinite": int(N_BOOT - finite.size),
        },
        "bootstrap_empirical_penalty": {
            "mean": float(np.mean([r["empirical_penalty"] for r in rows])),
            "std": float(np.std([r["empirical_penalty"] for r in rows], ddof=1)),
        },
        "bootstrap_lower_bound": {
            "mean": float(np.mean([r["lower_bound"] for r in rows])),
            "std": float(np.std([r["lower_bound"] for r in rows], ddof=1)),
        },
    }

    summary_path = OUT_DIR / "tightness_summary.json"
    summary_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # ---- Histogram PDF ----
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.hist(finite, bins=50, edgecolor="black", linewidth=0.6, color="#4477AA")
    ax.axvline(1.0, color="#CC3311", linestyle="--", linewidth=1.2, label="tightness=1 (baseline)")
    ax.axvline(float(np.median(finite)), color="#228833", linestyle=":", linewidth=1.2,
               label=f"bootstrap median={float(np.median(finite)):.3f}")
    ax.set_xlabel("tightness ratio (empirical penalty / lower bound)")
    ax.set_ylabel("count")
    ax.set_title("50x bootstrap of mixture-penalty tightness (S2 -> T4+T6+T7+T8)")
    ax.legend(loc="best", fontsize=9)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    pdf_path = OUT_DIR / "tightness_histogram.pdf"
    fig.savefig(pdf_path)
    plt.close(fig)

    print("\nBootstrap summary:")
    print(json.dumps(summary["bootstrap_tightness_ratio"], indent=2))
    print(f"\nOutputs in: {OUT_DIR}")
    print(f"  - {csv_path.name}")
    print(f"  - {summary_path.name}")
    print(f"  - {pdf_path.name}")


if __name__ == "__main__":
    main()
