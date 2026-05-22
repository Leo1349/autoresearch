# commonsenseqa / mistral_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\mistral_7b\commonsenseqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.039 | 0.123 | 0.156 | 195.6 | 0.062 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.039 | 0.123 | 0.156 | 195.6 | 0.062 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::commonsenseqa::mistral_7b::structured | always_b1 | -0.039 | 0.123 | 0.156 | 195.6 | 0.062 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.048 | 0.016 | 0.134 | 0.009 | -0.008 | -0.011 | 0.008 | 0.011 |
| 4 | -0.051 | 0.020 | 0.139 | 0.013 | -0.012 | -0.016 | 0.012 | 0.016 |
| 8 | -0.068 | 0.031 | 0.152 | 0.015 | -0.029 | -0.029 | 0.029 | 0.029 |
| 16 | -0.082 | 0.048 | 0.152 | 0.048 | -0.042 | -0.029 | 0.042 | 0.029 |
