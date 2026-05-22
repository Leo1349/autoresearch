# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| prompt_style_rule_b0_b1 | 0.038 | 0.109 | 0.207 | 168.8 | 0.578 | 0.551 | 0.121 |
| always_b1 | 0.013 | 0.135 | 0.215 | 202.2 | 1.000 | 0.113 | 0.113 |
| always_b0 | -0.010 | 0.158 | 0.113 | 123.5 | 1.000 | 0.785 | 0.215 |
| value_ridge_b0_b1_b2 | -0.032 | 0.180 | 0.125 | 157.3 | 0.480 | 0.480 | 0.207 |
| value_risk_fallback | -0.032 | 0.180 | 0.125 | 157.3 | 0.480 | 0.480 | 0.207 |
| delta_ridge_b0_b1 | -0.038 | 0.186 | 0.117 | 155.4 | 0.566 | 0.480 | 0.211 |
| environment_mean_utility | -0.056 | 0.204 | 0.125 | 181.0 | 0.121 | 0.121 | 0.203 |
| environment_prompt_bucket | -0.056 | 0.204 | 0.125 | 181.0 | 0.121 | 0.121 | 0.203 |
| global_mean_utility | -0.056 | 0.204 | 0.125 | 181.0 | 0.121 | 0.121 | 0.203 |
| always_b2 | -0.295 | 0.443 | 0.281 | 576.4 | 1.000 | 0.102 | 0.840 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.149 | 0.090 | 0.250 | 100.8 | 1.000 | 0.875 | 0.125 |
| delta_ridge_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.938 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.922 | 0.859 | 0.125 |
| value_ridge_b0_b1_b2 | 0.149 | 0.090 | 0.250 | 100.8 | 0.859 | 0.859 | 0.125 |
| value_risk_fallback | 0.149 | 0.090 | 0.250 | 100.8 | 0.859 | 0.859 | 0.125 |
| always_b1 | 0.134 | 0.105 | 0.281 | 147.5 | 1.000 | 0.062 | 0.094 |
| environment_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| environment_prompt_bucket | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| global_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
| always_b2 | -0.205 | 0.444 | 0.297 | 501.6 | 1.000 | 0.062 | 0.750 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 1.000 | 0.359 | 0.250 |
| prompt_style_rule_b0_b1 | 0.149 | 0.190 | 0.359 | 210.5 | 0.359 | 0.359 | 0.250 |
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| value_ridge_b0_b1_b2 | -0.099 | 0.438 | 0.031 | 130.1 | 0.406 | 0.406 | 0.578 |
| value_risk_fallback | -0.099 | 0.438 | 0.031 | 130.1 | 0.406 | 0.406 | 0.578 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |
| environment_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| environment_prompt_bucket | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| global_mean_utility | -0.126 | 0.464 | 0.000 | 125.7 | 0.391 | 0.391 | 0.609 |
| delta_ridge_b0_b1 | -0.127 | 0.466 | 0.000 | 127.2 | 0.625 | 0.375 | 0.609 |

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
| value_ridge_b0_b1_b2 | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| value_risk_fallback | -0.212 | 0.133 | 0.031 | 243.7 | 0.031 | 0.031 | 0.062 |
| always_b2 | -0.565 | 0.486 | 0.062 | 627.7 | 1.000 | 0.047 | 0.953 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| prompt_style_rule_b0_b1 | 0.067 | 0.024 | 0.188 | 120.1 | 1.000 | 0.953 | 0.047 |
| delta_ridge_b0_b1 | 0.037 | 0.054 | 0.188 | 150.1 | 0.672 | 0.641 | 0.047 |
| value_ridge_b0_b1_b2 | 0.033 | 0.059 | 0.188 | 154.6 | 0.625 | 0.625 | 0.062 |
| value_risk_fallback | 0.033 | 0.059 | 0.188 | 154.6 | 0.625 | 0.625 | 0.062 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 |
| environment_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| environment_prompt_bucket | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 |
