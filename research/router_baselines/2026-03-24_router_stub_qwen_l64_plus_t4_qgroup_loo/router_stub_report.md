# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.069 | 0.086 | 0.226 | 156.3 | 0.642 | 0.642 | 0.111 |
| environment_mean_utility | 0.053 | 0.102 | 0.205 | 151.4 | 0.715 | 0.715 | 0.132 |
| value_risk_fallback | 0.042 | 0.114 | 0.194 | 152.8 | 0.639 | 0.639 | 0.142 |
| value_ridge_b0_b1_b2 | 0.039 | 0.116 | 0.201 | 162.2 | 0.517 | 0.517 | 0.135 |
| delta_ridge_b0_b1 | 0.038 | 0.117 | 0.198 | 160.1 | 0.573 | 0.545 | 0.139 |
| prompt_style_rule_b0_b1 | 0.022 | 0.134 | 0.184 | 162.3 | 0.594 | 0.556 | 0.153 |
| always_b1 | 0.020 | 0.135 | 0.222 | 201.8 | 1.000 | 0.132 | 0.115 |
| global_mean_utility | 0.020 | 0.135 | 0.222 | 201.8 | 0.132 | 0.132 | 0.115 |
| always_b0 | -0.021 | 0.177 | 0.101 | 122.1 | 1.000 | 0.764 | 0.236 |
| always_b2 | -0.296 | 0.451 | 0.281 | 576.8 | 1.000 | 0.104 | 0.844 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.187 | 0.052 | 0.312 | 125.7 | 0.516 | 0.516 | 0.062 |
| always_b0 | 0.149 | 0.090 | 0.250 | 100.8 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.922 | 0.859 | 0.125 |
| delta_ridge_b0_b1 | 0.141 | 0.098 | 0.266 | 124.9 | 0.453 | 0.422 | 0.109 |
| value_ridge_b0_b1_b2 | 0.139 | 0.100 | 0.266 | 126.5 | 0.359 | 0.359 | 0.109 |
| always_b1 | 0.134 | 0.105 | 0.281 | 147.5 | 1.000 | 0.062 | 0.094 |
| global_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| value_risk_fallback | 0.129 | 0.110 | 0.250 | 120.7 | 0.562 | 0.562 | 0.125 |
| environment_mean_utility | 0.115 | 0.124 | 0.219 | 103.7 | 0.844 | 0.844 | 0.156 |
| always_b2 | -0.205 | 0.444 | 0.297 | 501.6 | 1.000 | 0.062 | 0.750 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_risk_fallback | 0.150 | 0.188 | 0.359 | 209.0 | 0.359 | 0.359 | 0.250 |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| delta_ridge_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| environment_mean_utility | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| environment_prompt_bucket | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| global_mean_utility | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| value_ridge_b0_b1_b2 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| environment_mean_utility | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| environment_prompt_bucket | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| value_risk_fallback | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| delta_ridge_b0_b1 | -0.149 | 0.070 | 0.000 | 149.2 | 0.953 | 0.906 | 0.094 |
| value_ridge_b0_b1_b2 | -0.154 | 0.074 | 0.000 | 153.7 | 0.859 | 0.859 | 0.094 |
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
| value_risk_fallback | 0.045 | 0.047 | 0.188 | 142.6 | 0.703 | 0.703 | 0.047 |
| delta_ridge_b0_b1 | 0.028 | 0.063 | 0.188 | 159.1 | 0.547 | 0.531 | 0.047 |
| value_ridge_b0_b1_b2 | 0.025 | 0.066 | 0.188 | 162.1 | 0.469 | 0.469 | 0.047 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 1.000 | 0.281 | 0.125 |
| environment_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| environment_prompt_bucket | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| global_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| value_ridge_b0_b1_b2 | 0.033 | 0.184 | 0.188 | 154.5 | 0.562 | 0.562 | 0.219 |
| delta_ridge_b0_b1 | 0.003 | 0.214 | 0.156 | 153.5 | 0.531 | 0.469 | 0.250 |
| value_risk_fallback | -0.010 | 0.227 | 0.125 | 134.8 | 0.656 | 0.656 | 0.281 |
| always_b0 | -0.111 | 0.328 | 0.000 | 110.6 | 1.000 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 |
| always_b2 | -0.299 | 0.516 | 0.281 | 579.8 | 1.000 | 0.125 | 0.875 |
