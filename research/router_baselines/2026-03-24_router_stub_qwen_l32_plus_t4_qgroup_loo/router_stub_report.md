# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_mean_utility | 0.060 | 0.093 | 0.219 | 158.6 | 0.681 | 0.681 | 0.119 |
| environment_prompt_bucket | 0.043 | 0.110 | 0.212 | 169.5 | 0.588 | 0.588 | 0.125 |
| value_ridge_b0_b1_b2 | 0.029 | 0.124 | 0.206 | 176.8 | 0.463 | 0.463 | 0.138 |
| delta_ridge_b0_b1 | 0.023 | 0.130 | 0.194 | 170.6 | 0.481 | 0.463 | 0.144 |
| value_risk_fallback | 0.020 | 0.133 | 0.194 | 173.5 | 0.475 | 0.475 | 0.150 |
| always_b1 | 0.012 | 0.141 | 0.219 | 206.8 | 1.000 | 0.131 | 0.119 |
| global_mean_utility | 0.012 | 0.141 | 0.219 | 206.8 | 0.131 | 0.131 | 0.119 |
| prompt_style_rule_b0_b1 | 0.009 | 0.145 | 0.169 | 160.2 | 0.619 | 0.575 | 0.169 |
| always_b0 | -0.024 | 0.177 | 0.100 | 123.7 | 1.000 | 0.762 | 0.237 |
| always_b2 | -0.297 | 0.451 | 0.281 | 578.7 | 1.000 | 0.106 | 0.838 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| environment_mean_utility | 0.150 | 0.032 | 0.250 | 99.5 | 0.938 | 0.938 | 0.062 |
| environment_prompt_bucket | 0.150 | 0.032 | 0.250 | 99.5 | 0.938 | 0.938 | 0.062 |
| prompt_style_rule_b0_b1 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| delta_ridge_b0_b1 | 0.092 | 0.091 | 0.219 | 127.2 | 0.375 | 0.344 | 0.094 |
| value_ridge_b0_b1_b2 | 0.083 | 0.100 | 0.219 | 136.1 | 0.281 | 0.281 | 0.094 |
| value_risk_fallback | 0.083 | 0.100 | 0.219 | 136.1 | 0.312 | 0.312 | 0.094 |
| always_b1 | 0.068 | 0.115 | 0.219 | 151.2 | 1.000 | 0.000 | 0.094 |
| global_mean_utility | 0.068 | 0.115 | 0.219 | 151.2 | 0.000 | 0.000 | 0.094 |
| always_b2 | -0.168 | 0.350 | 0.312 | 480.2 | 1.000 | 0.062 | 0.688 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 1.000 | 0.312 | 0.281 |
| delta_ridge_b0_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| environment_mean_utility | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| global_mean_utility | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| prompt_style_rule_b0_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| value_ridge_b0_b1_b2 | 0.094 | 0.217 | 0.312 | 218.2 | 0.281 | 0.281 | 0.281 |
| value_risk_fallback | 0.071 | 0.240 | 0.281 | 210.2 | 0.281 | 0.281 | 0.312 |
| environment_prompt_bucket | 0.058 | 0.254 | 0.281 | 223.7 | 0.281 | 0.281 | 0.312 |
| always_b2 | -0.058 | 0.369 | 0.531 | 589.1 | 1.000 | 0.281 | 0.688 |
| always_b0 | -0.125 | 0.436 | 0.000 | 124.6 | 1.000 | 0.406 | 0.594 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.115 | 0.073 | 0.031 | 146.6 | 1.000 | 0.906 | 0.094 |
| delta_ridge_b0_b1 | -0.115 | 0.073 | 0.031 | 146.6 | 0.938 | 0.906 | 0.094 |
| environment_mean_utility | -0.115 | 0.073 | 0.031 | 146.6 | 0.906 | 0.906 | 0.094 |
| value_risk_fallback | -0.118 | 0.076 | 0.031 | 149.6 | 0.875 | 0.875 | 0.094 |
| value_ridge_b0_b1_b2 | -0.121 | 0.079 | 0.031 | 152.6 | 0.844 | 0.844 | 0.094 |
| environment_prompt_bucket | -0.157 | 0.115 | 0.031 | 188.6 | 0.469 | 0.469 | 0.094 |
| always_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 1.000 | 0.062 | 0.062 |
| global_mean_utility | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| prompt_style_rule_b0_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| always_b2 | -0.564 | 0.521 | 0.062 | 626.6 | 1.000 | 0.031 | 0.969 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| environment_mean_utility | 0.082 | 0.016 | 0.219 | 137.0 | 0.969 | 0.969 | 0.031 |
| environment_prompt_bucket | 0.082 | 0.016 | 0.219 | 137.0 | 0.969 | 0.969 | 0.031 |
| prompt_style_rule_b0_b1 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| value_ridge_b0_b1_b2 | 0.016 | 0.082 | 0.219 | 203.0 | 0.438 | 0.438 | 0.062 |
| value_risk_fallback | 0.016 | 0.082 | 0.219 | 203.0 | 0.438 | 0.438 | 0.062 |
| delta_ridge_b0_b1 | 0.016 | 0.082 | 0.219 | 203.0 | 0.312 | 0.312 | 0.031 |
| always_b1 | -0.011 | 0.109 | 0.219 | 230.0 | 1.000 | 0.000 | 0.031 |
| global_mean_utility | -0.011 | 0.109 | 0.219 | 230.0 | 0.000 | 0.000 | 0.031 |
| always_b2 | -0.399 | 0.497 | 0.219 | 617.7 | 1.000 | 0.031 | 0.969 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 1.000 | 0.281 | 0.125 |
| environment_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| environment_prompt_bucket | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| global_mean_utility | 0.082 | 0.135 | 0.281 | 198.8 | 0.281 | 0.281 | 0.125 |
| value_ridge_b0_b1_b2 | 0.076 | 0.141 | 0.250 | 174.2 | 0.469 | 0.469 | 0.156 |
| value_risk_fallback | 0.050 | 0.167 | 0.219 | 168.5 | 0.469 | 0.469 | 0.188 |
| delta_ridge_b0_b1 | 0.022 | 0.195 | 0.188 | 165.1 | 0.469 | 0.438 | 0.219 |
| always_b0 | -0.111 | 0.328 | 0.000 | 110.6 | 1.000 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 |
| always_b2 | -0.299 | 0.516 | 0.281 | 579.8 | 1.000 | 0.125 | 0.875 |
