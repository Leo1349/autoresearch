# math500 / phi4_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\phi4_mini\math500\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.152 | 0.085 | 0.000 | 151.6 | 0.875 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.152 | 0.085 | 0.000 | 151.6 | 0.875 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::math500::phi4_mini::structured | always_b0 | -0.152 | 0.085 | 0.000 | 151.6 | 0.875 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.151 | 0.001 | 0.087 | 0.003 | 0.000 | -0.002 | -0.000 | 0.002 |
| 4 | -0.151 | 0.002 | 0.087 | 0.004 | 0.000 | -0.002 | -0.000 | 0.002 |
| 8 | -0.186 | 0.029 | 0.117 | 0.022 | -0.034 | -0.032 | 0.034 | 0.032 |
| 16 | -0.165 | 0.032 | 0.099 | 0.022 | -0.014 | -0.014 | 0.014 | 0.014 |
