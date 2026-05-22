# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S2`
- Test environments: `T1, T2, T4`
- Train counts: `{'S2': 64}`
- Test counts: `{'T1': 64, 'T2': 64, 'T4': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.054 | 0.109 | 0.073 | 126.5 | 1.000 | 0.844 | 0.156 | 0.000 |
| delta_support_guard_b0_b1 | -0.058 | 0.114 | 0.135 | 193.4 | 0.333 | 0.307 | 0.094 | 0.229 |
| prompt_style_rule_b0_b1 | -0.081 | 0.136 | 0.078 | 159.0 | 0.615 | 0.542 | 0.151 | 0.000 |
| always_b1 | -0.082 | 0.137 | 0.135 | 217.2 | 1.000 | 0.068 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | -0.082 | 0.137 | 0.135 | 217.2 | 0.068 | 0.068 | 0.094 | 0.000 |
| global_mean_utility | -0.082 | 0.137 | 0.135 | 217.2 | 0.068 | 0.068 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | -0.083 | 0.138 | 0.130 | 212.7 | 0.109 | 0.109 | 0.099 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.083 | 0.138 | 0.130 | 212.7 | 0.109 | 0.109 | 0.099 | 0.000 |
| group_robust_value_risk_fallback | -0.197 | 0.252 | 0.146 | 342.5 | 0.240 | 0.240 | 0.432 | 0.016 |
| value_risk_fallback | -0.197 | 0.252 | 0.146 | 342.5 | 0.240 | 0.240 | 0.432 | 0.016 |
| value_ridge_b0_b1_b2 | -0.200 | 0.256 | 0.146 | 346.0 | 0.229 | 0.229 | 0.438 | 0.000 |
| always_b2 | -0.406 | 0.462 | 0.193 | 599.1 | 1.000 | 0.089 | 0.901 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 | 0.000 |
| delta_support_guard_b0_b1 | -0.168 | 0.089 | 0.047 | 215.2 | 0.328 | 0.297 | 0.047 | 0.219 |
| delta_threshold_b0_b1 | -0.205 | 0.126 | 0.031 | 236.2 | 0.109 | 0.109 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.205 | 0.126 | 0.031 | 236.2 | 0.109 | 0.109 | 0.062 | 0.000 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 | 0.000 |
| group_robust_value_risk_fallback | -0.319 | 0.239 | 0.031 | 350.2 | 0.266 | 0.266 | 0.375 | 0.016 |
| value_risk_fallback | -0.319 | 0.239 | 0.031 | 350.2 | 0.266 | 0.266 | 0.375 | 0.016 |
| value_ridge_b0_b1_b2 | -0.320 | 0.241 | 0.031 | 351.7 | 0.250 | 0.250 | 0.375 | 0.000 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 | 0.000 |
| prompt_style_rule_b0_b1 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 | 0.000 |
| delta_support_guard_b0_b1 | 0.013 | 0.078 | 0.188 | 174.1 | 0.422 | 0.406 | 0.047 | 0.422 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 | 0.000 |
| delta_ridge_b0_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 | 0.000 |
| delta_threshold_b0_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 0.016 | 0.016 | 0.047 | 0.000 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 0.016 | 0.016 | 0.047 | 0.000 |
| group_robust_value_risk_fallback | -0.185 | 0.277 | 0.203 | 388.6 | 0.250 | 0.250 | 0.531 | 0.016 |
| value_risk_fallback | -0.185 | 0.277 | 0.203 | 388.6 | 0.250 | 0.250 | 0.531 | 0.016 |
| value_ridge_b0_b1_b2 | -0.193 | 0.285 | 0.203 | 396.1 | 0.234 | 0.234 | 0.547 | 0.000 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.013 | 0.168 | 0.188 | 200.8 | 1.000 | 0.172 | 0.172 | 0.000 |
| delta_ridge_b0_b1 | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 | 0.000 |
| global_mean_utility | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 | 0.000 |
| delta_support_guard_b0_b1 | -0.019 | 0.173 | 0.172 | 190.9 | 0.250 | 0.219 | 0.188 | 0.047 |
| delta_threshold_b0_b1 | -0.023 | 0.177 | 0.172 | 194.9 | 0.203 | 0.203 | 0.188 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.023 | 0.177 | 0.172 | 194.9 | 0.203 | 0.203 | 0.188 | 0.000 |
| group_robust_value_risk_fallback | -0.086 | 0.240 | 0.203 | 288.8 | 0.203 | 0.203 | 0.391 | 0.016 |
| value_risk_fallback | -0.086 | 0.240 | 0.203 | 288.8 | 0.203 | 0.203 | 0.391 | 0.016 |
| value_ridge_b0_b1_b2 | -0.087 | 0.242 | 0.203 | 290.3 | 0.203 | 0.203 | 0.391 | 0.000 |
| always_b0 | -0.096 | 0.250 | 0.016 | 111.7 | 1.000 | 0.656 | 0.344 | 0.000 |
| prompt_style_rule_b0_b1 | -0.098 | 0.252 | 0.016 | 113.2 | 0.812 | 0.641 | 0.344 | 0.000 |
| always_b2 | -0.285 | 0.440 | 0.297 | 582.2 | 1.000 | 0.172 | 0.828 | 0.000 |
