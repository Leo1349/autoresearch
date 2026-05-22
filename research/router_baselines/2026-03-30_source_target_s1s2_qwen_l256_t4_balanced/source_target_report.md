# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T4`
- Train counts: `{'S1': 256, 'S2': 256}`
- Test counts: `{'T4': 256}`

## Overall Target Summary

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
