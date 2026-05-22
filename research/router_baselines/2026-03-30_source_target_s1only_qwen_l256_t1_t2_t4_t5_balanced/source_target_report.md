# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S1`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S1': 256}`
- Test counts: `{'T1': 256, 'T2': 256, 'T4': 256, 'T5': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.084 | 0.115 | 0.051 | 134.3 | 1.000 | 0.837 | 0.163 | 0.000 |
| delta_support_guard_b0_b1 | -0.084 | 0.115 | 0.051 | 134.3 | 0.926 | 0.837 | 0.163 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.084 | 0.115 | 0.051 | 134.3 | 0.926 | 0.837 | 0.163 | 1.000 |
| always_b1 | -0.104 | 0.135 | 0.123 | 226.6 | 1.000 | 0.074 | 0.091 | 0.000 |
| delta_threshold_b0_b1 | -0.107 | 0.138 | 0.099 | 205.6 | 0.266 | 0.237 | 0.115 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.107 | 0.138 | 0.099 | 205.6 | 0.266 | 0.237 | 0.115 | 0.000 |
| delta_ridge_b0_b1 | -0.109 | 0.140 | 0.081 | 189.8 | 0.405 | 0.358 | 0.133 | 0.000 |
| prompt_style_rule_b0_b1 | -0.112 | 0.144 | 0.070 | 182.4 | 0.468 | 0.412 | 0.144 | 0.000 |
| group_robust_value_risk_fallback | -0.119 | 0.150 | 0.074 | 192.9 | 0.416 | 0.416 | 0.166 | 0.099 |
| value_risk_fallback | -0.119 | 0.150 | 0.074 | 192.9 | 0.416 | 0.416 | 0.166 | 0.099 |
| value_ridge_b0_b1_b2 | -0.120 | 0.151 | 0.083 | 203.0 | 0.348 | 0.348 | 0.159 | 0.000 |
| always_b2 | -0.432 | 0.464 | 0.178 | 610.1 | 1.000 | 0.089 | 0.904 | 0.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| group_robust_value_risk_fallback | -0.180 | 0.109 | 0.035 | 215.3 | 0.316 | 0.316 | 0.078 | 0.102 |
| value_risk_fallback | -0.180 | 0.109 | 0.035 | 215.3 | 0.316 | 0.316 | 0.078 | 0.102 |
| value_ridge_b0_b1_b2 | -0.182 | 0.111 | 0.043 | 225.1 | 0.242 | 0.242 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.194 | 0.123 | 0.043 | 237.1 | 0.121 | 0.121 | 0.070 | 0.000 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.060 | 0.020 | 0.188 | 127.6 | 1.000 | 0.965 | 0.035 | 0.000 |
| delta_support_guard_b0_b1 | 0.060 | 0.020 | 0.188 | 127.6 | 0.996 | 0.965 | 0.035 | 1.000 |
| prompt_style_rule_b0_b1 | 0.060 | 0.020 | 0.188 | 127.6 | 0.996 | 0.965 | 0.035 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.060 | 0.020 | 0.188 | 127.6 | 0.996 | 0.965 | 0.035 | 1.000 |
| delta_ridge_b0_b1 | 0.039 | 0.041 | 0.188 | 148.6 | 0.766 | 0.734 | 0.035 | 0.000 |
| delta_threshold_b0_b1 | 0.021 | 0.058 | 0.188 | 166.2 | 0.566 | 0.547 | 0.035 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.021 | 0.058 | 0.188 | 166.2 | 0.566 | 0.547 | 0.035 | 0.000 |
| group_robust_value_risk_fallback | -0.018 | 0.098 | 0.191 | 209.8 | 0.555 | 0.555 | 0.137 | 0.078 |
| value_risk_fallback | -0.018 | 0.098 | 0.191 | 209.8 | 0.555 | 0.555 | 0.137 | 0.078 |
| always_b1 | -0.025 | 0.104 | 0.191 | 216.2 | 1.000 | 0.004 | 0.031 | 0.000 |
| value_ridge_b0_b1_b2 | -0.029 | 0.109 | 0.191 | 220.4 | 0.484 | 0.484 | 0.145 | 0.000 |
| always_b2 | -0.395 | 0.475 | 0.203 | 598.5 | 1.000 | 0.031 | 0.945 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_threshold_b0_b1 | -0.046 | 0.235 | 0.121 | 167.0 | 0.410 | 0.316 | 0.285 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.046 | 0.235 | 0.121 | 167.0 | 0.410 | 0.316 | 0.285 | 0.000 |
| delta_ridge_b0_b1 | -0.086 | 0.275 | 0.051 | 136.5 | 0.613 | 0.457 | 0.355 | 0.000 |
| value_ridge_b0_b1_b2 | -0.087 | 0.276 | 0.055 | 141.3 | 0.422 | 0.422 | 0.352 | 0.000 |
| group_robust_value_risk_fallback | -0.096 | 0.285 | 0.035 | 131.1 | 0.477 | 0.477 | 0.371 | 0.113 |
| value_risk_fallback | -0.096 | 0.285 | 0.035 | 131.1 | 0.477 | 0.477 | 0.371 | 0.113 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.294 | 0.008 | 112.6 | 0.793 | 0.602 | 0.398 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.105 | 0.294 | 0.008 | 112.6 | 0.793 | 0.602 | 0.398 | 1.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.073 | 0.004 | 148.6 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.145 | 0.073 | 0.004 | 148.6 | 0.957 | 0.891 | 0.109 | 1.000 |
| group_robust_value_risk_fallback | -0.180 | 0.109 | 0.035 | 215.3 | 0.316 | 0.316 | 0.078 | 0.102 |
| value_risk_fallback | -0.180 | 0.109 | 0.035 | 215.3 | 0.316 | 0.316 | 0.078 | 0.102 |
| value_ridge_b0_b1_b2 | -0.182 | 0.111 | 0.043 | 225.1 | 0.242 | 0.242 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.194 | 0.123 | 0.043 | 237.1 | 0.121 | 0.121 | 0.070 | 0.000 |
| always_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 1.000 | 0.043 | 0.070 | 0.000 |
| delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.130 | 0.043 | 244.6 | 0.043 | 0.043 | 0.070 | 0.000 |
| always_b2 | -0.547 | 0.475 | 0.082 | 628.6 | 1.000 | 0.066 | 0.934 | 0.000 |
