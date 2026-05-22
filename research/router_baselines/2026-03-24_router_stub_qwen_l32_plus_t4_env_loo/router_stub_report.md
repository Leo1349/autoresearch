# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.012 | 0.141 | 0.219 | 206.8 | 1.000 | 0.131 | 0.119 |
| prompt_style_rule_b0_b1 | 0.009 | 0.145 | 0.169 | 160.2 | 0.619 | 0.575 | 0.169 |
| always_b0 | -0.024 | 0.177 | 0.100 | 123.7 | 1.000 | 0.762 | 0.237 |
| value_ridge_b0_b1_b2 | -0.045 | 0.198 | 0.119 | 163.3 | 0.375 | 0.375 | 0.219 |
| delta_ridge_b0_b1 | -0.052 | 0.205 | 0.119 | 170.6 | 0.344 | 0.294 | 0.219 |
| value_risk_fallback | -0.055 | 0.208 | 0.106 | 161.0 | 0.362 | 0.362 | 0.231 |
| environment_mean_utility | -0.072 | 0.225 | 0.100 | 171.8 | 0.212 | 0.212 | 0.237 |
| environment_prompt_bucket | -0.072 | 0.225 | 0.100 | 171.8 | 0.212 | 0.212 | 0.237 |
| global_mean_utility | -0.072 | 0.225 | 0.100 | 171.8 | 0.212 | 0.212 | 0.237 |
| always_b2 | -0.297 | 0.451 | 0.281 | 578.7 | 1.000 | 0.106 | 0.838 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| prompt_style_rule_b0_b1 | 0.150 | 0.032 | 0.250 | 99.5 | 1.000 | 0.938 | 0.062 |
| delta_ridge_b0_b1 | 0.083 | 0.100 | 0.219 | 136.2 | 0.188 | 0.156 | 0.094 |
| value_ridge_b0_b1_b2 | 0.080 | 0.103 | 0.219 | 139.2 | 0.156 | 0.156 | 0.094 |
| value_risk_fallback | 0.080 | 0.103 | 0.219 | 139.2 | 0.156 | 0.156 | 0.094 |
| always_b1 | 0.068 | 0.115 | 0.219 | 151.2 | 1.000 | 0.000 | 0.094 |
| environment_mean_utility | 0.068 | 0.115 | 0.219 | 151.2 | 0.000 | 0.000 | 0.094 |
| environment_prompt_bucket | 0.068 | 0.115 | 0.219 | 151.2 | 0.000 | 0.000 | 0.094 |
| global_mean_utility | 0.068 | 0.115 | 0.219 | 151.2 | 0.000 | 0.000 | 0.094 |
| always_b2 | -0.168 | 0.350 | 0.312 | 480.2 | 1.000 | 0.062 | 0.688 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 1.000 | 0.312 | 0.281 |
| prompt_style_rule_b0_b1 | 0.101 | 0.210 | 0.312 | 211.3 | 0.312 | 0.312 | 0.281 |
| value_ridge_b0_b1_b2 | -0.052 | 0.363 | 0.094 | 145.3 | 0.500 | 0.500 | 0.500 |
| delta_ridge_b0_b1 | -0.058 | 0.369 | 0.094 | 151.4 | 0.531 | 0.438 | 0.500 |
| always_b2 | -0.058 | 0.369 | 0.531 | 589.1 | 1.000 | 0.281 | 0.688 |
| value_risk_fallback | -0.102 | 0.414 | 0.031 | 133.7 | 0.438 | 0.438 | 0.562 |
| always_b0 | -0.125 | 0.436 | 0.000 | 124.6 | 1.000 | 0.406 | 0.594 |
| environment_mean_utility | -0.125 | 0.436 | 0.000 | 124.6 | 0.406 | 0.406 | 0.594 |
| environment_prompt_bucket | -0.125 | 0.436 | 0.000 | 124.6 | 0.406 | 0.406 | 0.594 |
| global_mean_utility | -0.125 | 0.436 | 0.000 | 124.6 | 0.406 | 0.406 | 0.594 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.115 | 0.073 | 0.031 | 146.6 | 1.000 | 0.906 | 0.094 |
| always_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 1.000 | 0.062 | 0.062 |
| delta_ridge_b0_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| environment_mean_utility | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| environment_prompt_bucket | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| global_mean_utility | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| prompt_style_rule_b0_b1 | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| value_ridge_b0_b1_b2 | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| value_risk_fallback | -0.180 | 0.137 | 0.062 | 242.6 | 0.062 | 0.062 | 0.062 |
| always_b2 | -0.564 | 0.521 | 0.062 | 626.6 | 1.000 | 0.031 | 0.969 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| prompt_style_rule_b0_b1 | 0.082 | 0.016 | 0.219 | 137.0 | 1.000 | 0.969 | 0.031 |
| value_ridge_b0_b1_b2 | 0.040 | 0.058 | 0.219 | 179.0 | 0.562 | 0.562 | 0.031 |
| value_risk_fallback | 0.040 | 0.058 | 0.219 | 179.0 | 0.562 | 0.562 | 0.031 |
| delta_ridge_b0_b1 | 0.007 | 0.091 | 0.219 | 212.0 | 0.219 | 0.219 | 0.031 |
| always_b1 | -0.011 | 0.109 | 0.219 | 230.0 | 1.000 | 0.000 | 0.031 |
| environment_mean_utility | -0.011 | 0.109 | 0.219 | 230.0 | 0.000 | 0.000 | 0.031 |
| environment_prompt_bucket | -0.011 | 0.109 | 0.219 | 230.0 | 0.000 | 0.000 | 0.031 |
| global_mean_utility | -0.011 | 0.109 | 0.219 | 230.0 | 0.000 | 0.000 | 0.031 |
| always_b2 | -0.399 | 0.497 | 0.219 | 617.7 | 1.000 | 0.031 | 0.969 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.082 | 0.135 | 0.281 | 198.8 | 1.000 | 0.281 | 0.125 |
| always_b0 | -0.111 | 0.328 | 0.000 | 110.6 | 1.000 | 0.594 | 0.406 |
| delta_ridge_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 |
| environment_mean_utility | -0.111 | 0.328 | 0.000 | 110.6 | 0.594 | 0.594 | 0.406 |
| environment_prompt_bucket | -0.111 | 0.328 | 0.000 | 110.6 | 0.594 | 0.594 | 0.406 |
| global_mean_utility | -0.111 | 0.328 | 0.000 | 110.6 | 0.594 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.111 | 0.328 | 0.000 | 110.6 | 0.719 | 0.594 | 0.406 |
| value_ridge_b0_b1_b2 | -0.111 | 0.328 | 0.000 | 110.6 | 0.594 | 0.594 | 0.406 |
| value_risk_fallback | -0.111 | 0.328 | 0.000 | 110.6 | 0.594 | 0.594 | 0.406 |
| always_b2 | -0.299 | 0.516 | 0.281 | 579.8 | 1.000 | 0.125 | 0.875 |
