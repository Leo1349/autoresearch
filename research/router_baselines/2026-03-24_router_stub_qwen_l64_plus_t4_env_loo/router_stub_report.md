# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| prompt_style_rule_b0_b1 | 0.022 | 0.134 | 0.184 | 162.3 | 0.594 | 0.556 | 0.153 |
| always_b1 | 0.020 | 0.135 | 0.222 | 201.8 | 1.000 | 0.132 | 0.115 |
| value_ridge_b0_b1_b2 | -0.021 | 0.177 | 0.146 | 167.1 | 0.347 | 0.347 | 0.194 |
| always_b0 | -0.021 | 0.177 | 0.101 | 122.1 | 1.000 | 0.764 | 0.236 |
| environment_mean_utility | -0.041 | 0.196 | 0.142 | 183.0 | 0.139 | 0.139 | 0.194 |
| environment_prompt_bucket | -0.041 | 0.196 | 0.142 | 183.0 | 0.139 | 0.139 | 0.194 |
| global_mean_utility | -0.041 | 0.196 | 0.142 | 183.0 | 0.139 | 0.139 | 0.194 |
| delta_ridge_b0_b1 | -0.047 | 0.203 | 0.122 | 168.8 | 0.358 | 0.285 | 0.215 |
| value_risk_fallback | -0.053 | 0.208 | 0.108 | 160.1 | 0.340 | 0.340 | 0.233 |
| always_b2 | -0.296 | 0.451 | 0.281 | 576.8 | 1.000 | 0.104 | 0.844 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.149 | 0.090 | 0.250 | 100.8 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.922 | 0.859 | 0.125 |
| delta_ridge_b0_b1 | 0.139 | 0.100 | 0.266 | 126.4 | 0.469 | 0.438 | 0.109 |
| value_risk_fallback | 0.138 | 0.101 | 0.266 | 127.9 | 0.344 | 0.344 | 0.109 |
| always_b1 | 0.134 | 0.105 | 0.281 | 147.5 | 1.000 | 0.062 | 0.094 |
| environment_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| environment_prompt_bucket | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| global_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| value_ridge_b0_b1_b2 | 0.132 | 0.107 | 0.266 | 133.9 | 0.281 | 0.281 | 0.109 |
| always_b2 | -0.205 | 0.444 | 0.297 | 501.6 | 1.000 | 0.062 | 0.750 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| value_ridge_b0_b1_b2 | -0.014 | 0.353 | 0.125 | 139.2 | 0.484 | 0.484 | 0.484 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| delta_ridge_b0_b1 | -0.074 | 0.412 | 0.062 | 136.1 | 0.641 | 0.406 | 0.547 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |
| environment_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| environment_prompt_bucket | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| global_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| value_risk_fallback | -0.127 | 0.466 | 0.000 | 127.2 | 0.375 | 0.375 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| value_risk_fallback | -0.211 | 0.132 | 0.031 | 242.2 | 0.047 | 0.047 | 0.062 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 |
| delta_ridge_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| environment_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| environment_prompt_bucket | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| value_ridge_b0_b1_b2 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| prompt_style_rule_b0_b1 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| value_risk_fallback | 0.019 | 0.072 | 0.188 | 168.1 | 0.469 | 0.469 | 0.062 |
| value_ridge_b0_b1_b2 | 0.016 | 0.075 | 0.188 | 171.1 | 0.438 | 0.438 | 0.062 |
| delta_ridge_b0_b1 | -0.009 | 0.101 | 0.188 | 196.6 | 0.125 | 0.125 | 0.047 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 |
| environment_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| environment_prompt_bucket | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 1.000 | 0.281 | 0.125 |
| environment_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| environment_prompt_bucket | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| global_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| value_ridge_b0_b1_b2 | -0.035 | 0.252 | 0.094 | 128.4 | 0.656 | 0.656 | 0.312 |
| always_b0 | -0.111 | 0.328 | 0.000 | 110.6 | 1.000 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 |
| value_risk_fallback | -0.111 | 0.328 | 0.000 | 110.6 | 0.594 | 0.594 | 0.406 |
| delta_ridge_b0_b1 | -0.114 | 0.331 | 0.000 | 113.6 | 0.688 | 0.562 | 0.406 |
| always_b2 | -0.299 | 0.516 | 0.281 | 579.8 | 1.000 | 0.125 | 0.875 |
