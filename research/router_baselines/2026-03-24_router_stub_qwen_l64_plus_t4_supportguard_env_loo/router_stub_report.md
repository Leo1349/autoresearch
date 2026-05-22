# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| prompt_style_rule_b0_b1 | 0.011 | 0.138 | 0.169 | 157.6 | 0.625 | 0.569 | 0.166 |
| always_b1 | 0.007 | 0.141 | 0.209 | 201.9 | 1.000 | 0.125 | 0.125 |
| always_b0 | -0.027 | 0.176 | 0.094 | 121.2 | 1.000 | 0.759 | 0.241 |
| environment_mean_utility | -0.047 | 0.196 | 0.138 | 184.9 | 0.131 | 0.131 | 0.197 |
| environment_prompt_bucket | -0.047 | 0.196 | 0.138 | 184.9 | 0.131 | 0.131 | 0.197 |
| global_mean_utility | -0.047 | 0.196 | 0.138 | 184.9 | 0.131 | 0.131 | 0.197 |
| value_ridge_b0_b1_b2 | -0.051 | 0.200 | 0.106 | 157.5 | 0.362 | 0.362 | 0.228 |
| delta_support_guard_b0_b1 | -0.053 | 0.202 | 0.094 | 147.2 | 0.578 | 0.487 | 0.241 |
| value_risk_fallback | -0.057 | 0.206 | 0.097 | 154.2 | 0.372 | 0.372 | 0.237 |
| delta_ridge_b0_b1 | -0.068 | 0.217 | 0.094 | 161.8 | 0.403 | 0.312 | 0.241 |
| always_b2 | -0.293 | 0.442 | 0.284 | 577.5 | 1.000 | 0.116 | 0.838 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.149 | 0.090 | 0.250 | 100.8 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.922 | 0.859 | 0.125 |
| always_b1 | 0.134 | 0.105 | 0.281 | 147.5 | 1.000 | 0.062 | 0.094 |
| environment_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| environment_prompt_bucket | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| global_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| value_ridge_b0_b1_b2 | 0.123 | 0.115 | 0.250 | 126.5 | 0.328 | 0.328 | 0.125 |
| value_risk_fallback | 0.123 | 0.115 | 0.250 | 126.5 | 0.328 | 0.328 | 0.125 |
| delta_ridge_b0_b1 | 0.115 | 0.124 | 0.234 | 119.5 | 0.516 | 0.484 | 0.141 |
| delta_support_guard_b0_b1 | 0.107 | 0.132 | 0.219 | 112.0 | 0.641 | 0.609 | 0.156 |
| always_b2 | -0.205 | 0.444 | 0.297 | 501.6 | 1.000 | 0.062 | 0.750 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |
| delta_ridge_b0_b1 | -0.126 | 0.464 | 0.000 | 125.7 | 0.641 | 0.391 | 0.609 |
| delta_support_guard_b0_b1 | -0.126 | 0.464 | 0.000 | 125.7 | 0.641 | 0.391 | 0.609 |
| environment_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| environment_prompt_bucket | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| global_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| value_ridge_b0_b1_b2 | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| value_risk_fallback | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| delta_support_guard_b0_b1 | -0.162 | 0.083 | 0.047 | 209.2 | 0.391 | 0.359 | 0.047 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 |
| delta_ridge_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| environment_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| environment_prompt_bucket | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| value_ridge_b0_b1_b2 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| value_risk_fallback | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| prompt_style_rule_b0_b1 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| value_risk_fallback | 0.028 | 0.063 | 0.188 | 159.1 | 0.500 | 0.500 | 0.047 |
| value_ridge_b0_b1_b2 | 0.027 | 0.065 | 0.188 | 160.6 | 0.484 | 0.484 | 0.047 |
| delta_support_guard_b0_b1 | 0.024 | 0.068 | 0.188 | 163.6 | 0.547 | 0.531 | 0.047 |
| delta_ridge_b0_b1 | -0.014 | 0.105 | 0.188 | 201.1 | 0.078 | 0.078 | 0.047 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 |
| environment_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| environment_prompt_bucket | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.013 | 0.168 | 0.188 | 200.8 | 1.000 | 0.172 | 0.172 |
| environment_mean_utility | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 |
| environment_prompt_bucket | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 |
| global_mean_utility | -0.013 | 0.168 | 0.188 | 200.8 | 0.172 | 0.172 | 0.172 |
| value_ridge_b0_b1_b2 | -0.069 | 0.223 | 0.062 | 131.1 | 0.578 | 0.578 | 0.297 |
| always_b0 | -0.096 | 0.250 | 0.016 | 111.7 | 1.000 | 0.656 | 0.344 |
| prompt_style_rule_b0_b1 | -0.098 | 0.252 | 0.016 | 113.2 | 0.812 | 0.641 | 0.344 |
| value_risk_fallback | -0.101 | 0.255 | 0.016 | 116.2 | 0.609 | 0.609 | 0.344 |
| delta_ridge_b0_b1 | -0.104 | 0.258 | 0.016 | 119.2 | 0.750 | 0.578 | 0.344 |
| delta_support_guard_b0_b1 | -0.110 | 0.264 | 0.016 | 125.6 | 0.672 | 0.547 | 0.344 |
| always_b2 | -0.285 | 0.440 | 0.297 | 582.2 | 1.000 | 0.172 | 0.828 |
