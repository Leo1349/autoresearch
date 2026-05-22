# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S2`
- Test environments: `T1, T2, T4`
- Train counts: `{'S2': 64}`
- Test counts: `{'T1': 64, 'T2': 64, 'T4': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.048 | 0.096 | 0.081 | 129.2 | 1.000 | 0.869 | 0.131 | 0.000 |
| delta_threshold_b0_b1 | -0.072 | 0.120 | 0.144 | 215.9 | 0.119 | 0.119 | 0.069 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.072 | 0.120 | 0.144 | 215.9 | 0.119 | 0.119 | 0.069 | 0.000 |
| always_b1 | -0.076 | 0.125 | 0.144 | 220.1 | 1.000 | 0.069 | 0.069 | 0.000 |
| delta_ridge_b0_b1 | -0.076 | 0.125 | 0.144 | 220.1 | 0.069 | 0.069 | 0.069 | 0.000 |
| global_mean_utility | -0.076 | 0.125 | 0.144 | 220.1 | 0.069 | 0.069 | 0.069 | 0.000 |
| prompt_style_rule_b0_b1 | -0.080 | 0.128 | 0.087 | 167.6 | 0.556 | 0.512 | 0.125 | 0.000 |
| group_robust_value_risk_fallback | -0.205 | 0.253 | 0.144 | 348.6 | 0.256 | 0.256 | 0.438 | 0.019 |
| value_risk_fallback | -0.205 | 0.253 | 0.144 | 348.6 | 0.256 | 0.256 | 0.438 | 0.019 |
| value_ridge_b0_b1_b2 | -0.209 | 0.257 | 0.144 | 352.8 | 0.244 | 0.244 | 0.444 | 0.000 |
| always_b2 | -0.433 | 0.482 | 0.169 | 602.0 | 1.000 | 0.062 | 0.925 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 | 0.000 |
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
| delta_threshold_b0_b1 | 0.088 | 0.129 | 0.281 | 192.8 | 0.344 | 0.344 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.088 | 0.129 | 0.281 | 192.8 | 0.344 | 0.344 | 0.125 | 0.000 |
| always_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 1.000 | 0.281 | 0.125 | 0.000 |
| delta_ridge_b0_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 | 0.000 |
| global_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 | 0.000 |
| group_robust_value_risk_fallback | -0.016 | 0.233 | 0.250 | 265.5 | 0.250 | 0.250 | 0.375 | 0.031 |
| value_risk_fallback | -0.016 | 0.233 | 0.250 | 265.5 | 0.250 | 0.250 | 0.375 | 0.031 |
| value_ridge_b0_b1_b2 | -0.019 | 0.236 | 0.250 | 268.5 | 0.250 | 0.250 | 0.375 | 0.000 |
| always_b0 | -0.111 | 0.328 | 0.000 | 110.6 | 1.000 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 | 0.000 |
| always_b2 | -0.299 | 0.516 | 0.281 | 579.8 | 1.000 | 0.125 | 0.875 | 0.000 |
