# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2`
- Train counts: `{'S1': 128, 'S2': 128}`
- Test counts: `{'T1': 128, 'T2': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.022 | 0.047 | 0.113 | 135.3 | 1.000 | 0.930 | 0.070 | 0.000 |
| delta_support_guard_b0_b1 | -0.022 | 0.047 | 0.113 | 135.3 | 0.973 | 0.930 | 0.070 | 0.730 |
| prompt_style_rule_b0_b1 | -0.050 | 0.076 | 0.133 | 183.3 | 0.520 | 0.508 | 0.051 | 0.000 |
| delta_threshold_b0_b1 | -0.055 | 0.080 | 0.133 | 187.8 | 0.473 | 0.461 | 0.051 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.055 | 0.080 | 0.133 | 187.8 | 0.473 | 0.461 | 0.051 | 0.000 |
| delta_ridge_b0_b1 | -0.067 | 0.092 | 0.133 | 199.8 | 0.348 | 0.344 | 0.051 | 0.000 |
| value_risk_fallback | -0.077 | 0.102 | 0.133 | 209.9 | 0.414 | 0.414 | 0.102 | 0.164 |
| group_robust_value_risk_fallback | -0.080 | 0.105 | 0.129 | 208.8 | 0.426 | 0.426 | 0.105 | 0.184 |
| always_b1 | -0.091 | 0.116 | 0.137 | 227.6 | 1.000 | 0.027 | 0.047 | 0.000 |
| global_mean_utility | -0.091 | 0.116 | 0.137 | 227.6 | 0.027 | 0.027 | 0.047 | 0.000 |
| value_ridge_b0_b1_b2 | -0.100 | 0.125 | 0.133 | 232.4 | 0.270 | 0.270 | 0.117 | 0.000 |
| always_b2 | -0.466 | 0.491 | 0.145 | 610.4 | 1.000 | 0.043 | 0.945 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| value_risk_fallback | -0.182 | 0.117 | 0.047 | 229.1 | 0.180 | 0.180 | 0.070 | 0.156 |
| group_robust_value_risk_fallback | -0.189 | 0.124 | 0.039 | 228.3 | 0.172 | 0.172 | 0.078 | 0.164 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.206 | 0.141 | 0.047 | 253.1 | 0.047 | 0.047 | 0.094 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 | 0.000 |
| delta_support_guard_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.461 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | 0.087 | 0.028 | 0.219 | 131.5 | 0.898 | 0.875 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.087 | 0.028 | 0.219 | 131.5 | 0.898 | 0.875 | 0.031 | 0.000 |
| delta_ridge_b0_b1 | 0.063 | 0.052 | 0.219 | 155.5 | 0.648 | 0.641 | 0.031 | 0.000 |
| group_robust_value_risk_fallback | 0.029 | 0.086 | 0.219 | 189.3 | 0.680 | 0.680 | 0.133 | 0.203 |
| value_risk_fallback | 0.028 | 0.088 | 0.219 | 190.8 | 0.648 | 0.648 | 0.133 | 0.172 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 | 0.000 |
| global_mean_utility | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 | 0.000 |
| value_ridge_b0_b1_b2 | 0.007 | 0.108 | 0.219 | 211.8 | 0.492 | 0.492 | 0.141 | 0.000 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 | 0.000 |
