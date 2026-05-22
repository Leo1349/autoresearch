# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.047 | 0.099 | 0.207 | 159.9 | 0.652 | 0.652 | 0.125 |
| environment_mean_utility | 0.046 | 0.100 | 0.201 | 155.0 | 0.714 | 0.714 | 0.132 |
| value_risk_fallback | 0.037 | 0.109 | 0.195 | 158.6 | 0.622 | 0.622 | 0.137 |
| value_ridge_b0_b1_b2 | 0.036 | 0.110 | 0.201 | 165.0 | 0.562 | 0.562 | 0.132 |
| delta_ridge_b0_b1 | 0.029 | 0.117 | 0.191 | 162.8 | 0.605 | 0.572 | 0.141 |
| delta_support_guard_b0_b1 | 0.010 | 0.136 | 0.160 | 150.6 | 0.689 | 0.633 | 0.172 |
| always_b1 | 0.008 | 0.137 | 0.219 | 210.3 | 1.000 | 0.137 | 0.113 |
| global_mean_utility | 0.008 | 0.137 | 0.219 | 210.3 | 0.137 | 0.137 | 0.113 |
| prompt_style_rule_b0_b1 | 0.007 | 0.139 | 0.180 | 172.4 | 0.543 | 0.495 | 0.152 |
| always_b0 | -0.035 | 0.181 | 0.091 | 126.6 | 1.000 | 0.759 | 0.241 |
| always_b2 | -0.310 | 0.456 | 0.277 | 587.4 | 1.000 | 0.104 | 0.859 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.212 | 0.080 | 0.344 | 132.2 | 0.508 | 0.508 | 0.086 |
| always_b0 | 0.202 | 0.090 | 0.305 | 102.6 | 1.000 | 0.875 | 0.125 |
| environment_mean_utility | 0.202 | 0.090 | 0.305 | 102.6 | 0.875 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.202 | 0.090 | 0.305 | 102.6 | 0.930 | 0.867 | 0.125 |
| always_b1 | 0.174 | 0.118 | 0.328 | 154.0 | 1.000 | 0.062 | 0.102 |
| global_mean_utility | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| value_risk_fallback | 0.170 | 0.122 | 0.297 | 127.4 | 0.445 | 0.445 | 0.133 |
| delta_support_guard_b0_b1 | 0.168 | 0.124 | 0.297 | 128.8 | 0.461 | 0.438 | 0.133 |
| delta_ridge_b0_b1 | 0.164 | 0.128 | 0.297 | 132.7 | 0.398 | 0.391 | 0.133 |
| value_ridge_b0_b1_b2 | 0.164 | 0.128 | 0.297 | 133.3 | 0.352 | 0.352 | 0.133 |
| always_b2 | -0.141 | 0.433 | 0.367 | 508.7 | 1.000 | 0.062 | 0.773 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 1.000 | 0.453 | 0.211 |
| delta_ridge_b0_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| environment_mean_utility | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| environment_prompt_bucket | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| global_mean_utility | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| prompt_style_rule_b0_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| value_ridge_b0_b1_b2 | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| value_risk_fallback | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| delta_support_guard_b0_b1 | 0.109 | 0.296 | 0.281 | 172.1 | 0.539 | 0.461 | 0.383 |
| always_b2 | 0.016 | 0.389 | 0.602 | 585.2 | 1.000 | 0.211 | 0.758 |
| always_b0 | -0.126 | 0.531 | 0.000 | 126.1 | 1.000 | 0.336 | 0.664 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_risk_fallback | -0.128 | 0.062 | 0.023 | 151.1 | 0.891 | 0.891 | 0.094 |
| value_ridge_b0_b1_b2 | -0.129 | 0.063 | 0.031 | 160.1 | 0.812 | 0.812 | 0.086 |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 |
| environment_mean_utility | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 |
| environment_prompt_bucket | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 |
| delta_support_guard_b0_b1 | -0.144 | 0.079 | 0.008 | 151.8 | 0.914 | 0.852 | 0.109 |
| delta_ridge_b0_b1 | -0.148 | 0.082 | 0.008 | 155.6 | 0.875 | 0.820 | 0.109 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 |

## T2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 1.000 | 0.969 | 0.031 |
| environment_mean_utility | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 | 0.969 | 0.031 |
| environment_prompt_bucket | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 | 0.969 | 0.031 |
| prompt_style_rule_b0_b1 | 0.096 | 0.019 | 0.219 | 122.5 | 0.992 | 0.969 | 0.031 |
| delta_support_guard_b0_b1 | 0.077 | 0.038 | 0.219 | 141.3 | 0.766 | 0.758 | 0.031 |
| delta_ridge_b0_b1 | 0.066 | 0.050 | 0.227 | 160.9 | 0.539 | 0.539 | 0.023 |
| value_risk_fallback | 0.062 | 0.054 | 0.219 | 157.0 | 0.578 | 0.578 | 0.031 |
| value_ridge_b0_b1_b2 | 0.057 | 0.058 | 0.219 | 161.5 | 0.523 | 0.523 | 0.031 |
| always_b1 | 0.015 | 0.100 | 0.227 | 211.2 | 1.000 | 0.008 | 0.023 |
| global_mean_utility | 0.015 | 0.100 | 0.227 | 211.2 | 0.008 | 0.008 | 0.023 |
| always_b2 | -0.382 | 0.497 | 0.211 | 592.8 | 1.000 | 0.023 | 0.953 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 |
| environment_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 |
| environment_prompt_bucket | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 |
| value_ridge_b0_b1_b2 | 0.005 | 0.188 | 0.172 | 166.4 | 0.422 | 0.422 | 0.242 |
| value_risk_fallback | -0.001 | 0.194 | 0.156 | 156.8 | 0.477 | 0.477 | 0.258 |
| delta_ridge_b0_b1 | -0.007 | 0.201 | 0.156 | 163.6 | 0.492 | 0.406 | 0.258 |
| delta_support_guard_b0_b1 | -0.009 | 0.203 | 0.148 | 157.6 | 0.539 | 0.438 | 0.266 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_risk_fallback | -0.128 | 0.062 | 0.023 | 151.1 | 0.891 | 0.891 | 0.094 |
| value_ridge_b0_b1_b2 | -0.129 | 0.063 | 0.031 | 160.1 | 0.812 | 0.812 | 0.086 |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 |
| environment_mean_utility | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 |
| environment_prompt_bucket | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 |
| delta_support_guard_b0_b1 | -0.144 | 0.079 | 0.008 | 151.8 | 0.914 | 0.852 | 0.109 |
| delta_ridge_b0_b1 | -0.148 | 0.082 | 0.008 | 155.6 | 0.875 | 0.820 | 0.109 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 |
