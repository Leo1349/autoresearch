# Extended Benchmark Main Table
- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.
| Dataset | Method | Phi-4-mini |
| --- | --- | --- |
| BBH-4 | Direct | -0.101 / 0.327 / 1.000 / 0.000 |
| BBH-4 | Short-CoT | 0.113 / 0.113 / 0.000 / 1.000 |
| BBH-4 | High-Compute | -0.242 / 0.468 / 0.000 / 1.000 |
| BBH-4 | Difficulty Router | -0.101 / 0.327 / 1.000 / 0.000 |
| BBH-4 | Confidence / Early-stop | -0.043 / 0.269 / 0.069 / 0.454 |
| BBH-4 | Unified Value Transfer | -0.101 / 0.327 / 1.000 / 0.000 |
| BBH-4 | Ours: Tiny Calibration | 0.090 / 0.136 / 0.100 / 0.900 |
