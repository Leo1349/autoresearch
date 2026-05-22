# Extended Benchmark Main Table
- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.
- Target-labeled fixed-budget baselines use the exact same calibration split, but choose among a larger fixed budget menu.
| Dataset | Method | Qwen3-8B |
| --- | --- | --- |
| StrategyQA | Direct | -0.106 / 0.447 / 1.000 / 0.000 |
| StrategyQA | Short-CoT | 0.157 / 0.183 / 0.000 / 1.000 |
| StrategyQA | High-Compute | -0.055 / 0.395 / 0.000 / 1.000 |
| StrategyQA | BEST-Route-BO1 | -0.106 / 0.447 / 1.000 / 0.000 |
| StrategyQA | Difficulty Router | -0.106 / 0.447 / 1.000 / 0.000 |
| StrategyQA | Confidence / Early-stop | -0.106 / 0.447 / 1.000 / 0.000 |
| StrategyQA | Unified Value Transfer | -0.106 / 0.447 / 1.000 / 0.000 |
| StrategyQA | Target-Only Best Fixed Budget | 0.170 / 0.182 / 0.000 / 1.000 |
| StrategyQA | Ours: Tiny Calibration | 0.170 / 0.182 / 0.000 / 1.000 |
