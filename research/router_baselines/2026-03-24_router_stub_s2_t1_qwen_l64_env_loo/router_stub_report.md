# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.032 | 0.161 | 0.195 | 227.1 | 1.000 | 0.195 | 0.156 |
| prompt_style_rule_b0_b1 | -0.032 | 0.161 | 0.195 | 227.1 | 0.195 | 0.195 | 0.156 |
| delta_ridge_b0_b1 | -0.099 | 0.229 | 0.102 | 200.9 | 0.305 | 0.250 | 0.250 |
| value_ridge_b0_b1_b2 | -0.113 | 0.242 | 0.148 | 261.2 | 0.391 | 0.391 | 0.359 |
| always_b0 | -0.129 | 0.259 | 0.008 | 136.7 | 1.000 | 0.656 | 0.344 |
| value_risk_fallback | -0.143 | 0.273 | 0.109 | 252.7 | 0.398 | 0.398 | 0.398 |
| environment_mean_utility | -0.169 | 0.299 | 0.016 | 184.7 | 0.211 | 0.211 | 0.336 |
| environment_prompt_bucket | -0.169 | 0.299 | 0.016 | 184.7 | 0.211 | 0.211 | 0.336 |
| global_mean_utility | -0.169 | 0.299 | 0.016 | 184.7 | 0.211 | 0.211 | 0.336 |
| always_b2 | -0.304 | 0.433 | 0.305 | 608.3 | 1.000 | 0.148 | 0.844 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| value_ridge_b0_b1_b2 | 0.095 | 0.244 | 0.266 | 170.8 | 0.531 | 0.531 | 0.344 |
| value_risk_fallback | 0.032 | 0.307 | 0.188 | 155.3 | 0.531 | 0.531 | 0.422 |
| delta_ridge_b0_b1 | 0.014 | 0.325 | 0.172 | 158.2 | 0.578 | 0.469 | 0.438 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |
| environment_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| environment_prompt_bucket | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| global_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 |
| delta_ridge_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| environment_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| environment_prompt_bucket | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| value_risk_fallback | -0.319 | 0.239 | 0.031 | 350.2 | 0.266 | 0.266 | 0.375 |
| value_ridge_b0_b1_b2 | -0.320 | 0.241 | 0.031 | 351.7 | 0.250 | 0.250 | 0.375 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 |
