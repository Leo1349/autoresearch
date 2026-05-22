# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.068 | 0.080 | 0.219 | 151.0 | 0.688 | 0.688 | 0.109 |
| value_risk_fallback | 0.060 | 0.088 | 0.207 | 147.4 | 0.758 | 0.758 | 0.121 |
| delta_ridge_b0_b1 | 0.056 | 0.091 | 0.203 | 147.0 | 0.801 | 0.762 | 0.125 |
| value_ridge_b0_b1_b2 | 0.051 | 0.096 | 0.203 | 152.0 | 0.699 | 0.699 | 0.125 |
| environment_mean_utility | 0.050 | 0.098 | 0.195 | 145.5 | 0.770 | 0.770 | 0.133 |
| prompt_style_rule_b0_b1 | 0.038 | 0.109 | 0.207 | 168.8 | 0.578 | 0.551 | 0.121 |
| always_b1 | 0.013 | 0.135 | 0.215 | 202.2 | 1.000 | 0.113 | 0.113 |
| global_mean_utility | 0.013 | 0.135 | 0.215 | 202.2 | 0.113 | 0.113 | 0.113 |
| always_b0 | -0.010 | 0.158 | 0.113 | 123.5 | 1.000 | 0.785 | 0.215 |
| always_b2 | -0.295 | 0.443 | 0.281 | 576.4 | 1.000 | 0.102 | 0.840 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.187 | 0.052 | 0.312 | 125.7 | 0.516 | 0.516 | 0.062 |
| value_risk_fallback | 0.162 | 0.077 | 0.266 | 103.8 | 0.875 | 0.875 | 0.109 |
| value_ridge_b0_b1_b2 | 0.153 | 0.086 | 0.266 | 113.1 | 0.734 | 0.734 | 0.109 |
| always_b0 | 0.149 | 0.090 | 0.250 | 100.8 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.149 | 0.090 | 0.250 | 100.8 | 0.922 | 0.859 | 0.125 |
| delta_ridge_b0_b1 | 0.143 | 0.096 | 0.250 | 106.7 | 0.906 | 0.844 | 0.125 |
| always_b1 | 0.134 | 0.105 | 0.281 | 147.5 | 1.000 | 0.062 | 0.094 |
| global_mean_utility | 0.134 | 0.105 | 0.281 | 147.5 | 0.062 | 0.062 | 0.094 |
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
| always_b2 | -0.042 | 0.381 | 0.547 | 588.9 | 1.000 | 0.250 | 0.734 |
| always_b0 | -0.126 | 0.464 | 0.000 | 125.7 | 1.000 | 0.391 | 0.609 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.132 | 0.053 | 0.016 | 147.7 | 1.000 | 0.922 | 0.078 |
| delta_ridge_b0_b1 | -0.132 | 0.053 | 0.016 | 147.7 | 0.969 | 0.922 | 0.078 |
| environment_mean_utility | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| environment_prompt_bucket | -0.132 | 0.053 | 0.016 | 147.7 | 0.922 | 0.922 | 0.078 |
| value_risk_fallback | -0.134 | 0.054 | 0.016 | 149.2 | 0.906 | 0.906 | 0.078 |
| value_ridge_b0_b1_b2 | -0.152 | 0.073 | 0.000 | 152.2 | 0.875 | 0.875 | 0.094 |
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
| delta_ridge_b0_b1 | 0.064 | 0.027 | 0.188 | 123.1 | 0.969 | 0.922 | 0.047 |
| value_risk_fallback | 0.061 | 0.030 | 0.188 | 126.1 | 0.891 | 0.891 | 0.047 |
| value_ridge_b0_b1_b2 | 0.055 | 0.036 | 0.188 | 132.1 | 0.828 | 0.828 | 0.047 |
| always_b1 | -0.020 | 0.111 | 0.188 | 207.1 | 1.000 | 0.000 | 0.047 |
| global_mean_utility | -0.020 | 0.111 | 0.188 | 207.1 | 0.000 | 0.000 | 0.047 |
| always_b2 | -0.369 | 0.460 | 0.219 | 587.4 | 1.000 | 0.047 | 0.922 |
