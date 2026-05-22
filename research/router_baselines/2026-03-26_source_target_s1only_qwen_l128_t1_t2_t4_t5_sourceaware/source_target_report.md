# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S1': 128}`
- Test counts: `{'T1': 128, 'T2': 128, 'T4': 128, 'T5': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.072 | 0.117 | 0.061 | 132.7 | 1.000 | 0.836 | 0.164 | 0.000 |
| global_mean_utility | -0.072 | 0.117 | 0.061 | 132.7 | 0.836 | 0.836 | 0.164 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.072 | 0.117 | 0.061 | 132.7 | 0.924 | 0.836 | 0.164 | 1.000 |
| delta_support_guard_b0_b1 | -0.073 | 0.117 | 0.061 | 133.0 | 0.920 | 0.832 | 0.164 | 0.945 |
| group_robust_value_risk_fallback | -0.087 | 0.132 | 0.062 | 149.8 | 0.707 | 0.707 | 0.170 | 0.227 |
| value_risk_fallback | -0.087 | 0.132 | 0.062 | 149.8 | 0.707 | 0.707 | 0.170 | 0.227 |
| always_b1 | -0.092 | 0.137 | 0.133 | 224.8 | 1.000 | 0.076 | 0.092 | 0.000 |
| delta_ridge_b0_b1 | -0.099 | 0.144 | 0.072 | 171.7 | 0.543 | 0.484 | 0.152 | 0.000 |
| prompt_style_rule_b0_b1 | -0.101 | 0.145 | 0.080 | 180.9 | 0.469 | 0.412 | 0.145 | 0.000 |
| delta_threshold_b0_b1 | -0.104 | 0.149 | 0.076 | 180.1 | 0.461 | 0.408 | 0.148 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.104 | 0.149 | 0.076 | 180.1 | 0.461 | 0.408 | 0.148 | 0.000 |
| value_ridge_b0_b1_b2 | -0.106 | 0.151 | 0.066 | 172.5 | 0.514 | 0.514 | 0.168 | 0.000 |
| always_b2 | -0.434 | 0.478 | 0.174 | 607.6 | 1.000 | 0.088 | 0.906 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| global_mean_utility | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| group_robust_value_risk_fallback | -0.158 | 0.092 | 0.000 | 157.8 | 0.797 | 0.797 | 0.117 | 0.227 |
| value_risk_fallback | -0.158 | 0.092 | 0.000 | 157.8 | 0.797 | 0.797 | 0.117 | 0.227 |
| value_ridge_b0_b1_b2 | -0.180 | 0.114 | 0.000 | 179.6 | 0.586 | 0.586 | 0.117 | 0.000 |
| delta_ridge_b0_b1 | -0.190 | 0.124 | 0.008 | 197.6 | 0.453 | 0.422 | 0.109 | 0.000 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.200 | 0.135 | 0.008 | 208.1 | 0.344 | 0.312 | 0.109 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.200 | 0.135 | 0.008 | 208.1 | 0.344 | 0.312 | 0.109 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 | 0.000 |
| global_mean_utility | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 | 0.969 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 1.000 |
| delta_support_guard_b0_b1 | 0.095 | 0.020 | 0.219 | 123.3 | 0.984 | 0.961 | 0.031 | 0.953 |
| delta_ridge_b0_b1 | 0.070 | 0.045 | 0.219 | 148.8 | 0.711 | 0.688 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | 0.065 | 0.051 | 0.219 | 154.0 | 0.656 | 0.633 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.065 | 0.051 | 0.219 | 154.0 | 0.656 | 0.633 | 0.031 | 0.000 |
| group_robust_value_risk_fallback | 0.064 | 0.052 | 0.227 | 163.0 | 0.680 | 0.680 | 0.055 | 0.219 |
| value_risk_fallback | 0.064 | 0.052 | 0.227 | 163.0 | 0.680 | 0.680 | 0.055 | 0.219 |
| value_ridge_b0_b1_b2 | 0.029 | 0.086 | 0.219 | 189.3 | 0.469 | 0.469 | 0.070 | 0.000 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 | 0.000 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 | 0.000 |
| delta_threshold_b0_b1 | -0.080 | 0.274 | 0.070 | 150.4 | 0.500 | 0.375 | 0.344 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.080 | 0.274 | 0.070 | 150.4 | 0.500 | 0.375 | 0.344 | 0.000 |
| delta_ridge_b0_b1 | -0.088 | 0.282 | 0.055 | 142.7 | 0.555 | 0.406 | 0.359 | 0.000 |
| value_ridge_b0_b1_b2 | -0.095 | 0.288 | 0.047 | 141.7 | 0.414 | 0.414 | 0.367 | 0.000 |
| group_robust_value_risk_fallback | -0.097 | 0.291 | 0.023 | 120.5 | 0.555 | 0.555 | 0.391 | 0.234 |
| value_risk_fallback | -0.097 | 0.291 | 0.023 | 120.5 | 0.555 | 0.555 | 0.391 | 0.234 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 | 0.000 |
| global_mean_utility | -0.104 | 0.298 | 0.008 | 112.1 | 0.594 | 0.594 | 0.406 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 1.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.828 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.000 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| global_mean_utility | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| group_robust_value_risk_fallback | -0.158 | 0.092 | 0.000 | 157.8 | 0.797 | 0.797 | 0.117 | 0.227 |
| value_risk_fallback | -0.158 | 0.092 | 0.000 | 157.8 | 0.797 | 0.797 | 0.117 | 0.227 |
| value_ridge_b0_b1_b2 | -0.180 | 0.114 | 0.000 | 179.6 | 0.586 | 0.586 | 0.117 | 0.000 |
| delta_ridge_b0_b1 | -0.190 | 0.124 | 0.008 | 197.6 | 0.453 | 0.422 | 0.109 | 0.000 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.200 | 0.135 | 0.008 | 208.1 | 0.344 | 0.312 | 0.109 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.200 | 0.135 | 0.008 | 208.1 | 0.344 | 0.312 | 0.109 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |
