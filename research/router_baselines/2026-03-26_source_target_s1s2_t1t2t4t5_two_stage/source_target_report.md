# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.
> Note: Input labels use vote-based pilot labels generated after the new B2 selector.

## Protocol

- Train environments: `S1, S2`
- Test environments: `T1, T2, T4, T5`
- Train counts: `{'S1': 8, 'S2': 8}`
- Test counts: `{'T4': 128, 'T5': 128}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.075 | 0.139 | 0.125 | 200.4 | 0.340 | 0.312 | 0.141 | 0.156 |
| always_b1 | -0.093 | 0.157 | 0.129 | 222.1 | 1.000 | 0.125 | 0.137 | 0.000 |
| global_mean_utility | -0.093 | 0.157 | 0.129 | 222.1 | 0.125 | 0.125 | 0.137 | 0.000 |
| delta_support_guard_b0_b1 | -0.119 | 0.184 | 0.012 | 131.2 | 0.871 | 0.738 | 0.254 | 0.504 |
| always_b0 | -0.122 | 0.186 | 0.008 | 130.1 | 1.000 | 0.742 | 0.258 | 0.000 |
| delta_ridge_b0_b1 | -0.141 | 0.205 | 0.047 | 188.0 | 0.355 | 0.273 | 0.219 | 0.000 |
| delta_threshold_b0_b1 | -0.148 | 0.212 | 0.031 | 179.2 | 0.418 | 0.316 | 0.234 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.148 | 0.212 | 0.031 | 179.2 | 0.418 | 0.316 | 0.234 | 0.000 |
| group_robust_value_risk_fallback | -0.148 | 0.212 | 0.039 | 187.1 | 0.605 | 0.605 | 0.305 | 0.172 |
| prompt_style_rule_b0_b1 | -0.151 | 0.215 | 0.027 | 178.4 | 0.418 | 0.316 | 0.238 | 0.000 |
| value_risk_fallback | -0.176 | 0.241 | 0.047 | 223.4 | 0.516 | 0.516 | 0.359 | 0.059 |
| value_ridge_b0_b1_b2 | -0.190 | 0.254 | 0.051 | 240.9 | 0.477 | 0.477 | 0.383 | 0.000 |
| always_b2 | -0.402 | 0.466 | 0.203 | 604.8 | 1.000 | 0.133 | 0.867 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 1.000 | 0.203 | 0.203 | 0.000 |
| global_mean_utility | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 | 0.203 | 0.203 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.009 | 0.185 | 0.195 | 186.8 | 0.320 | 0.289 | 0.219 | 0.031 |
| value_risk_fallback | -0.080 | 0.274 | 0.055 | 135.1 | 0.492 | 0.492 | 0.359 | 0.039 |
| group_robust_value_risk_fallback | -0.083 | 0.276 | 0.047 | 129.4 | 0.523 | 0.523 | 0.367 | 0.102 |
| value_ridge_b0_b1_b2 | -0.084 | 0.278 | 0.055 | 138.8 | 0.477 | 0.477 | 0.359 | 0.000 |
| delta_ridge_b0_b1 | -0.085 | 0.279 | 0.047 | 131.9 | 0.664 | 0.500 | 0.367 | 0.000 |
| delta_support_guard_b0_b1 | -0.099 | 0.292 | 0.016 | 114.3 | 0.789 | 0.586 | 0.398 | 0.008 |
| delta_threshold_b0_b1 | -0.099 | 0.293 | 0.016 | 115.1 | 0.781 | 0.578 | 0.398 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.099 | 0.293 | 0.016 | 115.1 | 0.781 | 0.578 | 0.398 | 0.000 |
| always_b0 | -0.104 | 0.298 | 0.008 | 112.1 | 1.000 | 0.594 | 0.406 | 0.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.298 | 0.008 | 112.8 | 0.789 | 0.586 | 0.406 | 0.000 |
| always_b2 | -0.253 | 0.447 | 0.328 | 581.5 | 1.000 | 0.203 | 0.797 | 0.000 |

## T5

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 1.000 | 0.891 | 0.109 | 0.000 |
| delta_support_guard_b0_b1 | -0.140 | 0.075 | 0.008 | 148.1 | 0.953 | 0.891 | 0.109 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.159 | 0.094 | 0.055 | 214.1 | 0.359 | 0.336 | 0.062 | 0.281 |
| delta_threshold_b0_b1 | -0.196 | 0.131 | 0.047 | 243.3 | 0.055 | 0.055 | 0.070 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.196 | 0.131 | 0.047 | 243.3 | 0.055 | 0.055 | 0.070 | 0.000 |
| always_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 1.000 | 0.047 | 0.070 | 0.000 |
| delta_ridge_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| global_mean_utility | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| prompt_style_rule_b0_b1 | -0.197 | 0.132 | 0.047 | 244.1 | 0.047 | 0.047 | 0.070 | 0.000 |
| group_robust_value_risk_fallback | -0.214 | 0.148 | 0.031 | 244.8 | 0.688 | 0.688 | 0.242 | 0.242 |
| value_risk_fallback | -0.273 | 0.207 | 0.039 | 311.6 | 0.539 | 0.539 | 0.359 | 0.078 |
| value_ridge_b0_b1_b2 | -0.296 | 0.231 | 0.047 | 343.1 | 0.477 | 0.477 | 0.406 | 0.000 |
| always_b2 | -0.550 | 0.485 | 0.078 | 628.1 | 1.000 | 0.062 | 0.938 | 0.000 |
