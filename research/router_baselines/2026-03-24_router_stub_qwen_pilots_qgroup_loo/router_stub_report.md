# Router Stub Baseline Report

> Note: `environment_*` policies use environment identity and should be treated as optimistic context baselines, not deployable prompt-only routers.
> Note: current label files still come from pilots generated before the new B2 vote-based selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.088 | 0.131 | 0.250 | 161.7 | 0.594 | 0.594 | 0.156 |
| prompt_style_rule_b0_b1 | 0.078 | 0.141 | 0.250 | 172.3 | 0.625 | 0.562 | 0.156 |
| always_b1 | 0.067 | 0.152 | 0.281 | 214.3 | 1.000 | 0.188 | 0.125 |
| global_mean_utility | 0.067 | 0.152 | 0.281 | 214.3 | 0.188 | 0.188 | 0.125 |
| delta_ridge_b0_b1 | 0.064 | 0.155 | 0.250 | 185.7 | 0.469 | 0.438 | 0.156 |
| environment_mean_utility | 0.006 | 0.213 | 0.188 | 181.3 | 0.344 | 0.344 | 0.219 |
| always_b0 | -0.004 | 0.223 | 0.125 | 128.6 | 1.000 | 0.719 | 0.281 |
| always_b2 | -0.276 | 0.495 | 0.312 | 588.9 | 1.000 | 0.094 | 0.844 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_ridge_b0_b1 | -0.002 | 0.142 | 0.125 | 126.8 | 0.750 | 0.625 | 0.250 |
| always_b1 | -0.050 | 0.190 | 0.125 | 174.8 | 1.000 | 0.125 | 0.250 |
| global_mean_utility | -0.050 | 0.190 | 0.125 | 174.8 | 0.125 | 0.125 | 0.250 |
| always_b0 | -0.103 | 0.243 | 0.000 | 102.8 | 1.000 | 0.625 | 0.375 |
| prompt_style_rule_b0_b1 | -0.103 | 0.243 | 0.000 | 102.8 | 0.875 | 0.625 | 0.375 |
| environment_prompt_bucket | -0.115 | 0.255 | 0.000 | 114.8 | 0.375 | 0.375 | 0.375 |
| environment_mean_utility | -0.163 | 0.303 | 0.000 | 162.8 | 0.000 | 0.000 | 0.375 |
| always_b2 | -0.169 | 0.309 | 0.375 | 544.0 | 1.000 | 0.250 | 0.625 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.298 | 0.125 | 0.500 | 202.4 | 1.000 | 0.375 | 0.125 |
| environment_mean_utility | 0.298 | 0.125 | 0.500 | 202.4 | 0.375 | 0.375 | 0.125 |
| global_mean_utility | 0.298 | 0.125 | 0.500 | 202.4 | 0.375 | 0.375 | 0.125 |
| prompt_style_rule_b0_b1 | 0.298 | 0.125 | 0.500 | 202.4 | 0.375 | 0.375 | 0.125 |
| delta_ridge_b0_b1 | 0.179 | 0.243 | 0.375 | 195.9 | 0.250 | 0.250 | 0.250 |
| environment_prompt_bucket | 0.179 | 0.243 | 0.375 | 195.9 | 0.250 | 0.250 | 0.250 |
| always_b2 | 0.061 | 0.361 | 0.625 | 563.5 | 1.000 | 0.125 | 0.750 |
| always_b0 | 0.001 | 0.421 | 0.125 | 123.5 | 1.000 | 0.500 | 0.500 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.181 | 0.024 | 0.375 | 193.5 | 0.750 | 0.750 | 0.000 |
| delta_ridge_b0_b1 | 0.057 | 0.149 | 0.250 | 193.5 | 0.750 | 0.750 | 0.125 |
| always_b1 | 0.009 | 0.197 | 0.250 | 241.5 | 1.000 | 0.250 | 0.125 |
| global_mean_utility | 0.009 | 0.197 | 0.250 | 241.5 | 0.250 | 0.250 | 0.125 |
| prompt_style_rule_b0_b1 | 0.009 | 0.197 | 0.250 | 241.5 | 0.250 | 0.250 | 0.125 |
| always_b0 | -0.021 | 0.226 | 0.125 | 145.5 | 1.000 | 0.750 | 0.250 |
| environment_mean_utility | -0.217 | 0.423 | 0.000 | 217.5 | 0.000 | 0.000 | 0.375 |
| always_b2 | -0.500 | 0.706 | 0.125 | 625.5 | 1.000 | 0.000 | 1.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.107 | 0.000 | 0.250 | 142.6 | 1.000 | 1.000 | 0.000 |
| environment_mean_utility | 0.107 | 0.000 | 0.250 | 142.6 | 1.000 | 1.000 | 0.000 |
| environment_prompt_bucket | 0.107 | 0.000 | 0.250 | 142.6 | 1.000 | 1.000 | 0.000 |
| prompt_style_rule_b0_b1 | 0.107 | 0.000 | 0.250 | 142.6 | 1.000 | 1.000 | 0.000 |
| delta_ridge_b0_b1 | 0.023 | 0.084 | 0.250 | 226.6 | 0.125 | 0.125 | 0.000 |
| always_b1 | 0.011 | 0.096 | 0.250 | 238.6 | 1.000 | 0.000 | 0.000 |
| global_mean_utility | 0.011 | 0.096 | 0.250 | 238.6 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.498 | 0.605 | 0.125 | 622.6 | 1.000 | 0.000 | 1.000 |
