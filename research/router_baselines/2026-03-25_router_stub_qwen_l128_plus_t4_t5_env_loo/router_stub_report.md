# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.008 | 0.137 | 0.219 | 210.3 | 1.000 | 0.137 | 0.113 |
| prompt_style_rule_b0_b1 | 0.007 | 0.139 | 0.180 | 172.4 | 0.543 | 0.495 | 0.152 |
| value_ridge_b0_b1_b2 | -0.002 | 0.148 | 0.148 | 150.7 | 0.603 | 0.603 | 0.188 |
| value_risk_fallback | -0.010 | 0.156 | 0.135 | 145.2 | 0.633 | 0.633 | 0.201 |
| delta_ridge_b0_b1 | -0.021 | 0.167 | 0.129 | 150.2 | 0.630 | 0.557 | 0.203 |
| always_b0 | -0.035 | 0.181 | 0.091 | 126.6 | 1.000 | 0.759 | 0.241 |
| delta_support_guard_b0_b1 | -0.046 | 0.192 | 0.089 | 134.2 | 0.749 | 0.654 | 0.243 |
| environment_mean_utility | -0.053 | 0.199 | 0.143 | 196.6 | 0.117 | 0.117 | 0.189 |
| environment_prompt_bucket | -0.053 | 0.199 | 0.143 | 196.6 | 0.117 | 0.117 | 0.189 |
| global_mean_utility | -0.053 | 0.199 | 0.143 | 196.6 | 0.117 | 0.117 | 0.189 |
| always_b2 | -0.310 | 0.456 | 0.277 | 587.4 | 1.000 | 0.104 | 0.859 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.202 | 0.090 | 0.305 | 102.6 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.202 | 0.090 | 0.305 | 102.6 | 0.930 | 0.867 | 0.125 |
| always_b1 | 0.174 | 0.118 | 0.328 | 154.0 | 1.000 | 0.062 | 0.102 |
| environment_mean_utility | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| environment_prompt_bucket | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| global_mean_utility | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| value_risk_fallback | 0.172 | 0.120 | 0.305 | 132.5 | 0.383 | 0.383 | 0.125 |
| value_ridge_b0_b1_b2 | 0.168 | 0.124 | 0.305 | 137.0 | 0.297 | 0.297 | 0.125 |
| delta_support_guard_b0_b1 | 0.166 | 0.126 | 0.289 | 122.9 | 0.531 | 0.508 | 0.141 |
| delta_ridge_b0_b1 | 0.161 | 0.131 | 0.297 | 135.7 | 0.344 | 0.336 | 0.133 |
| always_b2 | -0.141 | 0.433 | 0.367 | 508.7 | 1.000 | 0.062 | 0.773 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 1.000 | 0.453 | 0.211 |
| prompt_style_rule_b0_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| delta_ridge_b0_b1 | 0.064 | 0.342 | 0.219 | 155.2 | 0.609 | 0.500 | 0.445 |
| value_ridge_b0_b1_b2 | 0.050 | 0.356 | 0.203 | 153.6 | 0.492 | 0.492 | 0.461 |
| value_risk_fallback | 0.018 | 0.388 | 0.164 | 146.5 | 0.461 | 0.461 | 0.500 |
| always_b2 | 0.016 | 0.389 | 0.602 | 585.2 | 1.000 | 0.211 | 0.758 |
| always_b0 | -0.126 | 0.531 | 0.000 | 126.1 | 1.000 | 0.336 | 0.664 |
| delta_support_guard_b0_b1 | -0.126 | 0.531 | 0.000 | 126.1 | 0.547 | 0.336 | 0.664 |
| environment_mean_utility | -0.126 | 0.531 | 0.000 | 126.1 | 0.336 | 0.336 | 0.664 |
| environment_prompt_bucket | -0.126 | 0.531 | 0.000 | 126.1 | 0.336 | 0.336 | 0.664 |
| global_mean_utility | -0.126 | 0.531 | 0.000 | 126.1 | 0.336 | 0.336 | 0.664 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_ridge_b0_b1_b2 | -0.111 | 0.046 | 0.047 | 157.8 | 0.867 | 0.867 | 0.070 |
| value_risk_fallback | -0.119 | 0.054 | 0.031 | 150.3 | 0.914 | 0.914 | 0.086 |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 |
| delta_ridge_b0_b1 | -0.143 | 0.077 | 0.008 | 150.3 | 0.930 | 0.867 | 0.109 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 |
| environment_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| environment_prompt_bucket | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 |
| delta_support_guard_b0_b1 | 0.071 | 0.045 | 0.219 | 148.0 | 0.711 | 0.703 | 0.031 |
| value_ridge_b0_b1_b2 | 0.046 | 0.070 | 0.219 | 172.8 | 0.508 | 0.508 | 0.055 |
| value_risk_fallback | 0.046 | 0.070 | 0.219 | 172.8 | 0.508 | 0.508 | 0.055 |
| delta_ridge_b0_b1 | 0.031 | 0.084 | 0.227 | 195.4 | 0.180 | 0.180 | 0.023 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 |
| environment_mean_utility | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 |
| environment_prompt_bucket | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 |
| global_mean_utility | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 |
| environment_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 |
| environment_prompt_bucket | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 |
| value_ridge_b0_b1_b2 | -0.055 | 0.248 | 0.070 | 125.0 | 0.586 | 0.586 | 0.344 |
| value_risk_fallback | -0.056 | 0.250 | 0.062 | 118.6 | 0.617 | 0.617 | 0.352 |
| delta_ridge_b0_b1 | -0.098 | 0.292 | 0.016 | 114.0 | 0.789 | 0.594 | 0.398 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 |
| delta_support_guard_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_ridge_b0_b1_b2 | -0.111 | 0.046 | 0.047 | 157.8 | 0.867 | 0.867 | 0.070 |
| value_risk_fallback | -0.119 | 0.054 | 0.031 | 150.3 | 0.914 | 0.914 | 0.086 |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 |
| delta_ridge_b0_b1 | -0.143 | 0.077 | 0.008 | 150.3 | 0.930 | 0.867 | 0.109 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 |
| environment_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| environment_prompt_bucket | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 |
