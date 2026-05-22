# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S1': 128, 'S2': 128}`
- Test counts: `{'T1': 128, 'T2': 128, 'T4': 128, 'T5': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.065 | 0.109 | 0.117 | 181.8 | 0.508 | 0.475 | 0.107 | 0.471 |
| always_b0 | -0.072 | 0.117 | 0.061 | 132.7 | 1.000 | 0.836 | 0.164 | 0.000 |
| delta_support_guard_b0_b1 | -0.072 | 0.117 | 0.061 | 132.7 | 0.924 | 0.836 | 0.164 | 0.654 |
| always_b1 | -0.092 | 0.137 | 0.133 | 224.8 | 1.000 | 0.076 | 0.092 | 0.000 |
| global_mean_utility | -0.092 | 0.137 | 0.133 | 224.8 | 0.076 | 0.076 | 0.092 | 0.000 |
| delta_ridge_b0_b1 | -0.100 | 0.145 | 0.096 | 195.7 | 0.338 | 0.301 | 0.129 | 0.000 |
| prompt_style_rule_b0_b1 | -0.101 | 0.145 | 0.080 | 180.9 | 0.469 | 0.412 | 0.145 | 0.000 |
| value_risk_fallback | -0.102 | 0.147 | 0.092 | 194.2 | 0.387 | 0.387 | 0.158 | 0.178 |
| delta_threshold_b0_b1 | -0.103 | 0.147 | 0.080 | 182.9 | 0.447 | 0.391 | 0.145 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.103 | 0.147 | 0.080 | 182.9 | 0.447 | 0.391 | 0.145 | 0.000 |
| group_robust_value_risk_fallback | -0.109 | 0.153 | 0.084 | 192.7 | 0.389 | 0.389 | 0.166 | 0.197 |
| value_ridge_b0_b1_b2 | -0.109 | 0.153 | 0.107 | 216.2 | 0.268 | 0.268 | 0.156 | 0.000 |
| always_b2 | -0.434 | 0.478 | 0.174 | 607.6 | 1.000 | 0.088 | 0.906 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.146 | 0.081 | 0.055 | 200.6 | 0.500 | 0.477 | 0.062 | 0.453 |
| value_risk_fallback | -0.182 | 0.117 | 0.047 | 229.1 | 0.180 | 0.180 | 0.070 | 0.156 |
| group_robust_value_risk_fallback | -0.189 | 0.124 | 0.039 | 228.3 | 0.172 | 0.172 | 0.078 | 0.164 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.206 | 0.141 | 0.047 | 253.1 | 0.047 | 0.047 | 0.094 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 | 0.000 |
| delta_support_guard_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.461 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | 0.087 | 0.028 | 0.219 | 131.5 | 0.898 | 0.875 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.087 | 0.028 | 0.219 | 131.5 | 0.898 | 0.875 | 0.031 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.064 | 0.051 | 0.219 | 154.8 | 0.641 | 0.633 | 0.031 | 0.648 |
| delta_ridge_b0_b1 | 0.063 | 0.052 | 0.219 | 155.5 | 0.648 | 0.641 | 0.031 | 0.000 |
| group_robust_value_risk_fallback | 0.029 | 0.086 | 0.219 | 189.3 | 0.680 | 0.680 | 0.133 | 0.203 |
| value_risk_fallback | 0.028 | 0.088 | 0.219 | 190.8 | 0.648 | 0.648 | 0.133 | 0.172 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 | 0.000 |
| global_mean_utility | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 | 0.000 |
| value_ridge_b0_b1_b2 | 0.007 | 0.108 | 0.219 | 211.8 | 0.492 | 0.492 | 0.141 | 0.000 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 | 0.000 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| value_ridge_b0_b1_b2 | -0.030 | 0.223 | 0.117 | 146.9 | 0.484 | 0.484 | 0.297 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.031 | 0.224 | 0.141 | 171.4 | 0.391 | 0.312 | 0.273 | 0.328 |
| delta_ridge_b0_b1 | -0.069 | 0.262 | 0.070 | 139.1 | 0.609 | 0.469 | 0.344 | 0.000 |
| value_risk_fallback | -0.073 | 0.267 | 0.055 | 128.0 | 0.539 | 0.539 | 0.359 | 0.227 |
| group_robust_value_risk_fallback | -0.086 | 0.279 | 0.039 | 125.1 | 0.531 | 0.531 | 0.375 | 0.258 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 | 0.000 |
| delta_support_guard_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 0.156 |
| delta_threshold_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.000 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.146 | 0.081 | 0.055 | 200.6 | 0.500 | 0.477 | 0.062 | 0.453 |
| value_risk_fallback | -0.182 | 0.117 | 0.047 | 229.1 | 0.180 | 0.180 | 0.070 | 0.156 |
| group_robust_value_risk_fallback | -0.189 | 0.124 | 0.039 | 228.3 | 0.172 | 0.172 | 0.078 | 0.164 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.206 | 0.141 | 0.047 | 253.1 | 0.047 | 0.047 | 0.094 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |
