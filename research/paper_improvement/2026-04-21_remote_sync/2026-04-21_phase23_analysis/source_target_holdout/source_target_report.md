# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S2`
- Test environments: `T4, T6, T7, T8`
- Train counts: `{'S2': 256}`
- Test counts: `{'T4': 256, 'T6': 256, 'T7': 256, 'T8': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.110 | 0.079 | 0.017 | 126.3 | 1.000 | 0.889 | 0.111 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.110 | 0.079 | 0.017 | 126.3 | 0.889 | 0.889 | 0.111 | 0.000 |
| delta_support_guard_b0_b1 | -0.110 | 0.079 | 0.017 | 126.3 | 0.946 | 0.889 | 0.111 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.110 | 0.079 | 0.017 | 126.3 | 0.889 | 0.889 | 0.111 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.110 | 0.079 | 0.017 | 126.3 | 0.946 | 0.889 | 0.111 | 1.000 |
| group_robust_value_risk_fallback | -0.112 | 0.081 | 0.019 | 130.6 | 0.843 | 0.843 | 0.109 | 0.002 |
| value_risk_fallback | -0.112 | 0.081 | 0.019 | 130.6 | 0.843 | 0.843 | 0.109 | 0.002 |
| value_ridge_b0_b1_b2 | -0.112 | 0.081 | 0.019 | 130.8 | 0.841 | 0.841 | 0.109 | 0.000 |
| delta_ridge_b0_b1 | -0.113 | 0.082 | 0.018 | 130.2 | 0.903 | 0.847 | 0.110 | 0.000 |
| delta_threshold_b0_b1 | -0.114 | 0.084 | 0.020 | 134.0 | 0.861 | 0.806 | 0.108 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.114 | 0.084 | 0.020 | 134.0 | 0.861 | 0.806 | 0.108 | 0.000 |
| prompt_style_rule_b0_b1 | -0.116 | 0.085 | 0.034 | 150.2 | 0.729 | 0.691 | 0.094 | 0.000 |
| always_b1 | -0.140 | 0.110 | 0.070 | 210.8 | 1.000 | 0.054 | 0.058 | 0.000 |
| always_b2 | -0.511 | 0.480 | 0.093 | 603.3 | 1.000 | 0.058 | 0.933 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.091 | 0.128 | 0.117 | 208.0 | 1.000 | 0.109 | 0.082 | 0.000 |
| delta_threshold_b0_b1 | -0.103 | 0.140 | 0.016 | 118.6 | 0.844 | 0.766 | 0.184 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.103 | 0.140 | 0.016 | 118.6 | 0.844 | 0.766 | 0.184 | 0.000 |
| always_b0 | -0.105 | 0.142 | 0.008 | 112.6 | 1.000 | 0.809 | 0.191 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.105 | 0.142 | 0.008 | 112.6 | 0.809 | 0.809 | 0.191 | 0.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.142 | 0.008 | 112.6 | 0.891 | 0.809 | 0.191 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.105 | 0.142 | 0.008 | 112.6 | 0.809 | 0.809 | 0.191 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.105 | 0.142 | 0.008 | 112.6 | 0.891 | 0.809 | 0.191 | 1.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.142 | 0.008 | 113.0 | 0.887 | 0.805 | 0.191 | 0.000 |
| delta_ridge_b0_b1 | -0.107 | 0.143 | 0.008 | 114.5 | 0.871 | 0.789 | 0.191 | 0.000 |
| group_robust_value_risk_fallback | -0.107 | 0.143 | 0.016 | 122.3 | 0.730 | 0.730 | 0.184 | 0.004 |
| value_risk_fallback | -0.107 | 0.143 | 0.016 | 122.3 | 0.730 | 0.730 | 0.184 | 0.004 |
| value_ridge_b0_b1_b2 | -0.107 | 0.144 | 0.016 | 122.7 | 0.727 | 0.727 | 0.184 | 0.000 |
| always_b2 | -0.471 | 0.508 | 0.121 | 592.6 | 1.000 | 0.082 | 0.918 | 0.000 |

## T6

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_ridge_b0_b1 | -0.062 | 0.026 | 0.059 | 120.1 | 0.973 | 0.945 | 0.039 | 0.000 |
| delta_threshold_b0_b1 | -0.063 | 0.028 | 0.059 | 121.9 | 0.930 | 0.902 | 0.039 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.063 | 0.028 | 0.059 | 121.9 | 0.930 | 0.902 | 0.039 | 0.000 |
| always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 1.000 | 0.957 | 0.043 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 | 0.957 | 0.043 | 0.000 |
| delta_support_guard_b0_b1 | -0.064 | 0.029 | 0.055 | 118.6 | 0.984 | 0.957 | 0.043 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 | 0.957 | 0.043 | 0.000 |
| prompt_style_rule_b0_b1 | -0.064 | 0.029 | 0.055 | 118.6 | 0.980 | 0.953 | 0.043 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.064 | 0.029 | 0.055 | 118.6 | 0.984 | 0.957 | 0.043 | 1.000 |
| group_robust_value_risk_fallback | -0.064 | 0.029 | 0.055 | 119.0 | 0.953 | 0.953 | 0.043 | 0.000 |
| value_ridge_b0_b1_b2 | -0.064 | 0.029 | 0.055 | 119.0 | 0.953 | 0.953 | 0.043 | 0.000 |
| value_risk_fallback | -0.064 | 0.029 | 0.055 | 119.0 | 0.953 | 0.953 | 0.043 | 0.000 |
| always_b1 | -0.119 | 0.084 | 0.070 | 189.3 | 1.000 | 0.016 | 0.027 | 0.000 |
| always_b2 | -0.508 | 0.473 | 0.078 | 586.3 | 1.000 | 0.027 | 0.934 | 0.000 |

## T7

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.163 | 0.107 | 0.000 | 162.6 | 1.000 | 0.848 | 0.152 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 | 0.848 | 0.152 | 0.000 |
| delta_support_guard_b0_b1 | -0.163 | 0.107 | 0.000 | 162.6 | 0.930 | 0.848 | 0.152 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 | 0.848 | 0.152 | 0.000 |
| group_robust_value_risk_fallback | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 | 0.848 | 0.152 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.163 | 0.107 | 0.000 | 162.6 | 0.930 | 0.848 | 0.152 | 1.000 |
| value_ridge_b0_b1_b2 | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 | 0.848 | 0.152 | 0.000 |
| value_risk_fallback | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 | 0.848 | 0.152 | 0.000 |
| delta_ridge_b0_b1 | -0.174 | 0.119 | 0.000 | 174.2 | 0.809 | 0.730 | 0.152 | 0.000 |
| delta_threshold_b0_b1 | -0.179 | 0.124 | 0.000 | 179.4 | 0.754 | 0.676 | 0.152 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.179 | 0.124 | 0.000 | 179.4 | 0.754 | 0.676 | 0.152 | 0.000 |
| always_b1 | -0.187 | 0.131 | 0.070 | 257.3 | 1.000 | 0.070 | 0.082 | 0.000 |
| prompt_style_rule_b0_b1 | -0.187 | 0.131 | 0.070 | 257.3 | 0.070 | 0.070 | 0.082 | 0.000 |
| always_b2 | -0.509 | 0.453 | 0.133 | 641.6 | 1.000 | 0.082 | 0.918 | 0.000 |

## T8

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.108 | 0.038 | 0.004 | 111.4 | 1.000 | 0.941 | 0.059 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.108 | 0.038 | 0.004 | 111.4 | 0.941 | 0.941 | 0.059 | 0.000 |
| delta_support_guard_b0_b1 | -0.108 | 0.038 | 0.004 | 111.4 | 0.980 | 0.941 | 0.059 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.108 | 0.038 | 0.004 | 111.4 | 0.941 | 0.941 | 0.059 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.108 | 0.038 | 0.004 | 111.4 | 0.980 | 0.941 | 0.059 | 1.000 |
| prompt_style_rule_b0_b1 | -0.108 | 0.038 | 0.004 | 111.8 | 0.977 | 0.938 | 0.059 | 0.000 |
| delta_ridge_b0_b1 | -0.108 | 0.039 | 0.004 | 112.2 | 0.961 | 0.922 | 0.059 | 0.000 |
| delta_threshold_b0_b1 | -0.112 | 0.042 | 0.004 | 116.1 | 0.918 | 0.879 | 0.059 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.112 | 0.042 | 0.004 | 116.1 | 0.918 | 0.879 | 0.059 | 0.000 |
| group_robust_value_risk_fallback | -0.115 | 0.045 | 0.004 | 118.6 | 0.840 | 0.840 | 0.059 | 0.004 |
| value_risk_fallback | -0.115 | 0.045 | 0.004 | 118.6 | 0.840 | 0.840 | 0.059 | 0.004 |
| value_ridge_b0_b1_b2 | -0.115 | 0.045 | 0.004 | 118.9 | 0.836 | 0.836 | 0.059 | 0.000 |
| always_b1 | -0.165 | 0.095 | 0.023 | 188.4 | 1.000 | 0.020 | 0.039 | 0.000 |
| always_b2 | -0.554 | 0.484 | 0.039 | 592.6 | 1.000 | 0.039 | 0.961 | 0.000 |
