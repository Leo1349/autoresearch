# math500 / qwen3_8b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\qwen3_8b\math500\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.029 | 0.142 | 0.125 | 154.4 | 0.797 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::math500::qwen3_8b::structured | always_b0 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.033 | 0.015 | 0.148 | 0.011 | -0.004 | -0.006 | 0.004 | 0.006 |
| 4 | -0.043 | 0.024 | 0.159 | 0.016 | -0.013 | -0.017 | 0.013 | 0.017 |
| 8 | -0.044 | 0.031 | 0.163 | 0.021 | -0.015 | -0.022 | 0.015 | 0.022 |
| 16 | -0.039 | 0.029 | 0.169 | 0.019 | -0.009 | -0.027 | 0.009 | 0.027 |
