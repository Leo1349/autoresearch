# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.

| Dataset | Method | qwen25_7b | mistral_7b |
| --- | --- | --- | --- |
| gsm8k | Direct | -0.115 / 0.057 / 1.000 / 0.000 | -0.160 / 0.138 / 1.000 / 0.000 |
| gsm8k | Short-CoT | -0.180 / 0.121 / 0.000 / 1.000 | -0.194 / 0.171 / 0.000 / 1.000 |
| gsm8k | High-Compute | -0.595 / 0.536 / 0.000 / 1.000 | -0.484 / 0.462 / 0.000 / 1.000 |
| gsm8k | Difficulty Router | -0.568 / 0.509 / 0.033 / 1.000 | -0.163 / 0.141 / 0.960 / 0.000 |
| gsm8k | Unified Value Transfer | -0.115 / 0.057 / 1.000 / 0.000 | -0.160 / 0.138 / 1.000 / 0.000 |
| gsm8k | Ours: Tiny Calibration | -0.160 / 0.092 / 0.600 / 0.200 | -0.176 / 0.168 / 0.800 / 0.200 |
| math500 | Direct | -0.139 / 0.044 / 1.000 / 0.000 | -0.187 / 0.000 / 1.000 / 0.000 |
| math500 | Short-CoT | -0.204 / 0.109 / 0.000 / 1.000 | -0.283 / 0.095 / 0.000 / 0.000 |
| math500 | High-Compute | -0.557 / 0.462 / 0.000 / 1.000 | -0.667 / 0.480 / 0.000 / 0.000 |
| math500 | Difficulty Router | -0.139 / 0.044 / 1.000 / 0.000 | -0.187 / 0.000 / 1.000 / 0.000 |
| math500 | Unified Value Transfer | -0.139 / 0.044 / 1.000 / 0.000 | -0.187 / 0.000 / 1.000 / 0.000 |
| math500 | Ours: Tiny Calibration | -0.162 / 0.075 / 0.700 / 0.200 | -0.182 / 0.000 / 1.000 / 0.000 |
| strategyqa | Direct | -0.106 / 0.191 / 1.000 / 0.000 | -0.118 / 0.610 / 1.000 / 0.000 |
| strategyqa | Short-CoT | -0.043 / 0.129 / 0.000 / 1.000 | 0.353 / 0.139 / 0.000 / 1.000 |
| strategyqa | High-Compute | -0.367 / 0.453 / 0.000 / 1.000 | 0.028 / 0.464 / 0.000 / 1.000 |
| strategyqa | Difficulty Router | -0.106 / 0.191 / 1.000 / 0.000 | -0.071 / 0.564 / 1.000 / 0.087 |
| strategyqa | Unified Value Transfer | -0.106 / 0.191 / 1.000 / 0.000 | -0.118 / 0.610 / 1.000 / 0.000 |
| strategyqa | Ours: Tiny Calibration | -0.054 / 0.126 / 0.000 / 1.000 | 0.369 / 0.132 / 0.000 / 1.000 |
| commonsenseqa | Direct | -0.128 / 0.045 / 1.000 / 0.000 | -0.049 / 0.132 / 1.000 / 0.000 |
| commonsenseqa | Short-CoT | -0.192 / 0.108 / 0.000 / 1.000 | -0.039 / 0.123 / 0.000 / 1.000 |
| commonsenseqa | High-Compute | -0.577 / 0.494 / 0.000 / 1.000 | -0.353 / 0.437 / 0.000 / 1.000 |
| commonsenseqa | Difficulty Router | -0.128 / 0.045 / 1.000 / 0.000 | -0.070 / 0.154 / 0.885 / 0.167 |
| commonsenseqa | Unified Value Transfer | -0.128 / 0.045 / 1.000 / 0.000 | -0.049 / 0.132 / 1.000 / 0.000 |
| commonsenseqa | Ours: Tiny Calibration | -0.137 / 0.066 / 0.900 / 0.100 | -0.068 / 0.152 / 0.600 / 0.400 |
| bbh4 | Direct | -0.135 / 0.113 / 1.000 / 0.000 | -0.149 / 0.212 / 1.000 / 0.000 |
| bbh4 | Short-CoT | -0.106 / 0.084 / 0.000 / 1.000 | -0.031 / 0.095 / 0.000 / 1.000 |
| bbh4 | High-Compute | -0.490 / 0.468 / 0.000 / 1.000 | -0.418 / 0.481 / 0.000 / 1.000 |
| bbh4 | Difficulty Router | -0.135 / 0.113 / 1.000 / 0.000 | -0.149 / 0.212 / 1.000 / 0.000 |
| bbh4 | Unified Value Transfer | -0.135 / 0.113 / 1.000 / 0.000 | -0.149 / 0.212 / 1.000 / 0.000 |
| bbh4 | Ours: Tiny Calibration | -0.124 / 0.105 / 0.300 / 0.700 | -0.046 / 0.113 / 0.100 / 0.900 |
