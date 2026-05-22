# bbh4 / gemma3_4b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-03_205446_extended_bench\analysis\gemma3_4b\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.092 | 0.170 | 0.328 | 236.0 | 0.312 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.092 | 0.170 | 0.328 | 236.0 | 0.312 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::gemma3_4b::structured | always_b1 | 0.092 | 0.170 | 0.328 | 236.0 | 0.312 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.044 | 0.079 | 0.310 | 0.088 | -0.136 | -0.139 | 0.136 | 0.139 |
| 4 | -0.007 | 0.092 | 0.275 | 0.099 | -0.100 | -0.105 | 0.100 | 0.105 |
| 8 | 0.028 | 0.088 | 0.243 | 0.098 | -0.065 | -0.072 | 0.065 | 0.072 |
| 16 | 0.095 | 0.040 | 0.175 | 0.018 | 0.002 | -0.004 | -0.002 | 0.004 |
