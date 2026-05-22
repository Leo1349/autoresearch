# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `S1`
- Test environments: `T4`
- Train counts: `{'S1': 256}`
- Test counts: `{'T4': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_threshold_b0_b1 | -0.046 | 0.235 | 0.121 | 167.0 | 0.410 | 0.316 | 0.285 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.046 | 0.235 | 0.121 | 167.0 | 0.410 | 0.316 | 0.285 | 0.000 |
| delta_ridge_b0_b1 | -0.086 | 0.275 | 0.051 | 136.5 | 0.613 | 0.457 | 0.355 | 0.000 |
| value_ridge_b0_b1_b2 | -0.087 | 0.276 | 0.055 | 141.3 | 0.422 | 0.422 | 0.352 | 0.000 |
| group_robust_value_risk_fallback | -0.096 | 0.285 | 0.035 | 131.1 | 0.477 | 0.477 | 0.371 | 0.113 |
| value_risk_fallback | -0.096 | 0.285 | 0.035 | 131.1 | 0.477 | 0.477 | 0.371 | 0.113 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.294 | 0.008 | 112.6 | 0.793 | 0.602 | 0.398 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.105 | 0.294 | 0.008 | 112.6 | 0.793 | 0.602 | 0.398 | 1.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |

## T4

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 1.000 | 0.207 | 0.191 | 0.000 |
| delta_threshold_b0_b1 | -0.046 | 0.235 | 0.121 | 167.0 | 0.410 | 0.316 | 0.285 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.046 | 0.235 | 0.121 | 167.0 | 0.410 | 0.316 | 0.285 | 0.000 |
| delta_ridge_b0_b1 | -0.086 | 0.275 | 0.051 | 136.5 | 0.613 | 0.457 | 0.355 | 0.000 |
| value_ridge_b0_b1_b2 | -0.087 | 0.276 | 0.055 | 141.3 | 0.422 | 0.422 | 0.352 | 0.000 |
| group_robust_value_risk_fallback | -0.096 | 0.285 | 0.035 | 131.1 | 0.477 | 0.477 | 0.371 | 0.113 |
| value_risk_fallback | -0.096 | 0.285 | 0.035 | 131.1 | 0.477 | 0.477 | 0.371 | 0.113 |
| always_b0 | -0.105 | 0.294 | 0.008 | 112.6 | 1.000 | 0.602 | 0.398 | 0.000 |
| delta_support_guard_b0_b1 | -0.105 | 0.294 | 0.008 | 112.6 | 0.793 | 0.602 | 0.398 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.105 | 0.294 | 0.008 | 112.6 | 0.793 | 0.602 | 0.398 | 1.000 |
| prompt_style_rule_b0_b1 | -0.105 | 0.294 | 0.008 | 113.0 | 0.789 | 0.598 | 0.398 | 0.000 |
| always_b2 | -0.241 | 0.430 | 0.344 | 584.8 | 1.000 | 0.191 | 0.805 | 0.000 |
