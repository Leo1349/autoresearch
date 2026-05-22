# commonsenseqa / qwen25_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\qwen25_7b\commonsenseqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.128 | 0.045 | 0.000 | 128.1 | 0.938 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::commonsenseqa::qwen25_7b::structured | always_b0 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.138 | 0.029 | 0.054 | 0.019 | -0.009 | -0.009 | 0.009 | 0.009 |
| 4 | -0.137 | 0.029 | 0.058 | 0.019 | -0.009 | -0.013 | 0.009 | 0.013 |
| 8 | -0.137 | 0.028 | 0.066 | 0.017 | -0.009 | -0.021 | 0.009 | 0.021 |
| 16 | -0.128 | 0.001 | 0.042 | 0.038 | 0.000 | 0.003 | -0.000 | -0.003 |
