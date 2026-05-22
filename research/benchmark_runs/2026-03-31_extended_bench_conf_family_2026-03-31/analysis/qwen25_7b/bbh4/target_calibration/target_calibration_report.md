# bbh4 / qwen25_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\qwen25_7b\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.106 | 0.084 | 0.125 | 230.8 | 0.125 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::qwen25_7b::structured | always_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.135 | 0.001 | 0.121 | 0.000 | -0.029 | -0.037 | 0.029 | 0.037 |
| 4 | -0.131 | 0.004 | 0.116 | 0.020 | -0.025 | -0.032 | 0.025 | 0.032 |
| 8 | -0.124 | 0.019 | 0.105 | 0.030 | -0.018 | -0.021 | 0.018 | 0.021 |
| 16 | -0.147 | 0.040 | 0.105 | 0.033 | -0.041 | -0.021 | 0.041 | 0.021 |
