# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4`
- Train counts: `{'S1': 128, 'S2': 128}`
- Test counts: `{'T1': 128, 'T2': 128, 'T4': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.049 | 0.131 | 0.078 | 127.5 | 1.000 | 0.818 | 0.182 | 0.000 |
| delta_support_guard_b0_b1 | -0.049 | 0.131 | 0.078 | 127.5 | 0.914 | 0.818 | 0.182 | 0.539 |
| always_b1 | -0.057 | 0.138 | 0.161 | 218.4 | 1.000 | 0.086 | 0.099 | 0.000 |
| global_mean_utility | -0.057 | 0.138 | 0.161 | 218.4 | 0.086 | 0.086 | 0.099 | 0.000 |
| delta_ridge_b0_b1 | -0.068 | 0.149 | 0.112 | 179.6 | 0.435 | 0.385 | 0.148 | 0.000 |
| prompt_style_rule_b0_b1 | -0.069 | 0.150 | 0.091 | 159.8 | 0.609 | 0.534 | 0.169 | 0.000 |
| delta_threshold_b0_b1 | -0.071 | 0.153 | 0.091 | 162.5 | 0.581 | 0.505 | 0.169 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.071 | 0.153 | 0.091 | 162.5 | 0.581 | 0.505 | 0.169 | 0.000 |
| value_risk_fallback | -0.076 | 0.157 | 0.107 | 182.6 | 0.456 | 0.456 | 0.188 | 0.185 |
| value_ridge_b0_b1_b2 | -0.076 | 0.157 | 0.128 | 203.9 | 0.341 | 0.341 | 0.177 | 0.000 |
| group_robust_value_risk_fallback | -0.082 | 0.163 | 0.099 | 180.9 | 0.461 | 0.461 | 0.195 | 0.208 |
| always_b2 | -0.395 | 0.476 | 0.206 | 600.8 | 1.000 | 0.096 | 0.896 | 0.000 |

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

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 | 0.000 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| value_ridge_b0_b1_b2 | -0.030 | 0.223 | 0.117 | 146.9 | 0.484 | 0.484 | 0.297 | 0.000 |
| delta_ridge_b0_b1 | -0.069 | 0.262 | 0.070 | 139.1 | 0.609 | 0.469 | 0.344 | 0.000 |
| value_risk_fallback | -0.073 | 0.267 | 0.055 | 128.0 | 0.539 | 0.539 | 0.359 | 0.227 |
| group_robust_value_risk_fallback | -0.086 | 0.279 | 0.039 | 125.1 | 0.531 | 0.531 | 0.375 | 0.258 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 | 0.000 |
| delta_support_guard_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 0.156 |
| delta_threshold_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.000 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 | 0.000 |
