# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2`
- Train counts: `{'S1': 64, 'S2': 64}`
- Test counts: `{'T1': 64, 'T2': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.032 | 0.038 | 0.102 | 133.9 | 1.000 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.036 | 0.042 | 0.102 | 137.6 | 0.945 | 0.898 | 0.062 | 0.742 |
| prompt_style_rule_b0_b1 | -0.073 | 0.079 | 0.109 | 181.9 | 0.516 | 0.492 | 0.055 | 0.000 |
| delta_threshold_b0_b1 | -0.086 | 0.092 | 0.109 | 195.4 | 0.375 | 0.352 | 0.055 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.086 | 0.092 | 0.109 | 195.4 | 0.375 | 0.352 | 0.055 | 0.000 |
| delta_ridge_b0_b1 | -0.090 | 0.096 | 0.109 | 199.1 | 0.328 | 0.305 | 0.055 | 0.000 |
| always_b1 | -0.116 | 0.122 | 0.109 | 225.4 | 1.000 | 0.016 | 0.055 | 0.000 |
| global_mean_utility | -0.116 | 0.122 | 0.109 | 225.4 | 0.016 | 0.016 | 0.055 | 0.000 |
| group_robust_value_risk_fallback | -0.196 | 0.202 | 0.109 | 304.9 | 0.289 | 0.289 | 0.312 | 0.008 |
| value_risk_fallback | -0.196 | 0.202 | 0.109 | 304.9 | 0.289 | 0.289 | 0.312 | 0.008 |
| value_ridge_b0_b1_b2 | -0.199 | 0.205 | 0.109 | 308.6 | 0.281 | 0.281 | 0.320 | 0.000 |
| always_b2 | -0.467 | 0.473 | 0.141 | 607.5 | 1.000 | 0.047 | 0.938 | 0.000 |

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
