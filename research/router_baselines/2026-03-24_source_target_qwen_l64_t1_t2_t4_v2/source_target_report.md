# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4`
- Train counts: `{'S1': 64, 'S2': 64}`
- Test counts: `{'T1': 64, 'T2': 64, 'T4': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.048 | 0.096 | 0.081 | 129.2 | 1.000 | 0.869 | 0.131 | 0.000 |
| always_b1 | -0.076 | 0.125 | 0.144 | 220.1 | 1.000 | 0.069 | 0.069 | 0.000 |
| global_mean_utility | -0.076 | 0.125 | 0.144 | 220.1 | 0.069 | 0.069 | 0.069 | 0.000 |
| delta_ridge_b0_b1 | -0.080 | 0.128 | 0.106 | 186.1 | 0.394 | 0.362 | 0.106 | 0.000 |
| prompt_style_rule_b0_b1 | -0.080 | 0.128 | 0.087 | 167.6 | 0.556 | 0.512 | 0.125 | 0.000 |
| delta_threshold_b0_b1 | -0.092 | 0.140 | 0.087 | 179.6 | 0.431 | 0.388 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.092 | 0.140 | 0.087 | 179.6 | 0.431 | 0.388 | 0.125 | 0.000 |
| group_robust_value_risk_fallback | -0.166 | 0.214 | 0.106 | 272.2 | 0.344 | 0.344 | 0.312 | 0.006 |
| value_risk_fallback | -0.166 | 0.214 | 0.106 | 272.2 | 0.344 | 0.344 | 0.312 | 0.006 |
| value_ridge_b0_b1_b2 | -0.169 | 0.217 | 0.106 | 275.2 | 0.338 | 0.338 | 0.319 | 0.000 |
| always_b2 | -0.433 | 0.482 | 0.169 | 602.0 | 1.000 | 0.062 | 0.925 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 | 0.000 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| delta_threshold_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| group_robust_value_risk_fallback | -0.379 | 0.299 | 0.031 | 410.2 | 0.031 | 0.031 | 0.469 | 0.000 |
| value_ridge_b0_b1_b2 | -0.379 | 0.299 | 0.031 | 410.2 | 0.031 | 0.031 | 0.469 | 0.000 |
| value_risk_fallback | -0.379 | 0.299 | 0.031 | 410.2 | 0.031 | 0.031 | 0.469 | 0.000 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 | 0.000 |
| prompt_style_rule_b0_b1 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 | 0.000 |
| delta_threshold_b0_b1 | 0.040 | 0.051 | 0.188 | 147.1 | 0.719 | 0.672 | 0.047 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.040 | 0.051 | 0.188 | 147.1 | 0.719 | 0.672 | 0.047 | 0.000 |
| delta_ridge_b0_b1 | 0.033 | 0.059 | 0.188 | 154.6 | 0.625 | 0.578 | 0.047 | 0.000 |
| group_robust_value_risk_fallback | -0.012 | 0.104 | 0.188 | 199.6 | 0.547 | 0.547 | 0.156 | 0.016 |
| value_risk_fallback | -0.012 | 0.104 | 0.188 | 199.6 | 0.547 | 0.547 | 0.156 | 0.016 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 | 0.000 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 | 0.000 |
| value_ridge_b0_b1_b2 | -0.020 | 0.111 | 0.188 | 207.1 | 0.531 | 0.531 | 0.172 | 0.000 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 1.000 | 0.281 | 0.125 | 0.000 |
| global_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 | 0.000 |
| delta_ridge_b0_b1 | -0.040 | 0.257 | 0.094 | 134.1 | 0.656 | 0.594 | 0.312 | 0.000 |
| group_robust_value_risk_fallback | -0.048 | 0.265 | 0.094 | 141.3 | 0.562 | 0.562 | 0.312 | 0.000 |
| value_ridge_b0_b1_b2 | -0.048 | 0.265 | 0.094 | 141.3 | 0.562 | 0.562 | 0.312 | 0.000 |
| value_risk_fallback | -0.048 | 0.265 | 0.094 | 141.3 | 0.562 | 0.562 | 0.312 | 0.000 |
| always_b0 | -0.111 | 0.328 | 0.000 | 110.6 | 1.000 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 | 0.000 |
| delta_threshold_b0_b1 | -0.117 | 0.334 | 0.000 | 116.6 | 0.656 | 0.531 | 0.406 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.117 | 0.334 | 0.000 | 116.6 | 0.656 | 0.531 | 0.406 | 0.000 |
| always_b2 | -0.299 | 0.516 | 0.281 | 579.8 | 1.000 | 0.125 | 0.875 | 0.000 |
