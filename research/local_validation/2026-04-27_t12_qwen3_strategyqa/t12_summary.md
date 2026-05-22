# T12 Qwen3-8B StrategyQA Summary

Source artifacts: `research/benchmark_runs/2026-04-27_105325_extended_bench/`.

T12 is `Qwen/Qwen3-8B` on StrategyQA with 256 structured-target examples.

| Metric | Value |
|---|---:|
| always_b0 utility / accuracy / cost | -0.086 / 0.020 / 105.7 |
| always_b1 utility / accuracy / cost | +0.224 / 0.426 / 201.5 |
| Delta u | +0.310 |
| Delta alpha | +0.406 |
| lambda Delta c | 0.096 |
| Best pool2 unified | always_b1 |
| Tiny calibration k=8 utility / std | 0.224 / 0.006 |

Conclusion: T12 is a third paper-grade b1-capture environment. It is stronger
than the original broad-benchmark n=32 estimate and closes the R-A residual risk.
