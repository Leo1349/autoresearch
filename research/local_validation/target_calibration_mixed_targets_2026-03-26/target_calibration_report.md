# Mixed-Target Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, always_b2, delta_ridge_b0_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, global_mean_utility, group_robust_delta_threshold_b0_b1, group_robust_value_risk_fallback, prompt_style_rule_b0_b1, source_composition_two_stage_b0_b1, value_ridge_b0_b1_b2, value_risk_fallback`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.069 | 0.099 | 0.109 | 178.1 | 0.448 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.046 | 0.076 | 0.102 | 147.3 | 0.783 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 |
| T2 | always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 |
| T4 | always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 |
| T5 | always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 |
| T6 | always_b0 | -0.055 | 0.026 | 0.062 | 117.8 | 0.961 |

## Calibration Sweep

| K | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | -0.099 | 0.131 | -0.031 | -0.032 | 0.054 | 0.055 |
| 8 | -0.066 | 0.099 | 0.002 | 0.000 | 0.021 | 0.023 |
| 16 | -0.062 | 0.095 | 0.006 | 0.004 | 0.017 | 0.019 |
| 32 | -0.049 | 0.082 | 0.019 | 0.017 | 0.004 | 0.006 |
