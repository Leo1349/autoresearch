# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4`
- Train counts: `{'S1': 64, 'S2': 64}`
- Test counts: `{'T1': 64, 'T2': 64, 'T4': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.054 | 0.109 | 0.073 | 126.5 | 1.000 | 0.844 | 0.156 | 0.000 |
| delta_support_guard_b0_b1 | -0.058 | 0.113 | 0.073 | 130.6 | 0.885 | 0.802 | 0.156 | 0.531 |
| prompt_style_rule_b0_b1 | -0.081 | 0.136 | 0.078 | 159.0 | 0.615 | 0.542 | 0.151 | 0.000 |
| always_b1 | -0.082 | 0.137 | 0.135 | 217.2 | 1.000 | 0.068 | 0.094 | 0.000 |
| global_mean_utility | -0.082 | 0.137 | 0.135 | 217.2 | 0.068 | 0.068 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | -0.085 | 0.140 | 0.094 | 178.5 | 0.432 | 0.375 | 0.135 | 0.000 |
| delta_threshold_b0_b1 | -0.094 | 0.149 | 0.078 | 171.6 | 0.479 | 0.411 | 0.151 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.094 | 0.149 | 0.078 | 171.6 | 0.479 | 0.411 | 0.151 | 0.000 |
| value_ridge_b0_b1_b2 | -0.152 | 0.207 | 0.104 | 256.1 | 0.354 | 0.354 | 0.302 | 0.000 |
| group_robust_value_risk_fallback | -0.153 | 0.209 | 0.099 | 252.3 | 0.359 | 0.359 | 0.302 | 0.021 |
| value_risk_fallback | -0.153 | 0.209 | 0.099 | 252.3 | 0.359 | 0.359 | 0.302 | 0.021 |
| always_b2 | -0.406 | 0.462 | 0.193 | 599.1 | 1.000 | 0.089 | 0.901 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 | 0.000 |
| delta_support_guard_b0_b1 | -0.132 | 0.053 | 0.016 | 147.7 | 0.969 | 0.922 | 0.078 | 1.000 |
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
| delta_support_guard_b0_b1 | 0.060 | 0.032 | 0.188 | 127.6 | 0.922 | 0.875 | 0.047 | 0.484 |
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
| always_b1 | -0.013 | 0.168 | 0.188 | 200.8 | 1.000 | 0.172 | 0.172 | 0.000 |
| global_mean_utility | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 | 0.000 |
| value_ridge_b0_b1_b2 | -0.057 | 0.212 | 0.094 | 151.0 | 0.500 | 0.500 | 0.266 | 0.000 |
| group_robust_value_risk_fallback | -0.069 | 0.223 | 0.078 | 147.0 | 0.500 | 0.500 | 0.281 | 0.047 |
| value_risk_fallback | -0.069 | 0.223 | 0.078 | 147.0 | 0.500 | 0.500 | 0.281 | 0.047 |
| delta_ridge_b0_b1 | -0.075 | 0.229 | 0.062 | 137.4 | 0.641 | 0.516 | 0.297 | 0.000 |
| always_b0 | -0.096 | 0.250 | 0.016 | 111.7 | 1.000 | 0.656 | 0.344 | 0.000 |
| prompt_style_rule_b0_b1 | -0.098 | 0.252 | 0.016 | 113.2 | 0.812 | 0.641 | 0.344 | 0.000 |
| delta_support_guard_b0_b1 | -0.101 | 0.255 | 0.016 | 116.6 | 0.766 | 0.609 | 0.344 | 0.109 |
| delta_threshold_b0_b1 | -0.109 | 0.263 | 0.016 | 124.1 | 0.688 | 0.531 | 0.344 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.109 | 0.263 | 0.016 | 124.1 | 0.688 | 0.531 | 0.344 | 0.000 |
| always_b2 | -0.285 | 0.440 | 0.297 | 582.2 | 1.000 | 0.172 | 0.828 | 0.000 |
