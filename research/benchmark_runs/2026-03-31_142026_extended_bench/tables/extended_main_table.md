# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- All methods are evaluated on the same held-out target splits; tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.
- `Fallback-Safe` = select `b0` when the oracle budget is `b0`; `Capture-Rate` = exact oracle-budget match on non-`b0` examples.

| Dataset | Method | phi35_mini |
| --- | --- | --- |
| gsm8k | Direct | -0.161 / 0.000 / 1.000 / 0.000 |
| gsm8k | Short-CoT | -0.257 / 0.095 / 0.000 / 0.000 |
| gsm8k | High-Compute | -0.641 / 0.480 / 0.000 / 0.000 |
| gsm8k | Difficulty Router | -0.244 / 0.083 / 0.129 / 0.000 |
| gsm8k | Unified Value Transfer | -0.161 / 0.000 / 1.000 / 0.000 |
| gsm8k | Ours: Tiny Calibration | -0.161 / 0.000 / 1.000 / 0.000 |
| math500 | Direct | -0.179 / 0.000 / 1.000 / 0.000 |
| math500 | Short-CoT | -0.275 / 0.096 / 0.000 / 0.000 |
| math500 | High-Compute | -0.659 / 0.480 / 0.000 / 0.000 |
| math500 | Difficulty Router | -0.180 / 0.002 / 0.983 / 0.000 |
| math500 | Unified Value Transfer | -0.179 / 0.000 / 1.000 / 0.000 |
| math500 | Ours: Tiny Calibration | -0.179 / 0.000 / 1.000 / 0.000 |
| strategyqa | Direct | -0.116 / 0.547 / 1.000 / 0.000 |
| strategyqa | Short-CoT | 0.356 / 0.076 / 0.000 / 0.882 |
| strategyqa | High-Compute | 0.033 / 0.399 / 0.000 / 0.118 |
| strategyqa | Difficulty Router | 0.033 / 0.399 / 0.000 / 0.118 |
| strategyqa | Unified Value Transfer | -0.116 / 0.547 / 1.000 / 0.000 |
| strategyqa | Ours: Tiny Calibration | 0.356 / 0.076 / 0.000 / 0.882 |
| commonsenseqa | Direct | -0.144 / 0.648 / 1.000 / 0.000 |
| commonsenseqa | Short-CoT | 0.425 / 0.079 / 0.000 / 0.876 |
| commonsenseqa | High-Compute | -0.009 / 0.513 / 0.000 / 0.124 |
| commonsenseqa | Difficulty Router | 0.425 / 0.079 / 0.000 / 0.876 |
| commonsenseqa | Unified Value Transfer | -0.144 / 0.648 / 1.000 / 0.000 |
| commonsenseqa | Ours: Tiny Calibration | 0.425 / 0.079 / 0.000 / 0.876 |
| bbh4 | Direct | -0.147 / 0.238 / 1.000 / 0.000 |
| bbh4 | Short-CoT | -0.080 / 0.171 / 0.000 / 0.478 |
| bbh4 | High-Compute | -0.290 / 0.380 / 0.000 / 0.522 |
| bbh4 | Difficulty Router | -0.165 / 0.256 / 0.943 / 0.000 |
| bbh4 | Unified Value Transfer | -0.147 / 0.238 / 1.000 / 0.000 |
| bbh4 | Ours: Tiny Calibration | -0.114 / 0.205 / 0.300 / 0.304 |
