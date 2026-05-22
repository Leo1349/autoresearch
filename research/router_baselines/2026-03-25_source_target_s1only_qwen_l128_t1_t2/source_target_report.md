# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1`
- Test environments: `T1, T2`
- Train counts: `{'S1': 128}`
- Test counts: `{'T1': 128, 'T2': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.022 | 0.047 | 0.113 | 135.3 | 1.000 | 0.930 | 0.070 | 0.000 |
| global_mean_utility | -0.022 | 0.047 | 0.113 | 135.3 | 0.930 | 0.930 | 0.070 | 0.000 |
| delta_support_guard_b0_b1 | -0.022 | 0.047 | 0.113 | 135.7 | 0.969 | 0.926 | 0.070 | 0.977 |
| group_robust_value_risk_fallback | -0.047 | 0.072 | 0.113 | 160.4 | 0.738 | 0.738 | 0.086 | 0.223 |
| value_risk_fallback | -0.047 | 0.072 | 0.113 | 160.4 | 0.738 | 0.738 | 0.086 | 0.223 |
| prompt_style_rule_b0_b1 | -0.050 | 0.076 | 0.133 | 183.3 | 0.520 | 0.508 | 0.051 | 0.000 |
| delta_ridge_b0_b1 | -0.060 | 0.085 | 0.113 | 173.2 | 0.582 | 0.555 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.068 | 0.093 | 0.113 | 181.0 | 0.500 | 0.473 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.068 | 0.093 | 0.113 | 181.0 | 0.500 | 0.473 | 0.070 | 0.000 |
| value_ridge_b0_b1_b2 | -0.075 | 0.100 | 0.109 | 184.4 | 0.527 | 0.527 | 0.094 | 0.000 |
| always_b1 | -0.091 | 0.116 | 0.137 | 227.6 | 1.000 | 0.027 | 0.047 | 0.000 |
| always_b2 | -0.466 | 0.491 | 0.145 | 610.4 | 1.000 | 0.043 | 0.945 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| global_mean_utility | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 | 0.000 |
| group_robust_value_risk_fallback | -0.158 | 0.092 | 0.000 | 157.8 | 0.797 | 0.797 | 0.117 | 0.227 |
| value_risk_fallback | -0.158 | 0.092 | 0.000 | 157.8 | 0.797 | 0.797 | 0.117 | 0.227 |
| value_ridge_b0_b1_b2 | -0.180 | 0.114 | 0.000 | 179.6 | 0.586 | 0.586 | 0.117 | 0.000 |
| delta_ridge_b0_b1 | -0.190 | 0.124 | 0.008 | 197.6 | 0.453 | 0.422 | 0.109 | 0.000 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.200 | 0.135 | 0.008 | 208.1 | 0.344 | 0.312 | 0.109 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.200 | 0.135 | 0.008 | 208.1 | 0.344 | 0.312 | 0.109 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 | 0.000 |
| global_mean_utility | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 | 0.969 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 | 0.000 |
| delta_support_guard_b0_b1 | 0.095 | 0.020 | 0.219 | 123.3 | 0.984 | 0.961 | 0.031 | 0.953 |
| delta_ridge_b0_b1 | 0.070 | 0.045 | 0.219 | 148.8 | 0.711 | 0.688 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | 0.065 | 0.051 | 0.219 | 154.0 | 0.656 | 0.633 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.065 | 0.051 | 0.219 | 154.0 | 0.656 | 0.633 | 0.031 | 0.000 |
| group_robust_value_risk_fallback | 0.064 | 0.052 | 0.227 | 163.0 | 0.680 | 0.680 | 0.055 | 0.219 |
| value_risk_fallback | 0.064 | 0.052 | 0.227 | 163.0 | 0.680 | 0.680 | 0.055 | 0.219 |
| value_ridge_b0_b1_b2 | 0.029 | 0.086 | 0.219 | 189.3 | 0.469 | 0.469 | 0.070 | 0.000 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 | 0.000 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 | 0.000 |
