# commonsenseqa / gemma3_4b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-03_205446_extended_bench\analysis\gemma3_4b\commonsenseqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.137 | 0.022 | 0.000 | 136.8 | 0.969 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.137 | 0.022 | 0.000 | 136.8 | 0.969 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::commonsenseqa::gemma3_4b::structured | always_b0 | -0.137 | 0.022 | 0.000 | 136.8 | 0.969 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.146 | 0.029 | 0.031 | 0.024 | -0.010 | -0.009 | 0.010 | 0.009 |
| 4 | -0.147 | 0.029 | 0.032 | 0.024 | -0.010 | -0.010 | 0.010 | 0.010 |
| 8 | -0.146 | 0.029 | 0.033 | 0.024 | -0.010 | -0.011 | 0.010 | 0.011 |
| 16 | -0.137 | 0.000 | 0.019 | 0.010 | -0.000 | 0.003 | 0.000 | -0.003 |
