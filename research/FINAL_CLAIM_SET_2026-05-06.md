# Final Claim Set 2026-05-06

This document freezes the release claim set for the current paper package.

## Main Evidence Boundary

1. R099 is the main paper-grade T12 evidence.
   - Use `research/benchmark_runs/2026-04-27_105325_extended_bench/`.
   - Claim: Qwen3-8B on StrategyQA at n=256 is the third independently
     constructed `b1`-capture environment.
   - Main numbers: Always-B0 utility/accuracy `-0.086 / 0.020`; Always-B1
     `0.224 / 0.426`; `Delta u = +0.310`; `Delta alpha = +0.406`; tiny
     calibration at `k=8` reaches utility `0.224` with std `0.006`.

2. R104 is current-code reproducibility evidence only.
   - Use `research/remote_runs/2026-05-03_round14_full_remote_experiment/`.
   - Claim: the current remote stack, raw generation, label building,
     source-target routing, and tiny-calibration path still reproduce a
     StrategyQA `b1`-capture case on Qwen3-8B.
   - Do not replace R099's n=256 paper-grade T12 result with Round14 full64.

3. R106 is appendix-only baseline boundary evidence.
   - Use `research/remote_runs/2026-05-05_answer_confidence_lewis_lim/`.
   - Claim: a stronger Lewis-Lim-style answer-confidence gate improves over the
     older log-prob proxy on Round14 but mostly falls back because target-side
     closed-option confidence coverage is sparse.
   - Main numbers: answer-confidence Lewis-Lim utility/regret/accuracy/cost
     `0.157 / 0.183 / 0.359 / 201.9`, matching Always-B1 on the Round14 target;
     fallback rate `62/64 = 0.969`.
   - Boundary: this is an adapted confidence-gated CoT baseline over existing
     artifacts, not an exact reproduction of the original paper's full
     instrumentation. It should not enter the main result table.

## Main Paper Claims To Preserve

- The central contribution is the source-target structure diagnosis, not a
  universal router leaderboard claim.
- The primary quantitative diagnosis is mixture penalty under heterogeneous
  targets.
- SASC is a small target-side calibration remedy over a tiny pool; it is not
  claimed as the best deployable router for every task family.
- BEST-Route is reported as BEST-Route-BO1 because the artifacts do not contain
  full model-and-best-of-n reward traces.
- Label-free generation-statistic proxies remain structured negative results.

## Release Decision

The paper main text should use R099 for T12, mention R104 only in
reproducibility/release notes, and include R106 only as an appendix boundary
check if space allows. This is the safest claim set because it keeps the main
evidence chain at paper-grade scale while preserving the newest baseline
defense as transparent supporting material.
