# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.052 | 0.097 | 0.212 | 160.9 | 0.584 | 0.584 | 0.122 |
| environment_mean_utility | 0.037 | 0.112 | 0.194 | 156.5 | 0.650 | 0.650 | 0.141 |
| value_risk_fallback | 0.032 | 0.117 | 0.181 | 149.7 | 0.656 | 0.656 | 0.153 |
| value_ridge_b0_b1_b2 | 0.029 | 0.120 | 0.191 | 162.1 | 0.516 | 0.516 | 0.144 |
| delta_ridge_b0_b1 | 0.023 | 0.126 | 0.181 | 158.4 | 0.575 | 0.537 | 0.153 |
| prompt_style_rule_b0_b1 | 0.011 | 0.138 | 0.169 | 157.6 | 0.625 | 0.569 | 0.166 |
| always_b1 | 0.007 | 0.141 | 0.209 | 201.9 | 1.000 | 0.125 | 0.125 |
| global_mean_utility | 0.007 | 0.141 | 0.209 | 201.9 | 0.125 | 0.125 | 0.125 |
| delta_support_guard_b0_b1 | -0.000 | 0.149 | 0.153 | 153.5 | 0.559 | 0.516 | 0.181 |
| always_b0 | -0.027 | 0.176 | 0.094 | 121.2 | 1.000 | 0.759 | 0.241 |
| always_b2 | -0.293 | 0.442 | 0.284 | 577.5 | 1.000 | 0.116 | 0.838 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.187 | 0.052 | 0.312 | 125.7 | 0.516 | 0.516 | 0.062 |
| value_risk_fallback | 0.150 | 0.089 | 0.266 | 115.5 | 0.641 | 0.641 | 0.109 |
| always_b0 | 0.149 | 0.090 | 0.250 | 100.8 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.922 | 0.859 | 0.125 |
| delta_ridge_b0_b1 | 0.143 | 0.096 | 0.266 | 122.6 | 0.516 | 0.484 | 0.109 |
| value_ridge_b0_b1_b2 | 0.139 | 0.100 | 0.266 | 126.5 | 0.391 | 0.391 | 0.109 |
| always_b1 | 0.134 | 0.105 | 0.281 | 147.5 | 1.000 | 0.062 | 0.094 |
| global_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| delta_support_guard_b0_b1 | 0.127 | 0.112 | 0.250 | 123.4 | 0.422 | 0.391 | 0.125 |
| environment_mean_utility | 0.115 | 0.124 | 0.219 | 103.7 | 0.844 | 0.844 | 0.156 |
| always_b2 | -0.205 | 0.444 | 0.297 | 501.6 | 1.000 | 0.062 | 0.750 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| delta_ridge_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| environment_mean_utility | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| environment_prompt_bucket | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| global_mean_utility | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| value_ridge_b0_b1_b2 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| value_risk_fallback | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| delta_support_guard_b0_b1 | 0.041 | 0.298 | 0.219 | 178.1 | 0.438 | 0.391 | 0.391 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| delta_ridge_b0_b1 | -0.132 | 0.053 | 0.016 | 147.7 | 0.969 | 0.922 | 0.078 |
| delta_support_guard_b0_b1 | -0.132 | 0.053 | 0.016 | 147.7 | 0.969 | 0.922 | 0.078 |
| environment_mean_utility | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| environment_prompt_bucket | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| value_risk_fallback | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| value_ridge_b0_b1_b2 | -0.134 | 0.054 | 0.016 | 149.2 | 0.906 | 0.906 | 0.078 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| environment_mean_utility | 0.067 | 0.024 | 0.188 | 120.1 | 0.953 | 0.953 | 0.047 |
| environment_prompt_bucket | 0.067 | 0.024 | 0.188 | 120.1 | 0.953 | 0.953 | 0.047 |
| prompt_style_rule_b0_b1 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| value_risk_fallback | 0.049 | 0.042 | 0.188 | 138.1 | 0.766 | 0.766 | 0.047 |
| delta_ridge_b0_b1 | 0.033 | 0.059 | 0.188 | 154.6 | 0.594 | 0.578 | 0.047 |
| delta_support_guard_b0_b1 | 0.031 | 0.060 | 0.188 | 156.1 | 0.562 | 0.562 | 0.047 |
| value_ridge_b0_b1_b2 | 0.028 | 0.063 | 0.188 | 159.1 | 0.500 | 0.500 | 0.047 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.013 | 0.168 | 0.188 | 200.8 | 1.000 | 0.172 | 0.172 |
| environment_mean_utility | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 |
| environment_prompt_bucket | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 |
| global_mean_utility | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 |
| value_ridge_b0_b1_b2 | -0.040 | 0.194 | 0.125 | 165.1 | 0.422 | 0.422 | 0.234 |
| value_risk_fallback | -0.058 | 0.213 | 0.078 | 136.5 | 0.594 | 0.594 | 0.281 |
| delta_support_guard_b0_b1 | -0.068 | 0.223 | 0.094 | 162.0 | 0.406 | 0.312 | 0.266 |
| delta_ridge_b0_b1 | -0.078 | 0.233 | 0.078 | 156.5 | 0.438 | 0.344 | 0.281 |
| always_b0 | -0.096 | 0.250 | 0.016 | 111.7 | 1.000 | 0.656 | 0.344 |
| prompt_style_rule_b0_b1 | -0.098 | 0.252 | 0.016 | 113.2 | 0.812 | 0.641 | 0.344 |
| always_b2 | -0.285 | 0.440 | 0.297 | 582.2 | 1.000 | 0.172 | 0.828 |
