# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses repaired vote-based pilot labels regenerated after parser repair and offline raw-JSONL reanalysis.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.202 | 0.035 | 0.406 | 204.2 | 0.812 | 0.812 | 0.031 |
| prompt_style_rule_b0_b1 | 0.109 | 0.128 | 0.281 | 172.3 | 0.656 | 0.625 | 0.156 |
| always_b1 | 0.036 | 0.202 | 0.250 | 214.3 | 1.000 | 0.156 | 0.188 |
| always_b0 | 0.028 | 0.210 | 0.156 | 128.6 | 1.000 | 0.719 | 0.281 |
| delta_ridge_b0_b1 | 0.027 | 0.210 | 0.188 | 160.3 | 0.656 | 0.625 | 0.250 |
| environment_mean_utility | 0.009 | 0.228 | 0.188 | 178.3 | 0.531 | 0.531 | 0.250 |
| value_ridge_b0_b1_b2 | -0.027 | 0.265 | 0.219 | 246.1 | 0.469 | 0.469 | 0.281 |
| global_mean_utility | -0.069 | 0.306 | 0.125 | 193.6 | 0.156 | 0.156 | 0.312 |
| always_b2 | -0.276 | 0.514 | 0.312 | 588.9 | 1.000 | 0.125 | 0.812 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.147 | 0.000 | 0.250 | 102.8 | 1.000 | 1.000 | 0.000 |
| environment_mean_utility | 0.147 | 0.000 | 0.250 | 102.8 | 1.000 | 1.000 | 0.000 |
| environment_prompt_bucket | 0.147 | 0.000 | 0.250 | 102.8 | 1.000 | 1.000 | 0.000 |
| prompt_style_rule_b0_b1 | 0.147 | 0.000 | 0.250 | 102.8 | 1.000 | 1.000 | 0.000 |
| delta_ridge_b0_b1 | 0.010 | 0.137 | 0.125 | 114.8 | 0.875 | 0.875 | 0.125 |
| global_mean_utility | -0.026 | 0.173 | 0.125 | 150.8 | 0.375 | 0.375 | 0.125 |
| always_b1 | -0.050 | 0.197 | 0.125 | 174.8 | 1.000 | 0.000 | 0.125 |
| value_ridge_b0_b1_b2 | -0.125 | 0.272 | 0.125 | 250.1 | 0.500 | 0.500 | 0.375 |
| always_b2 | -0.294 | 0.441 | 0.250 | 544.0 | 1.000 | 0.000 | 0.875 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.372 | 0.052 | 0.750 | 378.0 | 0.625 | 0.625 | 0.000 |
| always_b1 | 0.173 | 0.251 | 0.375 | 202.4 | 1.000 | 0.375 | 0.375 |
| delta_ridge_b0_b1 | 0.173 | 0.251 | 0.375 | 202.4 | 0.375 | 0.375 | 0.375 |
| prompt_style_rule_b0_b1 | 0.173 | 0.251 | 0.375 | 202.4 | 0.375 | 0.375 | 0.375 |
| always_b2 | 0.061 | 0.362 | 0.625 | 563.5 | 1.000 | 0.375 | 0.500 |
| value_ridge_b0_b1_b2 | 0.061 | 0.363 | 0.375 | 314.1 | 0.375 | 0.375 | 0.375 |
| environment_mean_utility | -0.000 | 0.424 | 0.250 | 250.4 | 0.250 | 0.250 | 0.500 |
| global_mean_utility | -0.055 | 0.478 | 0.125 | 179.6 | 0.125 | 0.125 | 0.625 |
| always_b0 | -0.123 | 0.547 | 0.000 | 123.5 | 1.000 | 0.250 | 0.750 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.181 | 0.024 | 0.375 | 193.5 | 0.750 | 0.750 | 0.000 |
| always_b1 | 0.009 | 0.197 | 0.250 | 241.5 | 1.000 | 0.250 | 0.125 |
| prompt_style_rule_b0_b1 | 0.009 | 0.197 | 0.250 | 241.5 | 0.250 | 0.250 | 0.125 |
| always_b0 | -0.021 | 0.226 | 0.125 | 145.5 | 1.000 | 0.750 | 0.250 |
| value_ridge_b0_b1_b2 | -0.129 | 0.334 | 0.125 | 253.5 | 0.375 | 0.375 | 0.250 |
| delta_ridge_b0_b1 | -0.181 | 0.387 | 0.000 | 181.5 | 0.375 | 0.375 | 0.375 |
| global_mean_utility | -0.205 | 0.411 | 0.000 | 205.5 | 0.125 | 0.125 | 0.375 |
| environment_mean_utility | -0.217 | 0.423 | 0.000 | 217.5 | 0.000 | 0.000 | 0.375 |
| always_b2 | -0.500 | 0.706 | 0.125 | 625.5 | 1.000 | 0.000 | 1.000 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.107 | 0.065 | 0.250 | 142.6 | 1.000 | 0.875 | 0.125 |
| delta_ridge_b0_b1 | 0.107 | 0.065 | 0.250 | 142.6 | 1.000 | 0.875 | 0.125 |
| environment_mean_utility | 0.107 | 0.065 | 0.250 | 142.6 | 0.875 | 0.875 | 0.125 |
| environment_prompt_bucket | 0.107 | 0.065 | 0.250 | 142.6 | 0.875 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.107 | 0.065 | 0.250 | 142.6 | 1.000 | 0.875 | 0.125 |
| value_ridge_b0_b1_b2 | 0.083 | 0.089 | 0.250 | 166.6 | 0.625 | 0.625 | 0.125 |
| always_b1 | 0.011 | 0.161 | 0.250 | 238.6 | 1.000 | 0.000 | 0.125 |
| global_mean_utility | 0.011 | 0.161 | 0.250 | 238.6 | 0.000 | 0.000 | 0.125 |
| always_b2 | -0.373 | 0.545 | 0.250 | 622.6 | 1.000 | 0.125 | 0.875 |
