# strategyqa / qwen25_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\qwen25_7b\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.043 | 0.129 | 0.156 | 199.6 | 0.156 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::qwen25_7b::structured | always_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.090 | 0.019 | 0.173 | 0.036 | -0.047 | -0.044 | 0.047 | 0.044 |
| 4 | -0.077 | 0.024 | 0.164 | 0.038 | -0.033 | -0.036 | 0.033 | 0.036 |
| 8 | -0.054 | 0.028 | 0.126 | 0.012 | -0.011 | 0.002 | 0.011 | -0.002 |
| 16 | -0.069 | 0.039 | 0.182 | 0.069 | -0.025 | -0.053 | 0.025 | 0.053 |
