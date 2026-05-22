# strategyqa / phi35_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\phi35_mini\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.385 | 0.068 | 0.562 | 177.8 | 0.562 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::phi35_mini::structured | always_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.231 | 0.227 | 0.232 | 0.246 | -0.154 | -0.164 | 0.154 | 0.164 |
| 4 | 0.380 | 0.029 | 0.074 | 0.002 | -0.005 | -0.006 | 0.005 | 0.006 |
| 8 | 0.356 | 0.051 | 0.076 | 0.013 | -0.029 | -0.007 | 0.029 | 0.007 |
| 16 | 0.360 | 0.128 | 0.087 | 0.030 | -0.025 | -0.018 | 0.025 | 0.018 |
