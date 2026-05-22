# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_ridge_b0_b1 | 0.055 | 0.083 | 0.203 | 148.6 | 0.812 | 0.781 | 0.117 |
| environment_mean_utility | 0.055 | 0.083 | 0.203 | 148.6 | 0.781 | 0.781 | 0.117 |
| value_ridge_b0_b1_b2 | 0.048 | 0.090 | 0.203 | 155.4 | 0.742 | 0.742 | 0.125 |
| prompt_style_rule_b0_b1 | 0.038 | 0.099 | 0.211 | 172.6 | 0.594 | 0.570 | 0.109 |
| value_risk_fallback | 0.035 | 0.102 | 0.188 | 152.2 | 0.750 | 0.750 | 0.141 |
| environment_prompt_bucket | 0.033 | 0.104 | 0.195 | 162.2 | 0.664 | 0.664 | 0.125 |
| always_b0 | -0.002 | 0.139 | 0.125 | 126.9 | 1.000 | 0.805 | 0.195 |
| always_b1 | -0.006 | 0.143 | 0.203 | 208.8 | 1.000 | 0.094 | 0.117 |
| global_mean_utility | -0.012 | 0.149 | 0.117 | 128.9 | 0.789 | 0.789 | 0.203 |
| always_b2 | -0.297 | 0.434 | 0.281 | 578.4 | 1.000 | 0.102 | 0.828 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| delta_ridge_b0_b1 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| environment_mean_utility | 0.150 | 0.032 | 0.250 | 99.5 | 0.938 | 0.938 | 0.062 |
| environment_prompt_bucket | 0.150 | 0.032 | 0.250 | 99.5 | 0.938 | 0.938 | 0.062 |
| prompt_style_rule_b0_b1 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| value_ridge_b0_b1_b2 | 0.150 | 0.032 | 0.250 | 99.5 | 0.938 | 0.938 | 0.062 |
| value_risk_fallback | 0.150 | 0.032 | 0.250 | 99.5 | 0.938 | 0.938 | 0.062 |
| global_mean_utility | 0.116 | 0.066 | 0.219 | 102.5 | 0.906 | 0.906 | 0.094 |
| always_b1 | 0.068 | 0.115 | 0.219 | 151.2 | 1.000 | 0.000 | 0.094 |
| always_b2 | -0.168 | 0.350 | 0.312 | 480.2 | 1.000 | 0.062 | 0.688 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 1.000 | 0.312 | 0.281 |
| delta_ridge_b0_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| environment_mean_utility | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| prompt_style_rule_b0_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| value_ridge_b0_b1_b2 | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| environment_prompt_bucket | 0.058 | 0.254 | 0.281 | 223.7 | 0.281 | 0.281 | 0.312 |
| value_risk_fallback | 0.042 | 0.269 | 0.250 | 207.8 | 0.250 | 0.250 | 0.344 |
| always_b2 | -0.058 | 0.369 | 0.531 | 589.1 | 1.000 | 0.281 | 0.688 |
| always_b0 | -0.125 | 0.436 | 0.000 | 124.6 | 1.000 | 0.406 | 0.594 |
| global_mean_utility | -0.127 | 0.438 | 0.000 | 126.6 | 0.406 | 0.406 | 0.594 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.115 | 0.073 | 0.031 | 146.6 | 1.000 | 0.906 | 0.094 |
| delta_ridge_b0_b1 | -0.115 | 0.073 | 0.031 | 146.6 | 0.938 | 0.906 | 0.094 |
| environment_mean_utility | -0.115 | 0.073 | 0.031 | 146.6 | 0.906 | 0.906 | 0.094 |
| value_ridge_b0_b1_b2 | -0.115 | 0.073 | 0.031 | 146.6 | 0.906 | 0.906 | 0.094 |
| value_risk_fallback | -0.115 | 0.073 | 0.031 | 146.6 | 0.906 | 0.906 | 0.094 |
| global_mean_utility | -0.118 | 0.076 | 0.031 | 149.6 | 0.875 | 0.875 | 0.094 |
| environment_prompt_bucket | -0.157 | 0.115 | 0.031 | 188.6 | 0.469 | 0.469 | 0.094 |
| always_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 1.000 | 0.062 | 0.062 |
| prompt_style_rule_b0_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| always_b2 | -0.564 | 0.521 | 0.062 | 626.6 | 1.000 | 0.031 | 0.969 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| delta_ridge_b0_b1 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| environment_mean_utility | 0.082 | 0.016 | 0.219 | 137.0 | 0.969 | 0.969 | 0.031 |
| environment_prompt_bucket | 0.082 | 0.016 | 0.219 | 137.0 | 0.969 | 0.969 | 0.031 |
| global_mean_utility | 0.082 | 0.016 | 0.219 | 137.0 | 0.969 | 0.969 | 0.031 |
| prompt_style_rule_b0_b1 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| value_risk_fallback | 0.064 | 0.034 | 0.219 | 155.0 | 0.906 | 0.906 | 0.062 |
| value_ridge_b0_b1_b2 | 0.055 | 0.043 | 0.219 | 164.0 | 0.812 | 0.812 | 0.062 |
| always_b1 | -0.011 | 0.109 | 0.219 | 230.0 | 1.000 | 0.000 | 0.031 |
| always_b2 | -0.399 | 0.497 | 0.219 | 617.7 | 1.000 | 0.031 | 0.969 |
