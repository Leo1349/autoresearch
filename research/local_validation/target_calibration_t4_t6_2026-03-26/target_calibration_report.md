# T4/T6 Target Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, always_b2, delta_ridge_b0_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, global_mean_utility, group_robust_delta_threshold_b0_b1, group_robust_value_risk_fallback, prompt_style_rule_b0_b1, source_composition_two_stage_b0_b1, value_ridge_b0_b1_b2, value_risk_fallback`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.052 | 0.129 | 0.143 | 194.5 | 0.117 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.025 | 0.102 | 0.135 | 159.5 | 0.584 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |

## Calibration Sweep

| K | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | -0.052 | 0.129 | -0.000 | 0.000 | 0.027 | 0.027 |
| 8 | -0.038 | 0.116 | 0.014 | 0.013 | 0.013 | 0.015 |
| 16 | -0.041 | 0.117 | 0.011 | 0.011 | 0.016 | 0.016 |
| 32 | -0.046 | 0.121 | 0.005 | 0.007 | 0.022 | 0.020 |
