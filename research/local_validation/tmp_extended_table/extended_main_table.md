# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- Tiny calibration uses `k=8` target examples and seeds `0,1,2`.

| Dataset | Method | qwen25_7b |
| --- | --- | --- |
| gsm8k | Direct | -0.110 / 0.142 / 1.000 / 0.000 |
| gsm8k | Short-CoT | -0.097 / 0.130 / 0.000 / 1.000 |
| gsm8k | High-Compute | -0.421 / 0.453 / 0.000 / 1.000 |
| gsm8k | Difficulty Router |  |
| gsm8k | Unified Value Transfer | -0.090 / 0.122 / 0.399 / 0.715 |
| gsm8k | Ours: Tiny Calibration | -0.096 / 0.053 / 1.000 / 0.000 |
