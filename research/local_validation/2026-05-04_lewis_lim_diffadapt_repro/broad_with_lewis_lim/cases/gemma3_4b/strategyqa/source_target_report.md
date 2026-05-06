# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::gemma3_4b::direct, BENCH::strategyqa::gemma3_4b::short`
- Test environments: `BENCH::strategyqa::gemma3_4b::structured`
- Train counts: `{'BENCH::strategyqa::gemma3_4b::direct': 64, 'BENCH::strategyqa::gemma3_4b::short': 64}`
- Test counts: `{'BENCH::strategyqa::gemma3_4b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| best_route_bo1_b0_b1_b2 | 0.206 | 0.097 | 0.406 | 200.6 | 0.484 | 0.484 | 0.094 | 0.000 |
| group_robust_value_risk_fallback | 0.201 | 0.101 | 0.406 | 205.1 | 0.438 | 0.438 | 0.094 | 0.031 |
| value_risk_fallback | 0.201 | 0.101 | 0.406 | 205.1 | 0.438 | 0.438 | 0.094 | 0.031 |
| value_ridge_b0_b1_b2 | 0.198 | 0.104 | 0.406 | 208.1 | 0.422 | 0.422 | 0.094 | 0.000 |
| always_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 1.000 | 0.406 | 0.094 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.094 | 0.208 | 0.281 | 187.1 | 0.375 | 0.375 | 0.219 | 0.000 |
| always_b0 | -0.114 | 0.416 | 0.000 | 113.6 | 1.000 | 0.500 | 0.500 | 0.000 |
| delta_support_guard_b0_b1 | -0.114 | 0.416 | 0.000 | 113.6 | 0.594 | 0.500 | 0.500 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.114 | 0.416 | 0.000 | 113.6 | 0.594 | 0.500 | 0.500 | 1.000 |
| always_b2 | -0.219 | 0.521 | 0.375 | 593.6 | 1.000 | 0.094 | 0.906 | 0.000 |

## BENCH::strategyqa::gemma3_4b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| best_route_bo1_b0_b1_b2 | 0.206 | 0.097 | 0.406 | 200.6 | 0.484 | 0.484 | 0.094 | 0.000 |
| group_robust_value_risk_fallback | 0.201 | 0.101 | 0.406 | 205.1 | 0.438 | 0.438 | 0.094 | 0.031 |
| value_risk_fallback | 0.201 | 0.101 | 0.406 | 205.1 | 0.438 | 0.438 | 0.094 | 0.031 |
| value_ridge_b0_b1_b2 | 0.198 | 0.104 | 0.406 | 208.1 | 0.422 | 0.422 | 0.094 | 0.000 |
| always_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 1.000 | 0.406 | 0.094 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 | 0.406 | 0.094 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.094 | 0.208 | 0.281 | 187.1 | 0.375 | 0.375 | 0.219 | 0.000 |
| always_b0 | -0.114 | 0.416 | 0.000 | 113.6 | 1.000 | 0.500 | 0.500 | 0.000 |
| delta_support_guard_b0_b1 | -0.114 | 0.416 | 0.000 | 113.6 | 0.594 | 0.500 | 0.500 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.114 | 0.416 | 0.000 | 113.6 | 0.594 | 0.500 | 0.500 | 1.000 |
| always_b2 | -0.219 | 0.521 | 0.375 | 593.6 | 1.000 | 0.094 | 0.906 | 0.000 |
