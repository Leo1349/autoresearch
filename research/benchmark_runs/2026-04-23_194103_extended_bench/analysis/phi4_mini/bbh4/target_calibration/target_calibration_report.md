# bbh4 / phi4_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-23_194103_extended_bench\analysis\phi4_mini\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.113 | 0.113 | 0.309 | 195.8 | 0.281 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::phi4_mini::structured | always_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.005 | 0.106 | 0.222 | 0.108 | -0.108 | -0.109 | 0.108 | 0.109 |
| 4 | 0.047 | 0.098 | 0.179 | 0.100 | -0.065 | -0.066 | 0.065 | 0.066 |
| 8 | 0.090 | 0.065 | 0.136 | 0.066 | -0.023 | -0.023 | 0.023 | 0.023 |
| 16 | 0.110 | 0.008 | 0.114 | 0.002 | -0.003 | -0.001 | 0.003 | 0.001 |
