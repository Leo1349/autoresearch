# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S2`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S2': 256}`
- Test counts: `{'T1': 256, 'T2': 256, 'T4': 256, 'T5': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.079 | 0.110 | 0.104 | 183.2 | 0.505 | 0.478 | 0.109 | 0.472 |
| source_composition_two_stage_b0_b1 | -0.079 | 0.110 | 0.104 | 183.2 | 0.505 | 0.478 | 0.109 | 0.472 |
| always_b0 | -0.084 | 0.115 | 0.051 | 134.3 | 1.000 | 0.837 | 0.163 | 0.000 |
| delta_threshold_b0_b1 | -0.102 | 0.133 | 0.123 | 224.8 | 0.095 | 0.094 | 0.091 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.102 | 0.133 | 0.123 | 224.8 | 0.095 | 0.094 | 0.091 | 0.000 |
| delta_ridge_b0_b1 | -0.103 | 0.134 | 0.123 | 226.0 | 0.081 | 0.081 | 0.091 | 0.000 |
| always_b1 | -0.104 | 0.135 | 0.123 | 226.6 | 1.000 | 0.074 | 0.091 | 0.000 |
| prompt_style_rule_b0_b1 | -0.112 | 0.144 | 0.070 | 182.4 | 0.468 | 0.412 | 0.144 | 0.000 |
| group_robust_value_risk_fallback | -0.132 | 0.163 | 0.121 | 253.1 | 0.168 | 0.168 | 0.180 | 0.000 |
| value_ridge_b0_b1_b2 | -0.132 | 0.163 | 0.121 | 253.1 | 0.168 | 0.168 | 0.180 | 0.000 |
| value_risk_fallback | -0.132 | 0.163 | 0.121 | 253.1 | 0.168 | 0.168 | 0.180 | 0.000 |
| always_b2 | -0.432 | 0.464 | 0.178 | 610.1 | 1.000 | 0.089 | 0.904 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| source_composition_two_stage_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| delta_threshold_b0_b1 | -0.199 | 0.127 | 0.043 | 241.6 | 0.074 | 0.074 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.199 | 0.127 | 0.043 | 241.6 | 0.074 | 0.074 | 0.070 | 0.000 |
| group_robust_value_risk_fallback | -0.199 | 0.128 | 0.043 | 242.0 | 0.086 | 0.086 | 0.074 | 0.000 |
| value_ridge_b0_b1_b2 | -0.199 | 0.128 | 0.043 | 242.0 | 0.086 | 0.086 | 0.074 | 0.000 |
| value_risk_fallback | -0.199 | 0.128 | 0.043 | 242.0 | 0.086 | 0.086 | 0.074 | 0.000 |
| delta_ridge_b0_b1 | -0.200 | 0.129 | 0.043 | 243.5 | 0.055 | 0.055 | 0.070 | 0.000 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.060 | 0.020 | 0.188 | 127.6 | 1.000 | 0.965 | 0.035 | 0.000 |
| prompt_style_rule_b0_b1 | 0.060 | 0.020 | 0.188 | 127.6 | 0.996 | 0.965 | 0.035 | 0.000 |
| delta_support_guard_b0_b1 | 0.031 | 0.049 | 0.188 | 156.5 | 0.668 | 0.656 | 0.035 | 0.672 |
| source_composition_two_stage_b0_b1 | 0.031 | 0.049 | 0.188 | 156.5 | 0.668 | 0.656 | 0.035 | 0.672 |
| delta_threshold_b0_b1 | -0.024 | 0.104 | 0.191 | 215.4 | 0.016 | 0.016 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.024 | 0.104 | 0.191 | 215.4 | 0.016 | 0.016 | 0.031 | 0.000 |
| delta_ridge_b0_b1 | -0.024 | 0.104 | 0.191 | 215.8 | 0.008 | 0.008 | 0.031 | 0.000 |
| always_b1 | -0.025 | 0.104 | 0.191 | 216.2 | 1.000 | 0.004 | 0.031 | 0.000 |
| group_robust_value_risk_fallback | -0.130 | 0.210 | 0.188 | 317.7 | 0.285 | 0.285 | 0.352 | 0.000 |
| value_ridge_b0_b1_b2 | -0.130 | 0.210 | 0.188 | 317.7 | 0.285 | 0.285 | 0.352 | 0.000 |
| value_risk_fallback | -0.130 | 0.210 | 0.188 | 317.7 | 0.285 | 0.285 | 0.352 | 0.000 |
| always_b2 | -0.395 | 0.475 | 0.203 | 598.5 | 1.000 | 0.031 | 0.945 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.215 | 0.211 | 0.191 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.215 | 0.211 | 0.191 | 0.000 |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_ridge_b0_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 | 0.207 | 0.191 | 0.000 |
| group_robust_value_risk_fallback | 0.000 | 0.189 | 0.211 | 210.7 | 0.215 | 0.215 | 0.219 | 0.000 |
| value_ridge_b0_b1_b2 | 0.000 | 0.189 | 0.211 | 210.7 | 0.215 | 0.215 | 0.219 | 0.000 |
| value_risk_fallback | 0.000 | 0.189 | 0.211 | 210.7 | 0.215 | 0.215 | 0.219 | 0.000 |
| delta_support_guard_b0_b1 | -0.026 | 0.215 | 0.145 | 170.3 | 0.414 | 0.340 | 0.262 | 0.348 |
| source_composition_two_stage_b0_b1 | -0.026 | 0.215 | 0.145 | 170.3 | 0.414 | 0.340 | 0.262 | 0.348 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| source_composition_two_stage_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| delta_threshold_b0_b1 | -0.199 | 0.127 | 0.043 | 241.6 | 0.074 | 0.074 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.199 | 0.127 | 0.043 | 241.6 | 0.074 | 0.074 | 0.070 | 0.000 |
| group_robust_value_risk_fallback | -0.199 | 0.128 | 0.043 | 242.0 | 0.086 | 0.086 | 0.074 | 0.000 |
| value_ridge_b0_b1_b2 | -0.199 | 0.128 | 0.043 | 242.0 | 0.086 | 0.086 | 0.074 | 0.000 |
| value_risk_fallback | -0.199 | 0.128 | 0.043 | 242.0 | 0.086 | 0.086 | 0.074 | 0.000 |
| delta_ridge_b0_b1 | -0.200 | 0.129 | 0.043 | 243.5 | 0.055 | 0.055 | 0.070 | 0.000 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |
