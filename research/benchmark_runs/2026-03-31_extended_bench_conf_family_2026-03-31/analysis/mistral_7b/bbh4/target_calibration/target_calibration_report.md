# bbh4 / mistral_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\mistral_7b\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.031 | 0.095 | 0.188 | 218.5 | 0.188 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.031 | 0.095 | 0.188 | 218.5 | 0.188 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::mistral_7b::structured | always_b1 | -0.031 | 0.095 | 0.188 | 218.5 | 0.188 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.120 | 0.044 | 0.186 | 0.062 | -0.089 | -0.092 | 0.089 | 0.092 |
| 4 | -0.115 | 0.048 | 0.198 | 0.068 | -0.084 | -0.104 | 0.084 | 0.104 |
| 8 | -0.046 | 0.049 | 0.113 | 0.059 | -0.015 | -0.019 | 0.015 | 0.019 |
| 16 | -0.073 | 0.071 | 0.131 | 0.071 | -0.042 | -0.036 | 0.042 | 0.036 |
