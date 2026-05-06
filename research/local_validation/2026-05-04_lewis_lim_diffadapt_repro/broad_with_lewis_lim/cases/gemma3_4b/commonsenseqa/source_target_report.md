# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::commonsenseqa::gemma3_4b::direct, BENCH::commonsenseqa::gemma3_4b::short`
- Test environments: `BENCH::commonsenseqa::gemma3_4b::structured`
- Train counts: `{'BENCH::commonsenseqa::gemma3_4b::direct': 64, 'BENCH::commonsenseqa::gemma3_4b::short': 64}`
- Test counts: `{'BENCH::commonsenseqa::gemma3_4b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.137 | 0.022 | 0.000 | 136.8 | 1.000 | 0.969 | 0.031 | 0.000 |
| delta_support_guard_b0_b1 | -0.137 | 0.022 | 0.000 | 136.8 | 0.984 | 0.969 | 0.031 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.137 | 0.022 | 0.000 | 136.8 | 0.984 | 0.969 | 0.031 | 1.000 |
| always_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 1.000 | 0.016 | 0.016 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| delta_ridge_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| delta_threshold_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| group_robust_value_risk_fallback | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| prompt_style_rule_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| value_ridge_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| value_risk_fallback | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| always_b2 | -0.601 | 0.487 | 0.016 | 616.8 | 1.000 | 0.016 | 0.984 | 0.000 |

## BENCH::commonsenseqa::gemma3_4b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.137 | 0.022 | 0.000 | 136.8 | 1.000 | 0.969 | 0.031 | 0.000 |
| delta_support_guard_b0_b1 | -0.137 | 0.022 | 0.000 | 136.8 | 0.984 | 0.969 | 0.031 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.137 | 0.022 | 0.000 | 136.8 | 0.984 | 0.969 | 0.031 | 1.000 |
| always_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 1.000 | 0.016 | 0.016 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| delta_ridge_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| delta_threshold_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| group_robust_value_risk_fallback | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| prompt_style_rule_b0_b1 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| value_ridge_b0_b1_b2 | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| value_risk_fallback | -0.217 | 0.103 | 0.016 | 232.8 | 0.016 | 0.016 | 0.016 | 0.000 |
| always_b2 | -0.601 | 0.487 | 0.016 | 616.8 | 1.000 | 0.016 | 0.984 | 0.000 |
