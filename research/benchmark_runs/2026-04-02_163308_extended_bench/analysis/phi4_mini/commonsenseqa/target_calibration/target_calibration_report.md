# commonsenseqa / phi4_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\phi4_mini\commonsenseqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.129 | 0.187 | 0.000 | 128.8 | 0.688 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.129 | 0.187 | 0.000 | 128.8 | 0.688 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::commonsenseqa::phi4_mini::structured | always_b0 | -0.129 | 0.187 | 0.000 | 128.8 | 0.688 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.129 | 0.000 | 0.190 | 0.005 | -0.000 | -0.004 | 0.000 | 0.004 |
| 4 | -0.138 | 0.018 | 0.198 | 0.017 | -0.009 | -0.011 | 0.009 | 0.011 |
| 8 | -0.141 | 0.019 | 0.204 | 0.020 | -0.012 | -0.018 | 0.012 | 0.018 |
| 16 | -0.134 | 0.016 | 0.198 | 0.021 | -0.005 | -0.011 | 0.005 | 0.011 |
