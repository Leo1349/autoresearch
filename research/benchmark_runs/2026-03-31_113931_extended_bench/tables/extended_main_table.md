# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.

| Dataset | Method | qwen25_7b |
| --- | --- | --- |
| strategyqa | Direct | -0.106 / 0.236 / 1.000 / 0.000 |
| strategyqa | Short-CoT | -0.012 / 0.142 / 0.000 / 1.000 |
| strategyqa | High-Compute | -0.305 / 0.435 / 0.000 / 1.000 |
| strategyqa | Difficulty Router | -0.106 / 0.236 / 1.000 / 0.000 |
| strategyqa | Unified Value Transfer | -0.106 / 0.236 / 1.000 / 0.000 |
| strategyqa | Ours: Tiny Calibration | -0.032 / 0.162 / 0.200 / 0.800 |
