# T4/T6/T7 Holdout Balanced-256 Explicit Mixture Penalty Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.090 | 0.122 | 0.092 | 182.4 | 0.392 | 0.376 |

## Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| ---: | ---: | ---: | ---: | ---: | ---: |
| -0.067 | 0.100 | 0.113 | 180.7 | 0.534 | 0.000 |

## Mixture Penalty

| Utility Gap | Regret Gap | Accuracy Gap | Cost Gap |
| ---: | ---: | ---: | ---: |
| 0.023 | 0.023 | 0.021 | -1.7 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | group_robust_value_risk_fallback | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 |
