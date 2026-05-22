# gsm8k / phi4_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\phi4_mini\gsm8k\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.048 | 0.116 | 0.281 | 233.2 | 0.281 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::gsm8k::phi4_mini::structured | always_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.052 | 0.092 | 0.214 | 0.102 | -0.100 | -0.099 | 0.100 | 0.099 |
| 4 | 0.027 | 0.057 | 0.136 | 0.064 | -0.021 | -0.020 | 0.021 | 0.020 |
| 8 | 0.044 | 0.015 | 0.116 | 0.007 | -0.004 | -0.001 | 0.004 | 0.001 |
| 16 | 0.035 | 0.039 | 0.120 | 0.006 | -0.013 | -0.004 | 0.013 | 0.004 |
