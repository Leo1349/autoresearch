# gsm8k / qwen25_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\qwen25_7b\gsm8k\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.115 | 0.057 | 0.031 | 146.6 | 0.938 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.115 | 0.057 | 0.031 | 146.6 | 0.938 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::gsm8k::qwen25_7b::structured | always_b0 | -0.115 | 0.057 | 0.031 | 146.6 | 0.938 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.126 | 0.029 | 0.067 | 0.020 | -0.011 | -0.010 | 0.011 | 0.010 |
| 4 | -0.128 | 0.030 | 0.068 | 0.022 | -0.012 | -0.011 | 0.012 | 0.011 |
| 8 | -0.160 | 0.056 | 0.092 | 0.031 | -0.045 | -0.035 | 0.045 | 0.035 |
| 16 | -0.132 | 0.048 | 0.078 | 0.043 | -0.017 | -0.021 | 0.017 | 0.021 |
