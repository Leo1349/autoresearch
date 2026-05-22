# T4/T6/T7 Holdout Balanced-256 Mixture Penalty Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced\source_target_predictions.jsonl`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | -0.076 | 0.142 | 0.141 | 216.9 | 0.324 | 0.000 |

## Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| ---: | ---: | ---: | ---: | ---: | ---: |
| -0.069 | 0.135 | 0.143 | 211.8 | 0.322 | 0.000 |

## Mixture Penalty

| Utility Gap | Regret Gap | Accuracy Gap | Cost Gap |
| ---: | ---: | ---: | ---: |
| 0.007 | 0.007 | 0.002 | -5.1 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T7 | group_robust_value_risk_fallback | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 |
