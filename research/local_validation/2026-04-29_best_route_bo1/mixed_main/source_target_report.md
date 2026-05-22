# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4, T5, T6`
- Train counts: `{'S1': 256, 'S2': 256}`
- Test counts: `{'T1': 256, 'T2': 256, 'T4': 256, 'T5': 256, 'T6': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.075 | 0.093 | 0.081 | 156.5 | 0.688 | 0.640 | 0.109 | 0.554 |
| always_b0 | -0.080 | 0.098 | 0.052 | 131.2 | 1.000 | 0.861 | 0.139 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.081 | 0.099 | 0.098 | 178.8 | 0.477 | 0.454 | 0.093 | 0.447 |
| value_ridge_b0_b1_b2 | -0.102 | 0.120 | 0.097 | 198.5 | 0.386 | 0.386 | 0.120 | 0.000 |
| prompt_style_rule_b0_b1 | -0.102 | 0.121 | 0.067 | 169.7 | 0.570 | 0.520 | 0.123 | 0.000 |
| delta_threshold_b0_b1 | -0.103 | 0.121 | 0.099 | 202.1 | 0.245 | 0.225 | 0.091 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.103 | 0.121 | 0.099 | 202.1 | 0.245 | 0.225 | 0.091 | 0.000 |
| delta_ridge_b0_b1 | -0.104 | 0.122 | 0.093 | 197.2 | 0.296 | 0.270 | 0.098 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.104 | 0.122 | 0.067 | 171.5 | 0.560 | 0.560 | 0.138 | 0.000 |
| always_b1 | -0.107 | 0.125 | 0.113 | 219.2 | 1.000 | 0.062 | 0.078 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.110 | 0.128 | 0.096 | 206.3 | 0.163 | 0.163 | 0.095 | 0.000 |
| group_robust_value_risk_fallback | -0.113 | 0.131 | 0.069 | 181.7 | 0.486 | 0.486 | 0.144 | 0.180 |
| value_risk_fallback | -0.113 | 0.131 | 0.069 | 181.7 | 0.486 | 0.486 | 0.144 | 0.180 |
| best_route_bo1_b0_b1_b2 | -0.140 | 0.158 | 0.073 | 212.4 | 0.497 | 0.497 | 0.208 | 0.000 |
| always_b2 | -0.448 | 0.466 | 0.158 | 605.4 | 1.000 | 0.077 | 0.910 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| difficulty_router_b0_b1_b2 | -0.189 | 0.118 | 0.043 | 232.2 | 0.184 | 0.184 | 0.074 | 0.000 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.203 | 0.132 | 0.043 | 246.1 | 0.043 | 0.043 | 0.074 | 0.000 |
| group_robust_value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| best_route_bo1_b0_b1_b2 | -0.267 | 0.196 | 0.055 | 321.8 | 0.051 | 0.051 | 0.227 | 0.000 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.060 | 0.020 | 0.188 | 127.6 | 1.000 | 0.965 | 0.035 | 0.000 |
| prompt_style_rule_b0_b1 | 0.060 | 0.020 | 0.188 | 127.6 | 0.996 | 0.965 | 0.035 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.031 | 0.049 | 0.188 | 156.5 | 0.668 | 0.656 | 0.035 | 0.672 |
| difficulty_router_b0_b1_b2 | 0.026 | 0.054 | 0.188 | 161.7 | 0.875 | 0.875 | 0.102 | 0.000 |
| delta_support_guard_b0_b1 | 0.023 | 0.057 | 0.188 | 164.4 | 0.586 | 0.570 | 0.035 | 0.418 |
| group_robust_value_risk_fallback | 0.010 | 0.070 | 0.191 | 181.6 | 0.793 | 0.793 | 0.125 | 0.184 |
| value_risk_fallback | 0.010 | 0.070 | 0.191 | 181.6 | 0.793 | 0.793 | 0.125 | 0.184 |
| best_route_bo1_b0_b1_b2 | 0.006 | 0.073 | 0.191 | 185.1 | 0.828 | 0.828 | 0.141 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.004 | 0.076 | 0.188 | 183.6 | 0.359 | 0.359 | 0.035 | 0.000 |
| delta_ridge_b0_b1 | 0.001 | 0.079 | 0.191 | 190.7 | 0.297 | 0.281 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | -0.006 | 0.085 | 0.191 | 197.1 | 0.227 | 0.219 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.006 | 0.085 | 0.191 | 197.1 | 0.227 | 0.219 | 0.031 | 0.000 |
| value_ridge_b0_b1_b2 | -0.016 | 0.095 | 0.191 | 207.1 | 0.609 | 0.609 | 0.148 | 0.000 |
| always_b1 | -0.025 | 0.104 | 0.191 | 216.2 | 1.000 | 0.004 | 0.031 | 0.000 |
| always_b2 | -0.395 | 0.475 | 0.203 | 598.5 | 1.000 | 0.031 | 0.945 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| value_ridge_b0_b1_b2 | -0.006 | 0.195 | 0.152 | 158.5 | 0.484 | 0.484 | 0.258 | 0.000 |
| delta_threshold_b0_b1 | -0.011 | 0.200 | 0.152 | 163.3 | 0.492 | 0.414 | 0.254 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.011 | 0.200 | 0.152 | 163.3 | 0.492 | 0.414 | 0.254 | 0.000 |
| delta_support_guard_b0_b1 | -0.017 | 0.206 | 0.145 | 161.5 | 0.500 | 0.418 | 0.262 | 0.176 |
| source_composition_two_stage_b0_b1 | -0.026 | 0.215 | 0.145 | 170.3 | 0.414 | 0.340 | 0.262 | 0.348 |
| delta_ridge_b0_b1 | -0.028 | 0.217 | 0.125 | 152.6 | 0.562 | 0.461 | 0.281 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.044 | 0.233 | 0.137 | 180.7 | 0.230 | 0.230 | 0.270 | 0.000 |
| group_robust_value_risk_fallback | -0.095 | 0.283 | 0.027 | 121.9 | 0.566 | 0.566 | 0.383 | 0.430 |
| value_risk_fallback | -0.095 | 0.283 | 0.027 | 121.9 | 0.566 | 0.566 | 0.383 | 0.430 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.105 | 0.294 | 0.008 | 112.6 | 0.602 | 0.602 | 0.398 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.107 | 0.296 | 0.008 | 114.5 | 0.598 | 0.598 | 0.402 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| difficulty_router_b0_b1_b2 | -0.189 | 0.118 | 0.043 | 232.2 | 0.184 | 0.184 | 0.074 | 0.000 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.203 | 0.132 | 0.043 | 246.1 | 0.043 | 0.043 | 0.074 | 0.000 |
| group_robust_value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| best_route_bo1_b0_b1_b2 | -0.267 | 0.196 | 0.055 | 321.8 | 0.051 | 0.051 | 0.227 | 0.000 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |

## T6

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 1.000 | 0.957 | 0.043 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 | 0.957 | 0.043 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 | 0.957 | 0.043 | 0.000 |
| prompt_style_rule_b0_b1 | -0.064 | 0.029 | 0.055 | 118.6 | 0.980 | 0.953 | 0.043 | 0.000 |
| group_robust_value_risk_fallback | -0.066 | 0.031 | 0.055 | 120.5 | 0.953 | 0.953 | 0.047 | 0.207 |
| value_risk_fallback | -0.066 | 0.031 | 0.055 | 120.5 | 0.953 | 0.953 | 0.047 | 0.207 |
| value_ridge_b0_b1_b2 | -0.080 | 0.045 | 0.055 | 134.5 | 0.750 | 0.750 | 0.047 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.091 | 0.056 | 0.070 | 161.2 | 0.363 | 0.359 | 0.027 | 0.348 |
| delta_ridge_b0_b1 | -0.091 | 0.056 | 0.062 | 153.6 | 0.535 | 0.523 | 0.035 | 0.000 |
| delta_support_guard_b0_b1 | -0.093 | 0.058 | 0.066 | 159.5 | 0.441 | 0.430 | 0.031 | 0.176 |
| delta_threshold_b0_b1 | -0.095 | 0.059 | 0.066 | 161.0 | 0.418 | 0.406 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.095 | 0.059 | 0.066 | 161.0 | 0.418 | 0.406 | 0.031 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.108 | 0.072 | 0.070 | 177.9 | 0.137 | 0.137 | 0.027 | 0.000 |
| always_b1 | -0.119 | 0.084 | 0.070 | 189.3 | 1.000 | 0.016 | 0.027 | 0.000 |
| always_b2 | -0.508 | 0.473 | 0.078 | 586.3 | 1.000 | 0.027 | 0.934 | 0.000 |
