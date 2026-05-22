# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- All methods are evaluated on the same held-out target splits; tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.
- `Fallback-Safe` = select `b0` when the oracle budget is `b0`; `Capture-Rate` = exact oracle-budget match on non-`b0` examples.

| Dataset | Method | qwen25_7b | mistral_7b |
| --- | --- | --- | --- |
| gsm8k | Direct | -0.118 / 0.049 / 1.000 / 0.000 | -0.161 / 0.153 / 1.000 / 0.000 |
| gsm8k | Short-CoT | -0.189 / 0.120 / 0.000 / 0.800 | -0.186 / 0.178 / 0.000 / 0.294 |
| gsm8k | High-Compute | -0.593 / 0.525 / 0.000 / 0.000 | -0.470 / 0.462 / 0.000 / 0.706 |
| gsm8k | Difficulty Router | -0.563 / 0.494 / 0.040 / 0.000 | -0.163 / 0.156 / 0.961 / 0.000 |
| gsm8k | Unified Value Transfer | -0.118 / 0.049 / 1.000 / 0.000 | -0.161 / 0.153 / 1.000 / 0.000 |
| gsm8k | Ours: Tiny Calibration | -0.160 / 0.092 / 0.600 / 0.200 | -0.176 / 0.168 / 0.800 / 0.017 |
| math500 | Direct | -0.133 / 0.046 / 1.000 / 0.000 | -0.182 / 0.000 / 1.000 / 0.000 |
| math500 | Short-CoT | -0.200 / 0.113 / 0.000 / 0.350 | -0.277 / 0.095 / 0.000 / 0.000 |
| math500 | High-Compute | -0.546 / 0.459 / 0.000 / 0.550 | -0.662 / 0.480 / 0.000 / 0.000 |
| math500 | Difficulty Router | -0.133 / 0.046 / 1.000 / 0.000 | -0.182 / 0.000 / 1.000 / 0.000 |
| math500 | Unified Value Transfer | -0.133 / 0.046 / 1.000 / 0.000 | -0.182 / 0.000 / 1.000 / 0.000 |
| math500 | Ours: Tiny Calibration | -0.162 / 0.075 / 0.700 / 0.000 | -0.182 / 0.000 / 1.000 / 0.000 |
| strategyqa | Direct | -0.106 / 0.178 / 1.000 / 0.000 | -0.117 / 0.618 / 1.000 / 0.000 |
| strategyqa | Short-CoT | -0.054 / 0.126 / 0.000 / 0.624 | 0.369 / 0.132 / 0.000 / 0.754 |
| strategyqa | High-Compute | -0.386 / 0.458 / 0.000 / 0.376 | 0.020 / 0.481 / 0.000 / 0.246 |
| strategyqa | Difficulty Router | -0.106 / 0.178 / 1.000 / 0.000 | -0.074 / 0.575 / 1.000 / 0.041 |
| strategyqa | Unified Value Transfer | -0.106 / 0.178 / 1.000 / 0.000 | -0.117 / 0.618 / 1.000 / 0.000 |
| strategyqa | Ours: Tiny Calibration | -0.054 / 0.126 / 0.000 / 0.624 | 0.369 / 0.132 / 0.000 / 0.754 |
| commonsenseqa | Direct | -0.128 / 0.056 / 1.000 / 0.000 | -0.059 / 0.143 / 1.000 / 0.000 |
| commonsenseqa | Short-CoT | -0.185 / 0.113 / 0.000 / 0.450 | -0.050 / 0.134 / 0.000 / 0.297 |
| commonsenseqa | High-Compute | -0.566 / 0.494 / 0.000 / 0.550 | -0.357 / 0.441 / 0.000 / 0.703 |
| commonsenseqa | Difficulty Router | -0.128 / 0.056 / 1.000 / 0.000 | -0.079 / 0.163 / 0.879 / 0.183 |
| commonsenseqa | Unified Value Transfer | -0.128 / 0.056 / 1.000 / 0.000 | -0.059 / 0.143 / 1.000 / 0.000 |
| commonsenseqa | Ours: Tiny Calibration | -0.137 / 0.066 / 0.900 / 0.000 | -0.068 / 0.152 / 0.600 / 0.070 |
| bbh4 | Direct | -0.136 / 0.117 / 1.000 / 0.000 | -0.149 / 0.217 / 1.000 / 0.000 |
| bbh4 | Short-CoT | -0.102 / 0.083 / 0.000 / 1.000 | -0.028 / 0.095 / 0.000 / 0.758 |
| bbh4 | High-Compute | -0.486 / 0.468 / 0.000 / 0.000 | -0.426 / 0.493 / 0.000 / 0.242 |
| bbh4 | Difficulty Router | -0.136 / 0.117 / 1.000 / 0.000 | -0.149 / 0.217 / 1.000 / 0.000 |
| bbh4 | Unified Value Transfer | -0.136 / 0.117 / 1.000 / 0.000 | -0.149 / 0.217 / 1.000 / 0.000 |
| bbh4 | Ours: Tiny Calibration | -0.124 / 0.105 / 0.300 / 0.700 | -0.046 / 0.113 / 0.100 / 0.683 |
