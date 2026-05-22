# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S2`
- Test environments: `T4, T6, T7`
- Train counts: `{'S2': 256}`
- Test counts: `{'T4': 256, 'T6': 256, 'T7': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| difficulty_router_b0_b1_b2 | -0.068 | 0.109 | 0.104 | 172.0 | 0.533 | 0.533 | 0.148 | 0.000 |
| delta_support_guard_b0_b1 | -0.078 | 0.119 | 0.098 | 175.3 | 0.422 | 0.383 | 0.120 | 0.370 |
| source_composition_two_stage_b0_b1 | -0.078 | 0.119 | 0.098 | 175.3 | 0.422 | 0.383 | 0.120 | 0.370 |
| delta_threshold_b0_b1 | -0.078 | 0.120 | 0.128 | 206.6 | 0.128 | 0.125 | 0.087 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.078 | 0.120 | 0.128 | 206.6 | 0.128 | 0.125 | 0.087 | 0.000 |
| delta_ridge_b0_b1 | -0.079 | 0.121 | 0.128 | 207.5 | 0.119 | 0.117 | 0.087 | 0.000 |
| always_b1 | -0.080 | 0.121 | 0.128 | 207.7 | 1.000 | 0.116 | 0.087 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.080 | 0.121 | 0.128 | 207.7 | 0.116 | 0.116 | 0.087 | 0.000 |
| group_robust_value_risk_fallback | -0.082 | 0.123 | 0.126 | 207.9 | 0.222 | 0.222 | 0.113 | 0.000 |
| value_ridge_b0_b1_b2 | -0.082 | 0.123 | 0.126 | 207.9 | 0.222 | 0.222 | 0.113 | 0.000 |
| value_risk_fallback | -0.082 | 0.123 | 0.126 | 207.9 | 0.222 | 0.222 | 0.113 | 0.000 |
| always_b0 | -0.100 | 0.141 | 0.025 | 125.0 | 1.000 | 0.767 | 0.205 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.146 | 0.039 | 144.1 | 0.736 | 0.647 | 0.177 | 0.000 |
| always_b2 | -0.402 | 0.443 | 0.195 | 596.8 | 1.000 | 0.117 | 0.866 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.215 | 0.211 | 0.191 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.215 | 0.211 | 0.191 | 0.000 |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 | 0.207 | 0.191 | 0.000 |
| delta_ridge_b0_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 | 0.207 | 0.191 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.009 | 0.180 | 0.191 | 182.9 | 0.406 | 0.406 | 0.238 | 0.000 |
| group_robust_value_risk_fallback | 0.000 | 0.189 | 0.211 | 210.7 | 0.215 | 0.215 | 0.219 | 0.000 |
| value_ridge_b0_b1_b2 | 0.000 | 0.189 | 0.211 | 210.7 | 0.215 | 0.215 | 0.219 | 0.000 |
| value_risk_fallback | 0.000 | 0.189 | 0.211 | 210.7 | 0.215 | 0.215 | 0.219 | 0.000 |
| delta_support_guard_b0_b1 | -0.026 | 0.215 | 0.145 | 170.3 | 0.414 | 0.340 | 0.262 | 0.348 |
| source_composition_two_stage_b0_b1 | -0.026 | 0.215 | 0.145 | 170.3 | 0.414 | 0.340 | 0.262 | 0.348 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T6

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 1.000 | 0.957 | 0.043 | 0.000 |
| prompt_style_rule_b0_b1 | -0.064 | 0.029 | 0.055 | 118.6 | 0.980 | 0.953 | 0.043 | 0.000 |
| delta_support_guard_b0_b1 | -0.091 | 0.056 | 0.070 | 161.2 | 0.363 | 0.359 | 0.027 | 0.348 |
| source_composition_two_stage_b0_b1 | -0.091 | 0.056 | 0.070 | 161.2 | 0.363 | 0.359 | 0.027 | 0.348 |
| difficulty_router_b0_b1_b2 | -0.099 | 0.064 | 0.066 | 165.4 | 0.562 | 0.562 | 0.066 | 0.000 |
| delta_threshold_b0_b1 | -0.118 | 0.083 | 0.070 | 188.5 | 0.023 | 0.023 | 0.027 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.118 | 0.083 | 0.070 | 188.5 | 0.023 | 0.023 | 0.027 | 0.000 |
| always_b1 | -0.119 | 0.084 | 0.070 | 189.3 | 1.000 | 0.016 | 0.027 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.119 | 0.084 | 0.070 | 189.3 | 0.016 | 0.016 | 0.027 | 0.000 |
| delta_ridge_b0_b1 | -0.119 | 0.084 | 0.070 | 189.3 | 0.016 | 0.016 | 0.027 | 0.000 |
| group_robust_value_risk_fallback | -0.128 | 0.093 | 0.070 | 198.2 | 0.117 | 0.117 | 0.059 | 0.000 |
| value_ridge_b0_b1_b2 | -0.128 | 0.093 | 0.070 | 198.2 | 0.117 | 0.117 | 0.059 | 0.000 |
| value_risk_fallback | -0.128 | 0.093 | 0.070 | 198.2 | 0.117 | 0.117 | 0.059 | 0.000 |
| always_b2 | -0.508 | 0.473 | 0.078 | 586.3 | 1.000 | 0.027 | 0.934 | 0.000 |

## T7

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.155 | 0.054 | 0.059 | 213.4 | 0.555 | 0.516 | 0.023 | 0.461 |
| source_composition_two_stage_b0_b1 | -0.155 | 0.054 | 0.059 | 213.4 | 0.555 | 0.516 | 0.023 | 0.461 |
| group_robust_value_risk_fallback | -0.155 | 0.054 | 0.066 | 221.6 | 0.445 | 0.445 | 0.008 | 0.000 |
| value_ridge_b0_b1_b2 | -0.155 | 0.054 | 0.066 | 221.6 | 0.445 | 0.445 | 0.008 | 0.000 |
| value_risk_fallback | -0.155 | 0.054 | 0.066 | 221.6 | 0.445 | 0.445 | 0.008 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.159 | 0.058 | 0.004 | 163.3 | 0.727 | 0.727 | 0.133 | 0.000 |
| always_b0 | -0.163 | 0.061 | 0.000 | 162.6 | 1.000 | 0.719 | 0.141 | 0.000 |
| delta_threshold_b0_b1 | -0.185 | 0.084 | 0.070 | 255.0 | 0.164 | 0.156 | 0.000 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.185 | 0.084 | 0.070 | 255.0 | 0.164 | 0.156 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.186 | 0.085 | 0.070 | 256.5 | 0.148 | 0.141 | 0.000 | 0.000 |
| always_b1 | -0.187 | 0.086 | 0.070 | 257.3 | 1.000 | 0.133 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.187 | 0.086 | 0.070 | 257.3 | 0.133 | 0.133 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.187 | 0.086 | 0.070 | 257.3 | 0.141 | 0.133 | 0.000 | 0.000 |
| always_b2 | -0.513 | 0.412 | 0.129 | 641.7 | 1.000 | 0.148 | 0.852 | 0.000 |
