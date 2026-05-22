# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1`
- Test environments: `T4`
- Train counts: `{'S1': 128}`
- Test counts: `{'T4': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_threshold_b0_b1 | -0.074 | 0.263 | 0.074 | 147.9 | 0.535 | 0.402 | 0.332 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.074 | 0.263 | 0.074 | 147.9 | 0.535 | 0.402 | 0.332 | 0.000 |
| delta_ridge_b0_b1 | -0.090 | 0.279 | 0.051 | 140.5 | 0.574 | 0.430 | 0.355 | 0.000 |
| value_ridge_b0_b1_b2 | -0.091 | 0.280 | 0.051 | 141.5 | 0.426 | 0.426 | 0.355 | 0.000 |
| group_robust_value_risk_fallback | -0.101 | 0.290 | 0.020 | 120.8 | 0.555 | 0.555 | 0.387 | 0.227 |
| value_risk_fallback | -0.101 | 0.290 | 0.020 | 120.8 | 0.555 | 0.555 | 0.387 | 0.227 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| global_mean_utility | -0.105 | 0.294 | 0.008 | 112.6 | 0.602 | 0.602 | 0.398 | 0.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.785 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_threshold_b0_b1 | -0.074 | 0.263 | 0.074 | 147.9 | 0.535 | 0.402 | 0.332 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.074 | 0.263 | 0.074 | 147.9 | 0.535 | 0.402 | 0.332 | 0.000 |
| delta_ridge_b0_b1 | -0.090 | 0.279 | 0.051 | 140.5 | 0.574 | 0.430 | 0.355 | 0.000 |
| value_ridge_b0_b1_b2 | -0.091 | 0.280 | 0.051 | 141.5 | 0.426 | 0.426 | 0.355 | 0.000 |
| group_robust_value_risk_fallback | -0.101 | 0.290 | 0.020 | 120.8 | 0.555 | 0.555 | 0.387 | 0.227 |
| value_risk_fallback | -0.101 | 0.290 | 0.020 | 120.8 | 0.555 | 0.555 | 0.387 | 0.227 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| global_mean_utility | -0.105 | 0.294 | 0.008 | 112.6 | 0.602 | 0.602 | 0.398 | 0.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.785 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |
