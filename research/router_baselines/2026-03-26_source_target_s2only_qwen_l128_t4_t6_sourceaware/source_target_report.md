# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S2`
- Test environments: `T4, T6`
- Train counts: `{'S2': 128}`
- Test counts: `{'T4': 128, 'T6': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.049 | 0.131 | 0.145 | 193.2 | 0.117 | 0.117 | 0.113 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.049 | 0.131 | 0.145 | 193.2 | 0.117 | 0.117 | 0.113 | 0.000 |
| always_b1 | -0.049 | 0.132 | 0.145 | 194.0 | 1.000 | 0.109 | 0.113 | 0.000 |
| delta_ridge_b0_b1 | -0.049 | 0.132 | 0.145 | 194.0 | 0.109 | 0.109 | 0.113 | 0.000 |
| global_mean_utility | -0.049 | 0.132 | 0.145 | 194.0 | 0.109 | 0.109 | 0.113 | 0.000 |
| value_ridge_b0_b1_b2 | -0.051 | 0.133 | 0.145 | 195.2 | 0.148 | 0.148 | 0.125 | 0.000 |
| group_robust_value_risk_fallback | -0.056 | 0.138 | 0.129 | 184.7 | 0.188 | 0.188 | 0.129 | 0.074 |
| value_risk_fallback | -0.056 | 0.138 | 0.129 | 184.7 | 0.188 | 0.188 | 0.129 | 0.074 |
| delta_support_guard_b0_b1 | -0.058 | 0.140 | 0.109 | 167.3 | 0.367 | 0.328 | 0.148 | 0.328 |
| source_composition_two_stage_b0_b1 | -0.058 | 0.140 | 0.109 | 167.3 | 0.367 | 0.328 | 0.148 | 0.328 |
| always_b0 | -0.080 | 0.162 | 0.035 | 114.9 | 1.000 | 0.777 | 0.223 | 0.000 |
| prompt_style_rule_b0_b1 | -0.080 | 0.162 | 0.035 | 115.3 | 0.883 | 0.770 | 0.223 | 0.000 |
| always_b2 | -0.373 | 0.455 | 0.207 | 580.0 | 1.000 | 0.113 | 0.859 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_ridge_b0_b1_b2 | 0.014 | 0.180 | 0.211 | 197.1 | 0.234 | 0.234 | 0.203 | 0.000 |
| delta_threshold_b0_b1 | 0.012 | 0.182 | 0.211 | 199.3 | 0.211 | 0.211 | 0.203 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.012 | 0.182 | 0.211 | 199.3 | 0.211 | 0.211 | 0.203 | 0.000 |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 | 0.000 |
| delta_ridge_b0_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| group_robust_value_risk_fallback | -0.005 | 0.199 | 0.188 | 192.9 | 0.227 | 0.227 | 0.227 | 0.047 |
| value_risk_fallback | -0.005 | 0.199 | 0.188 | 192.9 | 0.227 | 0.227 | 0.227 | 0.047 |
| delta_support_guard_b0_b1 | -0.031 | 0.224 | 0.141 | 171.4 | 0.391 | 0.312 | 0.273 | 0.328 |
| source_composition_two_stage_b0_b1 | -0.031 | 0.224 | 0.141 | 171.4 | 0.391 | 0.312 | 0.273 | 0.328 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.000 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 | 0.000 |

## T6

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.055 | 0.026 | 0.062 | 117.8 | 1.000 | 0.961 | 0.039 | 0.000 |
| prompt_style_rule_b0_b1 | -0.055 | 0.026 | 0.062 | 117.8 | 0.977 | 0.953 | 0.039 | 0.000 |
| delta_support_guard_b0_b1 | -0.085 | 0.056 | 0.078 | 163.3 | 0.344 | 0.344 | 0.023 | 0.328 |
| source_composition_two_stage_b0_b1 | -0.085 | 0.056 | 0.078 | 163.3 | 0.344 | 0.344 | 0.023 | 0.328 |
| group_robust_value_risk_fallback | -0.106 | 0.077 | 0.070 | 176.5 | 0.148 | 0.148 | 0.031 | 0.102 |
| value_risk_fallback | -0.106 | 0.077 | 0.070 | 176.5 | 0.148 | 0.148 | 0.031 | 0.102 |
| delta_threshold_b0_b1 | -0.109 | 0.080 | 0.078 | 187.1 | 0.023 | 0.023 | 0.023 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.109 | 0.080 | 0.078 | 187.1 | 0.023 | 0.023 | 0.023 | 0.000 |
| always_b1 | -0.110 | 0.081 | 0.078 | 187.9 | 1.000 | 0.016 | 0.023 | 0.000 |
| delta_ridge_b0_b1 | -0.110 | 0.081 | 0.078 | 187.9 | 0.016 | 0.016 | 0.023 | 0.000 |
| global_mean_utility | -0.110 | 0.081 | 0.078 | 187.9 | 0.016 | 0.016 | 0.023 | 0.000 |
| value_ridge_b0_b1_b2 | -0.115 | 0.086 | 0.078 | 193.3 | 0.062 | 0.062 | 0.047 | 0.000 |
| always_b2 | -0.493 | 0.464 | 0.086 | 578.5 | 1.000 | 0.023 | 0.922 | 0.000 |
