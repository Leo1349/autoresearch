# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4, T5, T6`
- Train counts: `{'S1': 128, 'S2': 128}`
- Test counts: `{'T1': 128, 'T2': 128, 'T4': 128, 'T5': 128, 'T6': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.069 | 0.099 | 0.109 | 178.1 | 0.475 | 0.448 | 0.091 | 0.442 |
| always_b0 | -0.069 | 0.099 | 0.061 | 129.7 | 1.000 | 0.861 | 0.139 | 0.000 |
| delta_support_guard_b0_b1 | -0.069 | 0.099 | 0.061 | 129.7 | 0.936 | 0.861 | 0.139 | 0.555 |
| prompt_style_rule_b0_b1 | -0.092 | 0.122 | 0.077 | 168.2 | 0.570 | 0.520 | 0.123 | 0.000 |
| delta_threshold_b0_b1 | -0.093 | 0.123 | 0.077 | 169.9 | 0.555 | 0.505 | 0.123 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.093 | 0.123 | 0.077 | 169.9 | 0.555 | 0.505 | 0.123 | 0.000 |
| delta_ridge_b0_b1 | -0.094 | 0.124 | 0.091 | 184.8 | 0.408 | 0.373 | 0.109 | 0.000 |
| always_b1 | -0.096 | 0.125 | 0.122 | 217.4 | 1.000 | 0.064 | 0.078 | 0.000 |
| global_mean_utility | -0.096 | 0.125 | 0.122 | 217.4 | 0.064 | 0.064 | 0.078 | 0.000 |
| value_risk_fallback | -0.097 | 0.127 | 0.089 | 186.1 | 0.403 | 0.403 | 0.131 | 0.172 |
| group_robust_value_risk_fallback | -0.102 | 0.132 | 0.083 | 184.5 | 0.409 | 0.409 | 0.138 | 0.192 |
| value_ridge_b0_b1_b2 | -0.104 | 0.134 | 0.102 | 205.9 | 0.278 | 0.278 | 0.130 | 0.000 |
| always_b2 | -0.446 | 0.475 | 0.156 | 601.8 | 1.000 | 0.075 | 0.909 | 0.000 |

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

## T6

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.055 | 0.026 | 0.062 | 117.8 | 1.000 | 0.961 | 0.039 | 0.000 |
| delta_support_guard_b0_b1 | -0.055 | 0.026 | 0.062 | 117.8 | 0.984 | 0.961 | 0.039 | 0.156 |
| delta_threshold_b0_b1 | -0.055 | 0.026 | 0.062 | 117.8 | 0.984 | 0.961 | 0.039 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.055 | 0.026 | 0.062 | 117.8 | 0.984 | 0.961 | 0.039 | 0.000 |
| prompt_style_rule_b0_b1 | -0.055 | 0.026 | 0.062 | 117.8 | 0.977 | 0.953 | 0.039 | 0.000 |
| delta_ridge_b0_b1 | -0.071 | 0.042 | 0.070 | 141.5 | 0.688 | 0.664 | 0.031 | 0.000 |
| group_robust_value_risk_fallback | -0.073 | 0.044 | 0.078 | 151.5 | 0.492 | 0.492 | 0.023 | 0.172 |
| value_risk_fallback | -0.076 | 0.047 | 0.078 | 153.7 | 0.469 | 0.469 | 0.023 | 0.148 |
| source_composition_two_stage_b0_b1 | -0.085 | 0.056 | 0.078 | 163.3 | 0.344 | 0.344 | 0.023 | 0.328 |
| value_ridge_b0_b1_b2 | -0.087 | 0.058 | 0.078 | 164.7 | 0.320 | 0.320 | 0.023 | 0.000 |
| always_b1 | -0.110 | 0.081 | 0.078 | 187.9 | 1.000 | 0.016 | 0.023 | 0.000 |
| global_mean_utility | -0.110 | 0.081 | 0.078 | 187.9 | 0.016 | 0.016 | 0.023 | 0.000 |
| always_b2 | -0.493 | 0.464 | 0.086 | 578.5 | 1.000 | 0.023 | 0.922 | 0.000 |
