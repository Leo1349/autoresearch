# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.

| Dataset | Method | Qwen3-8B | Phi-4-mini |
| --- | --- | --- | --- |
| GSM8K | Direct | -0.148 / 0.329 / 1.000 / 0.000 | -0.144 / 0.308 / 1.000 / 0.000 |
| GSM8K | Short-CoT | 0.085 / 0.097 / 0.000 / 1.000 | 0.048 / 0.116 / 0.000 / 1.000 |
| GSM8K | High-Compute | -0.237 / 0.419 / 0.000 / 1.000 | -0.256 / 0.420 / 0.000 / 1.000 |
| GSM8K | Difficulty Router | -0.148 / 0.329 / 1.000 / 0.000 | -0.249 / 0.413 / 0.050 / 0.958 |
| GSM8K | Confidence / Early-stop | -0.007 / 0.188 / 0.128 / 0.720 | 0.003 / 0.161 / 0.175 / 0.750 |
| GSM8K | Unified Value Transfer | -0.148 / 0.329 / 1.000 / 0.000 | -0.144 / 0.308 / 1.000 / 0.000 |
| GSM8K | Ours: Tiny Calibration | 0.098 / 0.093 / 0.000 / 1.000 | 0.044 / 0.116 / 0.000 / 1.000 |
| MATH-500 | Direct | -0.029 / 0.142 / 1.000 / 0.000 | -0.152 / 0.085 / 1.000 / 0.000 |
| MATH-500 | Short-CoT | -0.063 / 0.175 / 0.000 / 1.000 | -0.198 / 0.131 / 0.000 / 1.000 |
| MATH-500 | High-Compute | -0.384 / 0.497 / 0.000 / 1.000 | -0.519 / 0.453 / 0.000 / 1.000 |
| MATH-500 | Difficulty Router | -0.029 / 0.142 / 1.000 / 0.000 | -0.152 / 0.085 / 1.000 / 0.000 |
| MATH-500 | Confidence / Early-stop | -0.029 / 0.142 / 1.000 / 0.000 | -0.207 / 0.141 / 0.071 / 0.875 |
| MATH-500 | Unified Value Transfer | -0.029 / 0.142 / 1.000 / 0.000 | -0.152 / 0.085 / 1.000 / 0.000 |
| MATH-500 | Ours: Tiny Calibration | -0.044 / 0.163 / 0.600 / 0.400 | -0.186 / 0.117 / 0.400 / 0.600 |
| StrategyQA | Direct | -0.106 / 0.422 / 1.000 / 0.000 | -0.106 / 0.421 / 1.000 / 0.000 |
| StrategyQA | Short-CoT | 0.157 / 0.159 / 0.000 / 1.000 | 0.051 / 0.264 / 0.000 / 1.000 |
| StrategyQA | High-Compute | -0.149 / 0.465 / 0.000 / 1.000 | 0.055 / 0.260 / 0.000 / 1.000 |
| StrategyQA | Difficulty Router | -0.106 / 0.422 / 1.000 / 0.000 | -0.106 / 0.421 / 1.000 / 0.000 |
| StrategyQA | Confidence / Early-stop | -0.106 / 0.422 / 1.000 / 0.000 | 0.051 / 0.264 / 0.000 / 1.000 |
| StrategyQA | Unified Value Transfer | -0.106 / 0.422 / 1.000 / 0.000 | -0.106 / 0.421 / 1.000 / 0.000 |
| StrategyQA | Ours: Tiny Calibration | 0.170 / 0.159 / 0.000 / 1.000 | -0.002 / 0.326 / 0.300 / 0.700 |
| CommonsenseQA | Direct | -0.113 / 0.255 / 1.000 / 0.000 | -0.129 / 0.187 / 1.000 / 0.000 |
| CommonsenseQA | Short-CoT | -0.053 / 0.195 / 0.000 / 1.000 | -0.161 / 0.219 / 0.000 / 1.000 |
| CommonsenseQA | High-Compute | -0.265 / 0.407 / 0.000 / 1.000 | -0.328 / 0.386 / 0.000 / 1.000 |
| CommonsenseQA | Difficulty Router | -0.113 / 0.255 / 1.000 / 0.000 | -0.129 / 0.187 / 1.000 / 0.000 |
| CommonsenseQA | Confidence / Early-stop | -0.113 / 0.255 / 1.000 / 0.000 | -0.328 / 0.386 / 0.000 / 1.000 |
| CommonsenseQA | Unified Value Transfer | -0.113 / 0.255 / 1.000 / 0.000 | -0.129 / 0.187 / 1.000 / 0.000 |
| CommonsenseQA | Ours: Tiny Calibration | -0.068 / 0.212 / 0.200 / 0.800 | -0.141 / 0.204 / 0.700 / 0.300 |
| BBH-4 | Direct | -0.089 / 0.469 / 1.000 / 0.000 | -0.102 / 0.310 / 1.000 / 0.000 |
| BBH-4 | Short-CoT | 0.253 / 0.127 / 0.000 / 1.000 | 0.086 / 0.122 / 0.000 / 1.000 |
| BBH-4 | High-Compute | -0.038 / 0.417 / 0.000 / 1.000 | -0.221 / 0.429 / 0.000 / 1.000 |
| BBH-4 | Difficulty Router | -0.089 / 0.469 / 1.000 / 0.000 | -0.102 / 0.310 / 1.000 / 0.000 |
| BBH-4 | Confidence / Early-stop | -0.089 / 0.469 / 1.000 / 0.000 | -0.102 / 0.310 / 1.000 / 0.000 |
| BBH-4 | Unified Value Transfer | -0.089 / 0.469 / 1.000 / 0.000 | -0.102 / 0.310 / 1.000 / 0.000 |
| BBH-4 | Ours: Tiny Calibration | 0.267 / 0.124 / 0.000 / 1.000 | 0.072 / 0.146 / 0.100 / 0.900 |
