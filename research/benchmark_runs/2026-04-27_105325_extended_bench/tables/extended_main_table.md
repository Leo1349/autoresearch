# Extended Benchmark Main Table
- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.
| Dataset | Method | Qwen3-8B |
| --- | --- | --- |
| StrategyQA | Direct | -0.086 / 0.481 / 1.000 / 0.000 |
| StrategyQA | Short-CoT | 0.224 / 0.171 / 0.000 / 1.000 |
| StrategyQA | High-Compute | -0.035 / 0.430 / 0.000 / 1.000 |
| StrategyQA | Difficulty Router | -0.088 / 0.483 / 0.990 / 0.000 |
| StrategyQA | Confidence / Early-stop | -0.086 / 0.481 / 1.000 / 0.000 |
| StrategyQA | Unified Value Transfer | -0.086 / 0.481 / 1.000 / 0.000 |
| StrategyQA | Ours: Tiny Calibration | 0.224 / 0.171 / 0.000 / 1.000 |
