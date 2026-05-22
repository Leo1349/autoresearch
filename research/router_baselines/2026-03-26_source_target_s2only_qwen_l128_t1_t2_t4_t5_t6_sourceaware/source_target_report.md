# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S2`
- Test environments: `T1, T2, T4, T5, T6`
- Train counts: `{'S2': 128}`
- Test counts: `{'T1': 128, 'T2': 128, 'T4': 128, 'T5': 128, 'T6': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.069 | 0.099 | 0.109 | 178.1 | 0.475 | 0.448 | 0.091 | 0.442 |
| source_composition_two_stage_b0_b1 | -0.069 | 0.099 | 0.109 | 178.1 | 0.475 | 0.448 | 0.091 | 0.442 |
| always_b0 | -0.069 | 0.099 | 0.061 | 129.7 | 1.000 | 0.861 | 0.139 | 0.000 |
| group_robust_value_risk_fallback | -0.084 | 0.114 | 0.116 | 199.8 | 0.280 | 0.280 | 0.094 | 0.111 |
| value_risk_fallback | -0.084 | 0.114 | 0.116 | 199.8 | 0.280 | 0.280 | 0.094 | 0.111 |
| prompt_style_rule_b0_b1 | -0.092 | 0.122 | 0.077 | 168.2 | 0.570 | 0.520 | 0.123 | 0.000 |
| delta_threshold_b0_b1 | -0.093 | 0.123 | 0.122 | 215.0 | 0.091 | 0.087 | 0.078 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.093 | 0.123 | 0.122 | 215.0 | 0.091 | 0.087 | 0.078 | 0.000 |
| delta_ridge_b0_b1 | -0.095 | 0.125 | 0.122 | 217.1 | 0.067 | 0.067 | 0.078 | 0.000 |
| always_b1 | -0.096 | 0.125 | 0.122 | 217.4 | 1.000 | 0.064 | 0.078 | 0.000 |
| global_mean_utility | -0.096 | 0.125 | 0.122 | 217.4 | 0.064 | 0.064 | 0.078 | 0.000 |
| value_ridge_b0_b1_b2 | -0.097 | 0.127 | 0.120 | 217.0 | 0.183 | 0.183 | 0.106 | 0.000 |
| always_b2 | -0.446 | 0.475 | 0.156 | 601.8 | 1.000 | 0.075 | 0.909 | 0.000 |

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

## T6

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.055 | 0.026 | 0.062 | 117.8 | 1.000 | 0.961 | 0.039 | 0.000 |
| prompt_style_rule_b0_b1 | -0.055 | 0.026 | 0.062 | 117.8 | 0.977 | 0.953 | 0.039 | 0.000 |
| delta_support_guard_b0_b1 | -0.085 | 0.056 | 0.078 | 163.3 | 0.344 | 0.344 | 0.023 | 0.328 |
| source_composition_two_stage_b0_b1 | -0.085 | 0.056 | 0.078 | 163.3 | 0.344 | 0.344 | 0.023 | 0.328 |
| group_robust_value_risk_fallback | -0.106 | 0.077 | 0.070 | 176.5 | 0.148 | 0.148 | 0.031 | 0.102 |
| value_risk_fallback | -0.106 | 0.077 | 0.070 | 176.5 | 0.148 | 0.148 | 0.031 | 0.102 |
| delta_threshold_b0_b1 | -0.109 | 0.080 | 0.078 | 187.1 | 0.023 | 0.023 | 0.023 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.109 | 0.080 | 0.078 | 187.1 | 0.023 | 0.023 | 0.023 | 0.000 |
| always_b1 | -0.110 | 0.081 | 0.078 | 187.9 | 1.000 | 0.016 | 0.023 | 0.000 |
| delta_ridge_b0_b1 | -0.110 | 0.081 | 0.078 | 187.9 | 0.016 | 0.016 | 0.023 | 0.000 |
| global_mean_utility | -0.110 | 0.081 | 0.078 | 187.9 | 0.016 | 0.016 | 0.023 | 0.000 |
| value_ridge_b0_b1_b2 | -0.115 | 0.086 | 0.078 | 193.3 | 0.062 | 0.062 | 0.047 | 0.000 |
| always_b2 | -0.493 | 0.464 | 0.086 | 578.5 | 1.000 | 0.023 | 0.922 | 0.000 |
