# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S2`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S2': 128}`
- Test counts: `{'T1': 128, 'T2': 128, 'T4': 128, 'T5': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.065 | 0.109 | 0.117 | 181.8 | 0.508 | 0.475 | 0.107 | 0.471 |
| source_composition_two_stage_b0_b1 | -0.065 | 0.109 | 0.117 | 181.8 | 0.508 | 0.475 | 0.107 | 0.471 |
| always_b0 | -0.072 | 0.117 | 0.061 | 132.7 | 1.000 | 0.836 | 0.164 | 0.000 |
| group_robust_value_risk_fallback | -0.079 | 0.123 | 0.127 | 205.6 | 0.312 | 0.312 | 0.109 | 0.113 |
| value_risk_fallback | -0.079 | 0.123 | 0.127 | 205.6 | 0.312 | 0.312 | 0.109 | 0.113 |
| delta_threshold_b0_b1 | -0.089 | 0.134 | 0.133 | 222.0 | 0.107 | 0.104 | 0.092 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.089 | 0.134 | 0.133 | 222.0 | 0.107 | 0.104 | 0.092 | 0.000 |
| delta_ridge_b0_b1 | -0.092 | 0.136 | 0.133 | 224.5 | 0.080 | 0.080 | 0.092 | 0.000 |
| always_b1 | -0.092 | 0.137 | 0.133 | 224.8 | 1.000 | 0.076 | 0.092 | 0.000 |
| global_mean_utility | -0.092 | 0.137 | 0.133 | 224.8 | 0.076 | 0.076 | 0.092 | 0.000 |
| value_ridge_b0_b1_b2 | -0.092 | 0.137 | 0.131 | 222.9 | 0.213 | 0.213 | 0.121 | 0.000 |
| prompt_style_rule_b0_b1 | -0.101 | 0.145 | 0.080 | 180.9 | 0.469 | 0.412 | 0.145 | 0.000 |
| always_b2 | -0.434 | 0.478 | 0.174 | 607.6 | 1.000 | 0.088 | 0.906 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.146 | 0.081 | 0.055 | 200.6 | 0.500 | 0.477 | 0.062 | 0.453 |
| source_composition_two_stage_b0_b1 | -0.146 | 0.081 | 0.055 | 200.6 | 0.500 | 0.477 | 0.062 | 0.453 |
| group_robust_value_risk_fallback | -0.180 | 0.115 | 0.047 | 226.8 | 0.219 | 0.219 | 0.070 | 0.086 |
| value_risk_fallback | -0.180 | 0.115 | 0.047 | 226.8 | 0.219 | 0.219 | 0.070 | 0.086 |
| value_ridge_b0_b1_b2 | -0.188 | 0.123 | 0.047 | 235.1 | 0.133 | 0.133 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.192 | 0.127 | 0.047 | 238.8 | 0.102 | 0.094 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.192 | 0.127 | 0.047 | 238.8 | 0.102 | 0.094 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.196 | 0.131 | 0.047 | 243.3 | 0.055 | 0.055 | 0.070 | 0.000 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.000 |
| delta_support_guard_b0_b1 | 0.064 | 0.051 | 0.219 | 154.8 | 0.641 | 0.633 | 0.031 | 0.648 |
| source_composition_two_stage_b0_b1 | 0.064 | 0.051 | 0.219 | 154.8 | 0.641 | 0.633 | 0.031 | 0.648 |
| group_robust_value_risk_fallback | 0.051 | 0.065 | 0.227 | 175.8 | 0.586 | 0.586 | 0.070 | 0.234 |
| value_risk_fallback | 0.051 | 0.065 | 0.227 | 175.8 | 0.586 | 0.586 | 0.070 | 0.234 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 | 0.000 |
| delta_ridge_b0_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 | 0.000 |
| delta_threshold_b0_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 0.016 | 0.016 | 0.023 | 0.000 |
| global_mean_utility | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 0.016 | 0.016 | 0.023 | 0.000 |
| value_ridge_b0_b1_b2 | -0.006 | 0.121 | 0.219 | 224.6 | 0.352 | 0.352 | 0.141 | 0.000 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_ridge_b0_b1_b2 | 0.014 | 0.180 | 0.211 | 197.1 | 0.234 | 0.234 | 0.203 | 0.000 |
| delta_threshold_b0_b1 | 0.012 | 0.182 | 0.211 | 199.3 | 0.211 | 0.211 | 0.203 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.012 | 0.182 | 0.211 | 199.3 | 0.211 | 0.211 | 0.203 | 0.000 |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 | 0.000 |
| delta_ridge_b0_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| group_robust_value_risk_fallback | -0.005 | 0.199 | 0.188 | 192.9 | 0.227 | 0.227 | 0.227 | 0.047 |
| value_risk_fallback | -0.005 | 0.199 | 0.188 | 192.9 | 0.227 | 0.227 | 0.227 | 0.047 |
| delta_support_guard_b0_b1 | -0.031 | 0.224 | 0.141 | 171.4 | 0.391 | 0.312 | 0.273 | 0.328 |
| source_composition_two_stage_b0_b1 | -0.031 | 0.224 | 0.141 | 171.4 | 0.391 | 0.312 | 0.273 | 0.328 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.000 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.146 | 0.081 | 0.055 | 200.6 | 0.500 | 0.477 | 0.062 | 0.453 |
| source_composition_two_stage_b0_b1 | -0.146 | 0.081 | 0.055 | 200.6 | 0.500 | 0.477 | 0.062 | 0.453 |
| group_robust_value_risk_fallback | -0.180 | 0.115 | 0.047 | 226.8 | 0.219 | 0.219 | 0.070 | 0.086 |
| value_risk_fallback | -0.180 | 0.115 | 0.047 | 226.8 | 0.219 | 0.219 | 0.070 | 0.086 |
| value_ridge_b0_b1_b2 | -0.188 | 0.123 | 0.047 | 235.1 | 0.133 | 0.133 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.192 | 0.127 | 0.047 | 238.8 | 0.102 | 0.094 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.192 | 0.127 | 0.047 | 238.8 | 0.102 | 0.094 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.196 | 0.131 | 0.047 | 243.3 | 0.055 | 0.055 | 0.070 | 0.000 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |
