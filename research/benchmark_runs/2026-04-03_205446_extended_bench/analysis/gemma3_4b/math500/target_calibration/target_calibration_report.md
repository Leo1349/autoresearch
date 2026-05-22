# math500 / gemma3_4b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-03_205446_extended_bench\analysis\gemma3_4b\math500\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.159 | 0.036 | 0.000 | 158.8 | 0.953 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.159 | 0.036 | 0.000 | 158.8 | 0.953 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::math500::gemma3_4b::structured | always_b0 | -0.159 | 0.036 | 0.000 | 158.8 | 0.953 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.158 | 0.001 | 0.038 | 0.000 | 0.000 | -0.001 | -0.000 | 0.001 |
| 4 | -0.159 | 0.002 | 0.038 | 0.003 | 0.000 | -0.002 | -0.000 | 0.002 |
| 8 | -0.192 | 0.041 | 0.065 | 0.032 | -0.033 | -0.028 | 0.033 | 0.028 |
| 16 | -0.168 | 0.026 | 0.044 | 0.022 | -0.009 | -0.007 | 0.009 | 0.007 |
