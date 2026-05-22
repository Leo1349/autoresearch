# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S2`
- Test environments: `BENCH::bbh4::phi4_mini::structured, BENCH::strategyqa::qwen3_8b::structured, T4, T6, T7`
- Train counts: `{'S2': 256}`
- Test counts: `{'BENCH::bbh4::phi4_mini::structured': 256, 'BENCH::strategyqa::qwen3_8b::structured': 256, 'T4': 256, 'T6': 256, 'T7': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| difficulty_router_b0_b1_b2 | 0.021 | 0.123 | 0.199 | 178.7 | 0.544 | 0.544 | 0.155 | 0.000 |
| group_robust_value_risk_fallback | 0.011 | 0.132 | 0.217 | 205.9 | 0.291 | 0.291 | 0.136 | 0.000 |
| value_ridge_b0_b1_b2 | 0.011 | 0.132 | 0.217 | 205.9 | 0.291 | 0.291 | 0.136 | 0.000 |
| value_risk_fallback | 0.011 | 0.132 | 0.217 | 205.9 | 0.291 | 0.291 | 0.136 | 0.000 |
| delta_threshold_b0_b1 | 0.010 | 0.134 | 0.218 | 208.1 | 0.205 | 0.205 | 0.123 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.010 | 0.134 | 0.218 | 208.1 | 0.205 | 0.205 | 0.123 | 0.000 |
| delta_ridge_b0_b1 | 0.009 | 0.134 | 0.218 | 208.8 | 0.198 | 0.198 | 0.123 | 0.000 |
| always_b1 | 0.009 | 0.134 | 0.218 | 209.0 | 1.000 | 0.196 | 0.123 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.009 | 0.134 | 0.218 | 209.0 | 0.196 | 0.196 | 0.123 | 0.000 |
| prompt_style_rule_b0_b1 | -0.004 | 0.147 | 0.173 | 177.2 | 0.505 | 0.462 | 0.168 | 0.000 |
| delta_support_guard_b0_b1 | -0.013 | 0.157 | 0.170 | 182.7 | 0.423 | 0.397 | 0.172 | 0.326 |
| source_composition_two_stage_b0_b1 | -0.013 | 0.157 | 0.170 | 182.7 | 0.423 | 0.397 | 0.172 | 0.326 |
| best_route_bo1_b0_b1_b2 | -0.022 | 0.166 | 0.227 | 248.8 | 0.342 | 0.342 | 0.221 | 0.000 |
| always_b0 | -0.104 | 0.247 | 0.023 | 126.4 | 1.000 | 0.681 | 0.319 | 0.000 |
| always_b2 | -0.308 | 0.451 | 0.285 | 593.0 | 1.000 | 0.123 | 0.863 | 0.000 |

## BENCH::bbh4::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| difficulty_router_b0_b1_b2 | 0.128 | 0.098 | 0.309 | 180.4 | 0.477 | 0.477 | 0.102 | 0.000 |
| best_route_bo1_b0_b1_b2 | 0.118 | 0.107 | 0.309 | 190.1 | 0.359 | 0.359 | 0.102 | 0.000 |
| always_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 1.000 | 0.281 | 0.102 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| delta_ridge_b0_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| delta_threshold_b0_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| group_robust_value_risk_fallback | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| prompt_style_rule_b0_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| value_ridge_b0_b1_b2 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| value_risk_fallback | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| delta_support_guard_b0_b1 | -0.020 | 0.246 | 0.145 | 164.7 | 0.445 | 0.402 | 0.266 | 0.500 |
| source_composition_two_stage_b0_b1 | -0.020 | 0.246 | 0.145 | 164.7 | 0.445 | 0.402 | 0.266 | 0.500 |
| always_b0 | -0.101 | 0.327 | 0.031 | 132.7 | 1.000 | 0.621 | 0.379 | 0.000 |
| always_b2 | -0.242 | 0.468 | 0.324 | 566.4 | 1.000 | 0.098 | 0.871 | 0.000 |

## BENCH::strategyqa::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| difficulty_router_b0_b1_b2 | 0.226 | 0.169 | 0.426 | 200.0 | 0.422 | 0.422 | 0.219 | 0.000 |
| always_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 1.000 | 0.406 | 0.219 | 0.000 |
| best_route_bo1_b0_b1_b2 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| delta_ridge_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| delta_support_guard_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| delta_threshold_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| group_robust_value_risk_fallback | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| prompt_style_rule_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| value_ridge_b0_b1_b2 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| value_risk_fallback | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| always_b2 | -0.035 | 0.430 | 0.551 | 585.7 | 1.000 | 0.219 | 0.781 | 0.000 |
| always_b0 | -0.086 | 0.481 | 0.020 | 105.7 | 1.000 | 0.375 | 0.625 | 0.000 |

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
