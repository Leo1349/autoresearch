# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.004 | 0.033 | 0.125 | 128.6 | 1.000 | 0.938 | 0.062 |
| delta_ridge_b0_b1 | -0.004 | 0.033 | 0.125 | 128.6 | 1.000 | 0.938 | 0.062 |
| environment_mean_utility | -0.004 | 0.033 | 0.125 | 128.6 | 0.938 | 0.938 | 0.062 |
| environment_prompt_bucket | -0.004 | 0.033 | 0.125 | 128.6 | 0.938 | 0.938 | 0.062 |
| global_mean_utility | -0.004 | 0.033 | 0.125 | 128.6 | 0.938 | 0.938 | 0.062 |
| prompt_style_rule_b0_b1 | -0.047 | 0.076 | 0.125 | 172.3 | 0.500 | 0.438 | 0.062 |
| always_b1 | -0.089 | 0.118 | 0.125 | 214.3 | 1.000 | 0.000 | 0.062 |
| always_b2 | -0.433 | 0.462 | 0.156 | 588.9 | 1.000 | 0.062 | 0.906 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.147 | 0.065 | 0.250 | 102.8 | 1.000 | 0.875 | 0.125 |
| delta_ridge_b0_b1 | 0.147 | 0.065 | 0.250 | 102.8 | 1.000 | 0.875 | 0.125 |
| environment_mean_utility | 0.147 | 0.065 | 0.250 | 102.8 | 0.875 | 0.875 | 0.125 |
| environment_prompt_bucket | 0.147 | 0.065 | 0.250 | 102.8 | 0.875 | 0.875 | 0.125 |
| global_mean_utility | 0.147 | 0.065 | 0.250 | 102.8 | 0.875 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.147 | 0.065 | 0.250 | 102.8 | 1.000 | 0.875 | 0.125 |
| always_b1 | 0.075 | 0.137 | 0.250 | 174.8 | 1.000 | 0.000 | 0.125 |
| always_b2 | -0.169 | 0.381 | 0.375 | 544.0 | 1.000 | 0.125 | 0.750 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.123 | 0.000 | 0.000 | 123.5 | 1.000 | 1.000 | 0.000 |
| delta_ridge_b0_b1 | -0.123 | 0.000 | 0.000 | 123.5 | 1.000 | 1.000 | 0.000 |
| environment_mean_utility | -0.123 | 0.000 | 0.000 | 123.5 | 1.000 | 1.000 | 0.000 |
| environment_prompt_bucket | -0.123 | 0.000 | 0.000 | 123.5 | 1.000 | 1.000 | 0.000 |
| global_mean_utility | -0.123 | 0.000 | 0.000 | 123.5 | 1.000 | 1.000 | 0.000 |
| always_b1 | -0.202 | 0.079 | 0.000 | 202.4 | 1.000 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.202 | 0.079 | 0.000 | 202.4 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.564 | 0.440 | 0.000 | 563.5 | 1.000 | 0.000 | 1.000 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.145 | 0.000 | 0.000 | 145.5 | 1.000 | 1.000 | 0.000 |
| delta_ridge_b0_b1 | -0.145 | 0.000 | 0.000 | 145.5 | 1.000 | 1.000 | 0.000 |
| environment_mean_utility | -0.145 | 0.000 | 0.000 | 145.5 | 1.000 | 1.000 | 0.000 |
| environment_prompt_bucket | -0.145 | 0.000 | 0.000 | 145.5 | 1.000 | 1.000 | 0.000 |
| global_mean_utility | -0.145 | 0.000 | 0.000 | 145.5 | 1.000 | 1.000 | 0.000 |
| always_b1 | -0.241 | 0.096 | 0.000 | 241.5 | 1.000 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.241 | 0.096 | 0.000 | 241.5 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.625 | 0.480 | 0.000 | 625.5 | 1.000 | 0.000 | 1.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.107 | 0.065 | 0.250 | 142.6 | 1.000 | 0.875 | 0.125 |
| delta_ridge_b0_b1 | 0.107 | 0.065 | 0.250 | 142.6 | 1.000 | 0.875 | 0.125 |
| environment_mean_utility | 0.107 | 0.065 | 0.250 | 142.6 | 0.875 | 0.875 | 0.125 |
| environment_prompt_bucket | 0.107 | 0.065 | 0.250 | 142.6 | 0.875 | 0.875 | 0.125 |
| global_mean_utility | 0.107 | 0.065 | 0.250 | 142.6 | 0.875 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.107 | 0.065 | 0.250 | 142.6 | 1.000 | 0.875 | 0.125 |
| always_b1 | 0.011 | 0.161 | 0.250 | 238.6 | 1.000 | 0.000 | 0.125 |
| always_b2 | -0.373 | 0.545 | 0.250 | 622.6 | 1.000 | 0.125 | 0.875 |
