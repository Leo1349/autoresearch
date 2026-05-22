# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S2`
- Test environments: `T4, T6, T7`
- Train counts: `{'S2': 256}`
- Test counts: `{'T4': 256, 'T7': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | -0.076 | 0.142 | 0.141 | 216.9 | 0.324 | 0.324 | 0.150 | 0.000 |
| value_ridge_b0_b1_b2 | -0.076 | 0.142 | 0.141 | 216.9 | 0.324 | 0.324 | 0.150 | 0.000 |
| value_risk_fallback | -0.076 | 0.142 | 0.141 | 216.9 | 0.324 | 0.324 | 0.150 | 0.000 |
| delta_threshold_b0_b1 | -0.085 | 0.151 | 0.143 | 227.4 | 0.158 | 0.156 | 0.135 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.085 | 0.151 | 0.143 | 227.4 | 0.158 | 0.156 | 0.135 | 0.000 |
| delta_ridge_b0_b1 | -0.086 | 0.152 | 0.143 | 228.7 | 0.145 | 0.145 | 0.135 | 0.000 |
| always_b1 | -0.087 | 0.152 | 0.143 | 229.2 | 1.000 | 0.139 | 0.135 | 0.000 |
| delta_support_guard_b0_b1 | -0.090 | 0.155 | 0.104 | 193.0 | 0.451 | 0.408 | 0.174 | 0.391 |
| source_composition_two_stage_b0_b1 | -0.090 | 0.155 | 0.104 | 193.0 | 0.451 | 0.408 | 0.174 | 0.391 |
| always_b0 | -0.134 | 0.199 | 0.004 | 137.6 | 1.000 | 0.727 | 0.273 | 0.000 |
| prompt_style_rule_b0_b1 | -0.146 | 0.212 | 0.039 | 185.1 | 0.430 | 0.334 | 0.238 | 0.000 |
| always_b2 | -0.377 | 0.443 | 0.236 | 613.2 | 1.000 | 0.135 | 0.863 | 0.000 |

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

## T7

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 | 0.434 | 0.082 | 0.000 |
| value_ridge_b0_b1_b2 | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 | 0.434 | 0.082 | 0.000 |
| value_risk_fallback | -0.153 | 0.095 | 0.070 | 223.2 | 0.434 | 0.434 | 0.082 | 0.000 |
| delta_support_guard_b0_b1 | -0.153 | 0.096 | 0.062 | 215.8 | 0.488 | 0.477 | 0.086 | 0.434 |
| source_composition_two_stage_b0_b1 | -0.153 | 0.096 | 0.062 | 215.8 | 0.488 | 0.477 | 0.086 | 0.434 |
| always_b0 | -0.163 | 0.105 | 0.000 | 162.6 | 1.000 | 0.852 | 0.148 | 0.000 |
| delta_threshold_b0_b1 | -0.184 | 0.127 | 0.070 | 254.3 | 0.102 | 0.102 | 0.078 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.184 | 0.127 | 0.070 | 254.3 | 0.102 | 0.102 | 0.078 | 0.000 |
| delta_ridge_b0_b1 | -0.186 | 0.128 | 0.070 | 256.2 | 0.082 | 0.082 | 0.078 | 0.000 |
| always_b1 | -0.187 | 0.130 | 0.070 | 257.3 | 1.000 | 0.070 | 0.078 | 0.000 |
| prompt_style_rule_b0_b1 | -0.187 | 0.130 | 0.070 | 257.3 | 0.070 | 0.070 | 0.078 | 0.000 |
| always_b2 | -0.513 | 0.455 | 0.129 | 641.7 | 1.000 | 0.078 | 0.922 | 0.000 |
