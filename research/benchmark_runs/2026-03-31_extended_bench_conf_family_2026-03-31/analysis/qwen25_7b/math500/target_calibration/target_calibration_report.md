# math500 / qwen25_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\qwen25_7b\math500\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.139 | 0.044 | 0.031 | 170.7 | 0.938 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.139 | 0.044 | 0.031 | 170.7 | 0.938 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::math500::qwen25_7b::structured | always_b0 | -0.139 | 0.044 | 0.031 | 170.7 | 0.938 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.146 | 0.030 | 0.052 | 0.021 | -0.007 | -0.008 | 0.007 | 0.008 |
| 4 | -0.143 | 0.032 | 0.055 | 0.020 | -0.003 | -0.011 | 0.003 | 0.011 |
| 8 | -0.162 | 0.053 | 0.075 | 0.024 | -0.022 | -0.030 | 0.022 | 0.030 |
| 16 | -0.131 | 0.029 | 0.053 | 0.037 | 0.009 | -0.008 | -0.009 | 0.008 |
