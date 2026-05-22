# Mixed Targets Balanced-256 Mixture Penalty Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.075 | 0.093 | 0.081 | 156.5 | 0.640 | 0.554 |

## Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| ---: | ---: | ---: | ---: | ---: | ---: |
| -0.056 | 0.074 | 0.093 | 148.9 | 0.782 | 0.000 |

## Mixture Penalty

| Utility Gap | Regret Gap | Accuracy Gap | Cost Gap |
| ---: | ---: | ---: | ---: |
| 0.019 | 0.019 | 0.012 | -7.6 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 0.891 |
| T2 | always_b0 | 0.060 | 0.020 | 0.188 | 127.6 | 0.965 |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T5 | always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 0.891 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
