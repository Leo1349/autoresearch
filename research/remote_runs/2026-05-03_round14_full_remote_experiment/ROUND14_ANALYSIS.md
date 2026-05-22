# Round14 Positioning Analysis

Round14 is a current-code stack and code-path reproduction, not the primary
paper-grade T12 evidence.

## What Round14 Shows

- System: `Qwen/Qwen3-8B` on StrategyQA.
- Protocol: `direct+short -> structured`, full64 target, budgets `b0/b1/b2`.
- Artifact root:
  `research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4`.
- Completed raw coverage: 576 raw rows, with complete 64-example labels for each
  prompt style.
- Target structured result:
  - Direct: `-0.106 / 0.447`
  - Short-CoT: `0.157 / 0.183`
  - High-Compute: `-0.055 / 0.395`
  - Ours: Tiny Calibration: `0.170 / 0.182`

Interpretation: the current stack still recovers a `b1`-capture target on the
same model/task family. Tiny calibration selects the short-CoT policy in all
10 seeds at `k=8`.

## Relation To R099

R099 remains the paper-grade T12 evidence.

- R099 used the larger n=256 target run from
  `research/benchmark_runs/2026-04-27_105325_extended_bench/`.
- R099 reported a stronger and more stable T12 result:
  `always_b0` utility/accuracy `-0.086 / 0.020` versus `always_b1`
  `0.224 / 0.426`, with `Delta u = +0.310`.
- R099 also contains the paper-grade calibration claim:
  tiny calibration at `k=8` reaches utility `0.224` with std `0.006`.

Therefore Round14 should be cited, if at all, as a reproducibility and
implementation-path validation: it confirms the remote stack, current code, raw
generation, label building, router, and calibration pipeline still work after
recent changes. It should not replace R099 in the paper's main evidence chain.

## Release Decision

- Use R099 as the main T12 evidence.
- Use Round14 only in reproducibility notes or appendix-level implementation
  validation if a fresh current-code run is needed.
- Do not merge Round14 full64 numbers into the main paper table in place of
  R099 n=256.

