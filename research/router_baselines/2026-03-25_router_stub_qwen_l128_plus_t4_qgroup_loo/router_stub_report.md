# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.085 | 0.104 | 0.247 | 162.3 | 0.605 | 0.605 | 0.128 |
| environment_mean_utility | 0.083 | 0.105 | 0.239 | 156.3 | 0.678 | 0.678 | 0.136 |
| value_ridge_b0_b1_b2 | 0.070 | 0.118 | 0.236 | 166.1 | 0.512 | 0.512 | 0.139 |
| value_risk_fallback | 0.067 | 0.121 | 0.228 | 161.1 | 0.559 | 0.559 | 0.147 |
| delta_ridge_b0_b1 | 0.064 | 0.124 | 0.227 | 162.8 | 0.564 | 0.530 | 0.148 |
| always_b1 | 0.050 | 0.139 | 0.253 | 203.6 | 1.000 | 0.155 | 0.122 |
| global_mean_utility | 0.050 | 0.139 | 0.253 | 203.6 | 0.155 | 0.155 | 0.122 |
| delta_support_guard_b0_b1 | 0.049 | 0.139 | 0.198 | 149.3 | 0.664 | 0.611 | 0.177 |
| prompt_style_rule_b0_b1 | 0.048 | 0.140 | 0.206 | 158.1 | 0.642 | 0.584 | 0.169 |
| always_b0 | -0.014 | 0.203 | 0.108 | 122.2 | 1.000 | 0.733 | 0.267 |
| always_b2 | -0.262 | 0.450 | 0.317 | 579.2 | 1.000 | 0.113 | 0.844 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| environment_prompt_bucket | 0.212 | 0.080 | 0.344 | 132.2 | 0.508 | 0.508 | 0.086 |
| always_b0 | 0.202 | 0.090 | 0.305 | 102.6 | 1.000 | 0.875 | 0.125 |
| environment_mean_utility | 0.202 | 0.090 | 0.305 | 102.6 | 0.875 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.202 | 0.090 | 0.305 | 102.6 | 0.930 | 0.867 | 0.125 |
| always_b1 | 0.174 | 0.118 | 0.328 | 154.0 | 1.000 | 0.062 | 0.102 |
| global_mean_utility | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| value_ridge_b0_b1_b2 | 0.170 | 0.122 | 0.305 | 134.8 | 0.344 | 0.344 | 0.125 |
| value_risk_fallback | 0.167 | 0.125 | 0.297 | 130.4 | 0.406 | 0.406 | 0.133 |
| delta_ridge_b0_b1 | 0.163 | 0.129 | 0.297 | 134.2 | 0.383 | 0.367 | 0.133 |
| delta_support_guard_b0_b1 | 0.162 | 0.130 | 0.289 | 127.0 | 0.445 | 0.422 | 0.141 |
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
| delta_support_guard_b0_b1 | 0.142 | 0.264 | 0.320 | 178.7 | 0.531 | 0.477 | 0.344 |
| always_b2 | 0.016 | 0.389 | 0.602 | 585.2 | 1.000 | 0.211 | 0.758 |
| always_b0 | -0.126 | 0.531 | 0.000 | 126.1 | 1.000 | 0.336 | 0.664 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| value_ridge_b0_b1_b2 | -0.127 | 0.062 | 0.031 | 158.6 | 0.828 | 0.828 | 0.086 |
| value_risk_fallback | -0.135 | 0.069 | 0.016 | 150.3 | 0.883 | 0.883 | 0.102 |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 |
| environment_mean_utility | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 |
| environment_prompt_bucket | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 | 0.891 | 0.109 |
| delta_ridge_b0_b1 | -0.143 | 0.077 | 0.008 | 150.3 | 0.930 | 0.867 | 0.109 |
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
| delta_support_guard_b0_b1 | 0.083 | 0.033 | 0.219 | 136.0 | 0.820 | 0.812 | 0.031 |
| value_risk_fallback | 0.064 | 0.052 | 0.219 | 154.8 | 0.609 | 0.609 | 0.031 |
| delta_ridge_b0_b1 | 0.063 | 0.052 | 0.219 | 155.7 | 0.578 | 0.578 | 0.031 |
| value_ridge_b0_b1_b2 | 0.059 | 0.057 | 0.219 | 160.0 | 0.539 | 0.539 | 0.031 |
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
| value_ridge_b0_b1_b2 | 0.003 | 0.190 | 0.172 | 168.7 | 0.398 | 0.398 | 0.242 |
| delta_support_guard_b0_b1 | -0.000 | 0.194 | 0.156 | 156.6 | 0.570 | 0.453 | 0.258 |
| value_risk_fallback | -0.005 | 0.199 | 0.156 | 161.3 | 0.445 | 0.445 | 0.258 |
| delta_ridge_b0_b1 | -0.009 | 0.202 | 0.156 | 165.1 | 0.477 | 0.383 | 0.258 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 |
