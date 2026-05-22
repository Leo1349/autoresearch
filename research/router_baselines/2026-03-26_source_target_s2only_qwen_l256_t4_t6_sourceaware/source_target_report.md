# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S2`
- Test environments: `T4, T6`
- Train counts: `{'S2': 256}`
- Test counts: `{'T4': 256, 'T6': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.052 | 0.129 | 0.143 | 194.5 | 0.119 | 0.117 | 0.109 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.052 | 0.129 | 0.143 | 194.5 | 0.119 | 0.117 | 0.109 | 0.000 |
| always_b1 | -0.053 | 0.129 | 0.143 | 195.2 | 1.000 | 0.111 | 0.109 | 0.000 |
| delta_ridge_b0_b1 | -0.053 | 0.129 | 0.143 | 195.2 | 0.111 | 0.111 | 0.109 | 0.000 |
| global_mean_utility | -0.053 | 0.129 | 0.143 | 195.2 | 0.111 | 0.111 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.058 | 0.135 | 0.107 | 165.7 | 0.389 | 0.350 | 0.145 | 0.348 |
| source_composition_two_stage_b0_b1 | -0.058 | 0.135 | 0.107 | 165.7 | 0.389 | 0.350 | 0.145 | 0.348 |
| group_robust_value_risk_fallback | -0.064 | 0.141 | 0.141 | 204.4 | 0.166 | 0.166 | 0.139 | 0.000 |
| value_ridge_b0_b1_b2 | -0.064 | 0.141 | 0.141 | 204.4 | 0.166 | 0.166 | 0.139 | 0.000 |
| value_risk_fallback | -0.064 | 0.141 | 0.141 | 204.4 | 0.166 | 0.166 | 0.139 | 0.000 |
| always_b0 | -0.084 | 0.161 | 0.031 | 115.6 | 1.000 | 0.779 | 0.221 | 0.000 |
| prompt_style_rule_b0_b1 | -0.085 | 0.161 | 0.031 | 115.8 | 0.885 | 0.775 | 0.221 | 0.000 |
| always_b2 | -0.375 | 0.451 | 0.211 | 585.6 | 1.000 | 0.109 | 0.869 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.215 | 0.211 | 0.191 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.215 | 0.211 | 0.191 | 0.000 |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_ridge_b0_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 | 0.207 | 0.191 | 0.000 |
| global_mean_utility | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 | 0.207 | 0.191 | 0.000 |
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
| delta_threshold_b0_b1 | -0.118 | 0.083 | 0.070 | 188.5 | 0.023 | 0.023 | 0.027 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.118 | 0.083 | 0.070 | 188.5 | 0.023 | 0.023 | 0.027 | 0.000 |
| always_b1 | -0.119 | 0.084 | 0.070 | 189.3 | 1.000 | 0.016 | 0.027 | 0.000 |
| delta_ridge_b0_b1 | -0.119 | 0.084 | 0.070 | 189.3 | 0.016 | 0.016 | 0.027 | 0.000 |
| global_mean_utility | -0.119 | 0.084 | 0.070 | 189.3 | 0.016 | 0.016 | 0.027 | 0.000 |
| group_robust_value_risk_fallback | -0.128 | 0.093 | 0.070 | 198.2 | 0.117 | 0.117 | 0.059 | 0.000 |
| value_ridge_b0_b1_b2 | -0.128 | 0.093 | 0.070 | 198.2 | 0.117 | 0.117 | 0.059 | 0.000 |
| value_risk_fallback | -0.128 | 0.093 | 0.070 | 198.2 | 0.117 | 0.117 | 0.059 | 0.000 |
| always_b2 | -0.508 | 0.473 | 0.078 | 586.3 | 1.000 | 0.027 | 0.934 | 0.000 |
