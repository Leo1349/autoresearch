# commonsenseqa / qwen3_8b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\qwen3_8b\commonsenseqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.053 | 0.195 | 0.172 | 225.1 | 0.156 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.053 | 0.195 | 0.172 | 225.1 | 0.156 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::commonsenseqa::qwen3_8b::structured | always_b1 | -0.053 | 0.195 | 0.172 | 225.1 | 0.156 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.098 | 0.023 | 0.240 | 0.029 | -0.045 | -0.045 | 0.045 | 0.045 |
| 4 | -0.093 | 0.025 | 0.237 | 0.035 | -0.039 | -0.042 | 0.039 | 0.042 |
| 8 | -0.068 | 0.028 | 0.212 | 0.038 | -0.015 | -0.017 | 0.015 | 0.017 |
| 16 | -0.076 | 0.032 | 0.224 | 0.044 | -0.022 | -0.029 | 0.022 | 0.029 |
