# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::math500::qwen25_7b::direct, BENCH::math500::qwen25_7b::short`
- Test environments: `BENCH::math500::qwen25_7b::structured`
- Train counts: `{'BENCH::math500::qwen25_7b::direct': 32, 'BENCH::math500::qwen25_7b::short': 32}`
- Test counts: `{'BENCH::math500::qwen25_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.139 | 0.044 | 0.031 | 170.7 | 1.000 | 0.938 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.139 | 0.044 | 0.031 | 170.7 | 0.938 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 1.000 |
| delta_threshold_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.139 | 0.044 | 0.031 | 170.7 | 0.938 | 0.938 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 1.000 |
| group_robust_value_risk_fallback | -0.142 | 0.048 | 0.031 | 173.7 | 0.906 | 0.906 | 0.062 | 0.000 |
| value_ridge_b0_b1_b2 | -0.142 | 0.048 | 0.031 | 173.7 | 0.906 | 0.906 | 0.062 | 0.000 |
| value_risk_fallback | -0.142 | 0.048 | 0.031 | 173.7 | 0.906 | 0.906 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.151 | 0.057 | 0.031 | 182.7 | 0.844 | 0.812 | 0.062 | 0.000 |
| always_b1 | -0.204 | 0.109 | 0.062 | 266.7 | 1.000 | 0.031 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.204 | 0.109 | 0.062 | 266.7 | 0.031 | 0.031 | 0.031 | 0.000 |
| always_b2 | -0.557 | 0.462 | 0.094 | 650.7 | 1.000 | 0.031 | 0.969 | 0.000 |

## BENCH::math500::qwen25_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.139 | 0.044 | 0.031 | 170.7 | 1.000 | 0.938 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.139 | 0.044 | 0.031 | 170.7 | 0.938 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 1.000 |
| delta_threshold_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.139 | 0.044 | 0.031 | 170.7 | 0.938 | 0.938 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.139 | 0.044 | 0.031 | 170.7 | 0.969 | 0.938 | 0.062 | 1.000 |
| group_robust_value_risk_fallback | -0.142 | 0.048 | 0.031 | 173.7 | 0.906 | 0.906 | 0.062 | 0.000 |
| value_ridge_b0_b1_b2 | -0.142 | 0.048 | 0.031 | 173.7 | 0.906 | 0.906 | 0.062 | 0.000 |
| value_risk_fallback | -0.142 | 0.048 | 0.031 | 173.7 | 0.906 | 0.906 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.151 | 0.057 | 0.031 | 182.7 | 0.844 | 0.812 | 0.062 | 0.000 |
| always_b1 | -0.204 | 0.109 | 0.062 | 266.7 | 1.000 | 0.031 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.204 | 0.109 | 0.062 | 266.7 | 0.031 | 0.031 | 0.031 | 0.000 |
| always_b2 | -0.557 | 0.462 | 0.094 | 650.7 | 1.000 | 0.031 | 0.969 | 0.000 |
