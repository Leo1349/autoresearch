# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S2`
- Test environments: `T4, T6, T7`
- Train counts: `{'S2': 256}`
- Test counts: `{'T4': 256, 'T6': 256, 'T7': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| difficulty_router_b0_b1_b2 | -0.084 | 0.116 | 0.087 | 171.0 | 0.607 | 0.607 | 0.151 | 0.000 |
| delta_support_guard_b0_b1 | -0.090 | 0.122 | 0.092 | 182.4 | 0.422 | 0.392 | 0.125 | 0.376 |
| source_composition_two_stage_b0_b1 | -0.090 | 0.122 | 0.092 | 182.4 | 0.422 | 0.392 | 0.125 | 0.376 |
| group_robust_value_risk_fallback | -0.094 | 0.126 | 0.117 | 210.7 | 0.255 | 0.255 | 0.120 | 0.000 |
| value_ridge_b0_b1_b2 | -0.094 | 0.126 | 0.117 | 210.7 | 0.255 | 0.255 | 0.120 | 0.000 |
| value_risk_fallback | -0.094 | 0.126 | 0.117 | 210.7 | 0.255 | 0.255 | 0.120 | 0.000 |
| delta_threshold_b0_b1 | -0.096 | 0.128 | 0.118 | 214.4 | 0.113 | 0.112 | 0.099 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.096 | 0.128 | 0.118 | 214.4 | 0.113 | 0.112 | 0.099 | 0.000 |
| delta_ridge_b0_b1 | -0.097 | 0.129 | 0.118 | 215.6 | 0.102 | 0.102 | 0.099 | 0.000 |
| always_b1 | -0.097 | 0.130 | 0.118 | 215.9 | 1.000 | 0.098 | 0.099 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.097 | 0.130 | 0.118 | 215.9 | 0.098 | 0.098 | 0.099 | 0.000 |
| always_b0 | -0.110 | 0.142 | 0.021 | 131.3 | 1.000 | 0.803 | 0.197 | 0.000 |
| prompt_style_rule_b0_b1 | -0.119 | 0.151 | 0.044 | 163.0 | 0.613 | 0.540 | 0.173 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.151 | 0.183 | 0.133 | 284.2 | 0.315 | 0.315 | 0.262 | 0.000 |
| always_b2 | -0.421 | 0.453 | 0.184 | 604.3 | 1.000 | 0.099 | 0.887 | 0.000 |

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
| best_route_bo1_b0_b1_b2 | -0.052 | 0.241 | 0.262 | 313.6 | 0.266 | 0.266 | 0.344 | 0.000 |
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
| best_route_bo1_b0_b1_b2 | -0.223 | 0.187 | 0.074 | 296.9 | 0.176 | 0.176 | 0.293 | 0.000 |
| always_b2 | -0.508 | 0.473 | 0.078 | 586.3 | 1.000 | 0.027 | 0.934 | 0.000 |

## T7

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 | 0.434 | 0.082 | 0.000 |
| value_ridge_b0_b1_b2 | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 | 0.434 | 0.082 | 0.000 |
| value_risk_fallback | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 | 0.434 | 0.082 | 0.000 |
| delta_support_guard_b0_b1 | -0.153 | 0.096 | 0.062 | 215.8 | 0.488 | 0.477 | 0.086 | 0.434 |
| source_composition_two_stage_b0_b1 | -0.153 | 0.096 | 0.062 | 215.8 | 0.488 | 0.477 | 0.086 | 0.434 |
| difficulty_router_b0_b1_b2 | -0.161 | 0.103 | 0.004 | 164.8 | 0.852 | 0.852 | 0.148 | 0.000 |
| always_b0 | -0.163 | 0.105 | 0.000 | 162.6 | 1.000 | 0.852 | 0.148 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.180 | 0.122 | 0.062 | 242.0 | 0.504 | 0.504 | 0.148 | 0.000 |
| delta_threshold_b0_b1 | -0.184 | 0.127 | 0.070 | 254.3 | 0.102 | 0.102 | 0.078 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.184 | 0.127 | 0.070 | 254.3 | 0.102 | 0.102 | 0.078 | 0.000 |
| delta_ridge_b0_b1 | -0.186 | 0.128 | 0.070 | 256.2 | 0.082 | 0.082 | 0.078 | 0.000 |
| always_b1 | -0.187 | 0.130 | 0.070 | 257.3 | 1.000 | 0.070 | 0.078 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.187 | 0.130 | 0.070 | 257.3 | 0.070 | 0.070 | 0.078 | 0.000 |
| prompt_style_rule_b0_b1 | -0.187 | 0.130 | 0.070 | 257.3 | 0.070 | 0.070 | 0.078 | 0.000 |
| always_b2 | -0.513 | 0.455 | 0.129 | 641.7 | 1.000 | 0.078 | 0.922 | 0.000 |
