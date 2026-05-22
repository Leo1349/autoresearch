# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S1': 256, 'S2': 256}`
- Test counts: `{'T1': 256, 'T2': 256, 'T4': 256, 'T5': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.071 | 0.102 | 0.085 | 155.8 | 0.750 | 0.692 | 0.129 | 0.648 |
| source_composition_two_stage_b0_b1 | -0.079 | 0.110 | 0.104 | 183.2 | 0.505 | 0.478 | 0.109 | 0.472 |
| always_b0 | -0.084 | 0.115 | 0.051 | 134.3 | 1.000 | 0.837 | 0.163 | 0.000 |
| always_b1 | -0.104 | 0.135 | 0.123 | 226.6 | 1.000 | 0.074 | 0.091 | 0.000 |
| delta_threshold_b0_b1 | -0.105 | 0.136 | 0.107 | 212.4 | 0.201 | 0.180 | 0.106 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.105 | 0.136 | 0.107 | 212.4 | 0.201 | 0.180 | 0.106 | 0.000 |
| value_ridge_b0_b1_b2 | -0.107 | 0.139 | 0.107 | 214.4 | 0.295 | 0.295 | 0.139 | 0.000 |
| delta_ridge_b0_b1 | -0.108 | 0.139 | 0.101 | 208.1 | 0.236 | 0.207 | 0.113 | 0.000 |
| prompt_style_rule_b0_b1 | -0.112 | 0.144 | 0.070 | 182.4 | 0.468 | 0.412 | 0.144 | 0.000 |
| group_robust_value_risk_fallback | -0.125 | 0.156 | 0.072 | 197.1 | 0.369 | 0.369 | 0.168 | 0.173 |
| value_risk_fallback | -0.125 | 0.156 | 0.072 | 197.1 | 0.369 | 0.369 | 0.168 | 0.173 |
| always_b2 | -0.432 | 0.464 | 0.178 | 610.1 | 1.000 | 0.089 | 0.904 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.203 | 0.132 | 0.043 | 246.1 | 0.043 | 0.043 | 0.074 | 0.000 |
| group_robust_value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.060 | 0.020 | 0.188 | 127.6 | 1.000 | 0.965 | 0.035 | 0.000 |
| prompt_style_rule_b0_b1 | 0.060 | 0.020 | 0.188 | 127.6 | 0.996 | 0.965 | 0.035 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.031 | 0.049 | 0.188 | 156.5 | 0.668 | 0.656 | 0.035 | 0.672 |
| delta_support_guard_b0_b1 | 0.023 | 0.057 | 0.188 | 164.4 | 0.586 | 0.570 | 0.035 | 0.418 |
| group_robust_value_risk_fallback | 0.010 | 0.070 | 0.191 | 181.6 | 0.793 | 0.793 | 0.125 | 0.184 |
| value_risk_fallback | 0.010 | 0.070 | 0.191 | 181.6 | 0.793 | 0.793 | 0.125 | 0.184 |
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
| group_robust_value_risk_fallback | -0.095 | 0.283 | 0.027 | 121.9 | 0.566 | 0.566 | 0.383 | 0.430 |
| value_risk_fallback | -0.095 | 0.283 | 0.027 | 121.9 | 0.566 | 0.566 | 0.383 | 0.430 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.160 | 0.089 | 0.043 | 203.0 | 0.469 | 0.457 | 0.070 | 0.434 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.203 | 0.132 | 0.043 | 246.1 | 0.043 | 0.043 | 0.074 | 0.000 |
| group_robust_value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| value_risk_fallback | -0.207 | 0.136 | 0.035 | 242.3 | 0.059 | 0.059 | 0.082 | 0.039 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |
