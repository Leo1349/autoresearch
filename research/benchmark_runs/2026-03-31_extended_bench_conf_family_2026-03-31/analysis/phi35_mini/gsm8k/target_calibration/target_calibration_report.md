# gsm8k / phi35_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\phi35_mini\gsm8k\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.161 | 0.000 | 0.000 | 161.2 | 1.000 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.161 | 0.000 | 0.000 | 161.2 | 1.000 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::gsm8k::phi35_mini::structured | always_b0 | -0.161 | 0.000 | 0.000 | 161.2 | 1.000 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.161 | 0.001 | 0.000 | 0.000 | -0.000 | 0.000 | 0.000 | 0.000 |
| 4 | -0.161 | 0.001 | 0.000 | 0.000 | -0.000 | 0.000 | 0.000 | 0.000 |
| 8 | -0.161 | 0.002 | 0.000 | 0.000 | -0.000 | 0.000 | 0.000 | 0.000 |
| 16 | -0.162 | 0.005 | 0.000 | 0.000 | -0.001 | 0.000 | 0.001 | 0.000 |
