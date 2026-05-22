# commonsenseqa / phi35_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\phi35_mini\commonsenseqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.399 | 0.083 | 0.625 | 225.8 | 0.625 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::commonsenseqa::phi35_mini::structured | always_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.339 | 0.162 | 0.143 | 0.169 | -0.060 | -0.060 | 0.060 | 0.060 |
| 4 | 0.410 | 0.036 | 0.079 | 0.017 | 0.011 | 0.003 | -0.011 | -0.003 |
| 8 | 0.425 | 0.057 | 0.079 | 0.025 | 0.026 | 0.004 | -0.026 | -0.004 |
| 16 | 0.387 | 0.099 | 0.070 | 0.040 | -0.012 | 0.013 | 0.012 | -0.013 |
