# Router Stub Baseline Report

> Note: environment_* policies use environment identity and are optimistic context baselines, not deployable prompt-only routers.
> Note: This report uses refreshed vote-based pilot labels generated after the new B2 selector.

## Overall

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.050 | 0.139 | 0.253 | 203.6 | 1.000 | 0.155 | 0.122 |
| prompt_style_rule_b0_b1 | 0.048 | 0.140 | 0.206 | 158.1 | 0.642 | 0.584 | 0.169 |
| value_ridge_b0_b1_b2 | -0.012 | 0.200 | 0.153 | 164.7 | 0.373 | 0.373 | 0.228 |
| delta_ridge_b0_b1 | -0.013 | 0.201 | 0.155 | 167.7 | 0.395 | 0.325 | 0.220 |
| always_b0 | -0.014 | 0.203 | 0.108 | 122.2 | 1.000 | 0.733 | 0.267 |
| environment_mean_utility | -0.025 | 0.213 | 0.163 | 187.1 | 0.131 | 0.131 | 0.212 |
| environment_prompt_bucket | -0.025 | 0.213 | 0.163 | 187.1 | 0.131 | 0.131 | 0.212 |
| global_mean_utility | -0.025 | 0.213 | 0.163 | 187.1 | 0.131 | 0.131 | 0.212 |
| value_risk_fallback | -0.027 | 0.216 | 0.133 | 160.3 | 0.380 | 0.380 | 0.247 |
| delta_support_guard_b0_b1 | -0.032 | 0.220 | 0.114 | 145.7 | 0.572 | 0.478 | 0.261 |
| always_b2 | -0.262 | 0.450 | 0.317 | 579.2 | 1.000 | 0.113 | 0.844 |

## S1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | 0.202 | 0.090 | 0.305 | 102.6 | 1.000 | 0.875 | 0.125 |
| prompt_style_rule_b0_b1 | 0.202 | 0.090 | 0.305 | 102.6 | 0.930 | 0.867 | 0.125 |
| always_b1 | 0.174 | 0.118 | 0.328 | 154.0 | 1.000 | 0.062 | 0.102 |
| environment_mean_utility | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| environment_prompt_bucket | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| global_mean_utility | 0.174 | 0.118 | 0.328 | 154.0 | 0.062 | 0.062 | 0.102 |
| value_risk_fallback | 0.169 | 0.123 | 0.305 | 135.5 | 0.344 | 0.344 | 0.125 |
| value_ridge_b0_b1_b2 | 0.168 | 0.124 | 0.305 | 137.0 | 0.289 | 0.289 | 0.125 |
| delta_support_guard_b0_b1 | 0.165 | 0.127 | 0.289 | 124.0 | 0.492 | 0.469 | 0.141 |
| delta_ridge_b0_b1 | 0.161 | 0.131 | 0.297 | 136.2 | 0.336 | 0.328 | 0.133 |
| always_b2 | -0.141 | 0.433 | 0.367 | 508.7 | 1.000 | 0.062 | 0.773 |

## S2

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 1.000 | 0.453 | 0.211 |
| prompt_style_rule_b0_b1 | 0.245 | 0.161 | 0.453 | 208.6 | 0.453 | 0.453 | 0.211 |
| delta_ridge_b0_b1 | 0.046 | 0.359 | 0.195 | 149.2 | 0.633 | 0.492 | 0.469 |
| always_b2 | 0.016 | 0.389 | 0.602 | 585.2 | 1.000 | 0.211 | 0.758 |
| value_ridge_b0_b1_b2 | -0.010 | 0.416 | 0.133 | 143.1 | 0.445 | 0.445 | 0.531 |
| value_risk_fallback | -0.092 | 0.498 | 0.039 | 131.5 | 0.367 | 0.367 | 0.625 |
| always_b0 | -0.126 | 0.531 | 0.000 | 126.1 | 1.000 | 0.336 | 0.664 |
| delta_support_guard_b0_b1 | -0.126 | 0.531 | 0.000 | 126.1 | 0.547 | 0.336 | 0.664 |
| environment_mean_utility | -0.126 | 0.531 | 0.000 | 126.1 | 0.336 | 0.336 | 0.664 |
| environment_prompt_bucket | -0.126 | 0.531 | 0.000 | 126.1 | 0.336 | 0.336 | 0.664 |
| global_mean_utility | -0.126 | 0.531 | 0.000 | 126.1 | 0.336 | 0.336 | 0.664 |

## T1

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 |
| delta_support_guard_b0_b1 | -0.153 | 0.087 | 0.055 | 207.3 | 0.430 | 0.406 | 0.062 |
| value_ridge_b0_b1_b2 | -0.196 | 0.131 | 0.047 | 243.3 | 0.055 | 0.055 | 0.070 |
| value_risk_fallback | -0.196 | 0.131 | 0.047 | 243.3 | 0.055 | 0.055 | 0.070 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 |
| delta_ridge_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 |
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
| delta_support_guard_b0_b1 | 0.059 | 0.056 | 0.219 | 159.3 | 0.594 | 0.586 | 0.031 |
| value_risk_fallback | 0.047 | 0.069 | 0.219 | 172.0 | 0.516 | 0.516 | 0.055 |
| value_ridge_b0_b1_b2 | 0.040 | 0.076 | 0.219 | 178.8 | 0.477 | 0.477 | 0.062 |
| delta_ridge_b0_b1 | 0.030 | 0.086 | 0.227 | 196.9 | 0.164 | 0.164 | 0.023 |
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
| value_ridge_b0_b1_b2 | -0.059 | 0.252 | 0.062 | 121.5 | 0.602 | 0.602 | 0.352 |
| value_risk_fallback | -0.064 | 0.258 | 0.055 | 119.2 | 0.617 | 0.617 | 0.359 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 |
| delta_ridge_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 |
| delta_support_guard_b0_b1 | -0.104 | 0.298 | 0.008 | 112.1 | 0.797 | 0.594 | 0.406 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 |
