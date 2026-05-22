# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_mean_utility | 0.008 | 0.121 | 0.188 | 179.1 | 0.641 | 0.641 | 0.164 |
| environment_prompt_bucket | 0.008 | 0.121 | 0.188 | 179.1 | 0.641 | 0.641 | 0.164 |
| delta_ridge_b0_b1 | 0.003 | 0.127 | 0.188 | 184.3 | 0.609 | 0.594 | 0.164 |
| value_ridge_b0_b1_b2 | -0.005 | 0.135 | 0.211 | 216.0 | 0.531 | 0.531 | 0.188 |
| value_risk_fallback | -0.012 | 0.142 | 0.195 | 207.3 | 0.539 | 0.539 | 0.195 |
| always_b1 | -0.032 | 0.161 | 0.195 | 227.1 | 1.000 | 0.195 | 0.156 |
| global_mean_utility | -0.032 | 0.161 | 0.195 | 227.1 | 0.195 | 0.195 | 0.156 |
| prompt_style_rule_b0_b1 | -0.032 | 0.161 | 0.195 | 227.1 | 0.195 | 0.195 | 0.156 |
| always_b0 | -0.129 | 0.259 | 0.008 | 136.7 | 1.000 | 0.656 | 0.344 |
| always_b2 | -0.304 | 0.433 | 0.305 | 608.3 | 1.000 | 0.148 | 0.844 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| delta_ridge_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| environment_mean_utility | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| environment_prompt_bucket | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| global_mean_utility | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| value_ridge_b0_b1_b2 | 0.122 | 0.217 | 0.375 | 252.9 | 0.328 | 0.328 | 0.312 |
| value_risk_fallback | 0.105 | 0.233 | 0.344 | 238.4 | 0.312 | 0.312 | 0.328 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_risk_fallback | -0.129 | 0.050 | 0.047 | 176.2 | 0.766 | 0.766 | 0.062 |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| environment_mean_utility | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| environment_prompt_bucket | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| value_ridge_b0_b1_b2 | -0.132 | 0.053 | 0.047 | 179.2 | 0.734 | 0.734 | 0.062 |
| delta_ridge_b0_b1 | -0.143 | 0.063 | 0.016 | 158.2 | 0.859 | 0.828 | 0.078 |
| always_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 1.000 | 0.031 | 0.062 |
| global_mean_utility | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| prompt_style_rule_b0_b1 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 |
