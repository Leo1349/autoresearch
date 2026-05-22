# bbh4 / phi35_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\phi35_mini\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.086 | 0.178 | 0.156 | 242.2 | 0.156 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.086 | 0.178 | 0.156 | 242.2 | 0.156 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::phi35_mini::structured | always_b1 | -0.086 | 0.178 | 0.156 | 242.2 | 0.156 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.142 | 0.011 | 0.233 | 0.025 | -0.056 | -0.055 | 0.056 | 0.055 |
| 4 | -0.140 | 0.015 | 0.241 | 0.031 | -0.054 | -0.062 | 0.054 | 0.062 |
| 8 | -0.114 | 0.033 | 0.205 | 0.044 | -0.028 | -0.027 | 0.028 | 0.027 |
| 16 | -0.108 | 0.053 | 0.220 | 0.061 | -0.022 | -0.042 | 0.022 | 0.042 |
