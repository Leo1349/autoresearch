# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.

| Dataset | Method | Gemma-3-4B |
| --- | --- | --- |
| GSM8K | Direct | -0.153 / 0.115 / 1.000 / 0.000 |
| GSM8K | Short-CoT | -0.140 / 0.102 / 0.000 / 1.000 |
| GSM8K | High-Compute | -0.493 / 0.455 / 0.000 / 1.000 |
| GSM8K | Difficulty Router | -0.122 / 0.084 / 0.218 / 1.000 |
| GSM8K | Confidence / Early-stop | -0.140 / 0.102 / 0.000 / 1.000 |
| GSM8K | Unified Value Transfer | -0.153 / 0.115 / 1.000 / 0.000 |
| GSM8K | Ours: Tiny Calibration | -0.144 / 0.109 / 0.200 / 0.800 |
| MATH-500 | Direct | -0.159 / 0.036 / 1.000 / 0.000 |
| MATH-500 | Short-CoT | -0.224 / 0.101 / 0.000 / 1.000 |
| MATH-500 | High-Compute | -0.592 / 0.469 / 0.000 / 1.000 |
| MATH-500 | Difficulty Router | -0.159 / 0.036 / 1.000 / 0.000 |
| MATH-500 | Confidence / Early-stop | -0.159 / 0.036 / 1.000 / 0.000 |
| MATH-500 | Unified Value Transfer | -0.159 / 0.036 / 1.000 / 0.000 |
| MATH-500 | Ours: Tiny Calibration | -0.192 / 0.065 / 0.600 / 0.400 |
| StrategyQA | Direct | -0.114 / 0.416 / 1.000 / 0.000 |
| StrategyQA | Short-CoT | 0.197 / 0.106 / 0.000 / 1.000 |
| StrategyQA | High-Compute | -0.219 / 0.521 / 0.000 / 1.000 |
| StrategyQA | Difficulty Router | 0.094 / 0.208 / 0.188 / 0.719 |
| StrategyQA | Confidence / Early-stop | 0.197 / 0.106 / 0.000 / 1.000 |
| StrategyQA | Unified Value Transfer | -0.114 / 0.416 / 1.000 / 0.000 |
| StrategyQA | Ours: Tiny Calibration | 0.194 / 0.106 / 0.000 / 1.000 |
| CommonsenseQA | Direct | -0.137 / 0.022 / 1.000 / 0.000 |
| CommonsenseQA | Short-CoT | -0.217 / 0.103 / 0.000 / 1.000 |
| CommonsenseQA | High-Compute | -0.601 / 0.487 / 0.000 / 1.000 |
| CommonsenseQA | Difficulty Router | -0.217 / 0.103 / 0.000 / 1.000 |
| CommonsenseQA | Confidence / Early-stop | -0.217 / 0.103 / 0.000 / 1.000 |
| CommonsenseQA | Unified Value Transfer | -0.137 / 0.022 / 1.000 / 0.000 |
| CommonsenseQA | Ours: Tiny Calibration | -0.146 / 0.033 / 0.900 / 0.100 |
| BBH-4 | Direct | -0.093 / 0.356 / 1.000 / 0.000 |
| BBH-4 | Short-CoT | 0.092 / 0.170 / 0.000 / 1.000 |
| BBH-4 | High-Compute | -0.151 / 0.414 / 0.000 / 1.000 |
| BBH-4 | Difficulty Router | 0.078 / 0.184 / 0.000 / 0.966 |
| BBH-4 | Confidence / Early-stop | 0.092 / 0.170 / 0.000 / 1.000 |
| BBH-4 | Unified Value Transfer | 0.116 / 0.146 / 0.343 / 0.862 |
| BBH-4 | Ours: Tiny Calibration | 0.028 / 0.243 / 0.300 / 0.700 |
