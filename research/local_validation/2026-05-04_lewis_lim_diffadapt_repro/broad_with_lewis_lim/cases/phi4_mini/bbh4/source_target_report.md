# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::bbh4::phi4_mini::direct, BENCH::bbh4::phi4_mini::short`
- Test environments: `BENCH::bbh4::phi4_mini::structured`
- Train counts: `{'BENCH::bbh4::phi4_mini::direct': 64, 'BENCH::bbh4::phi4_mini::short': 64}`
- Test counts: `{'BENCH::bbh4::phi4_mini::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.086 | 0.122 | 0.281 | 195.1 | 1.000 | 0.250 | 0.125 | 0.000 |
| prompt_style_rule_b0_b1 | 0.086 | 0.122 | 0.281 | 195.1 | 0.250 | 0.250 | 0.125 | 0.000 |
| value_ridge_b0_b1_b2 | -0.091 | 0.299 | 0.062 | 153.6 | 0.438 | 0.438 | 0.344 | 0.000 |
| always_b0 | -0.102 | 0.310 | 0.031 | 133.6 | 1.000 | 0.625 | 0.375 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.102 | 0.310 | 0.031 | 133.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.102 | 0.310 | 0.031 | 133.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| delta_support_guard_b0_b1 | -0.102 | 0.310 | 0.031 | 133.6 | 0.750 | 0.625 | 0.375 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.102 | 0.310 | 0.031 | 133.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.102 | 0.310 | 0.031 | 133.6 | 0.750 | 0.625 | 0.375 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.102 | 0.310 | 0.031 | 133.6 | 0.750 | 0.625 | 0.375 | 1.000 |
| group_robust_value_risk_fallback | -0.106 | 0.314 | 0.031 | 137.6 | 0.578 | 0.578 | 0.375 | 0.250 |
| value_risk_fallback | -0.106 | 0.314 | 0.031 | 137.6 | 0.578 | 0.578 | 0.375 | 0.250 |
| delta_threshold_b0_b1 | -0.112 | 0.320 | 0.031 | 143.2 | 0.625 | 0.500 | 0.375 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.112 | 0.320 | 0.031 | 143.2 | 0.625 | 0.500 | 0.375 | 0.000 |
| delta_ridge_b0_b1 | -0.115 | 0.323 | 0.031 | 146.2 | 0.578 | 0.453 | 0.375 | 0.000 |
| always_b2 | -0.221 | 0.429 | 0.344 | 565.2 | 1.000 | 0.125 | 0.828 | 0.000 |

## BENCH::bbh4::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.086 | 0.122 | 0.281 | 195.1 | 1.000 | 0.250 | 0.125 | 0.000 |
| prompt_style_rule_b0_b1 | 0.086 | 0.122 | 0.281 | 195.1 | 0.250 | 0.250 | 0.125 | 0.000 |
| value_ridge_b0_b1_b2 | -0.091 | 0.299 | 0.062 | 153.6 | 0.438 | 0.438 | 0.344 | 0.000 |
| always_b0 | -0.102 | 0.310 | 0.031 | 133.6 | 1.000 | 0.625 | 0.375 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.102 | 0.310 | 0.031 | 133.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.102 | 0.310 | 0.031 | 133.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| delta_support_guard_b0_b1 | -0.102 | 0.310 | 0.031 | 133.6 | 0.750 | 0.625 | 0.375 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.102 | 0.310 | 0.031 | 133.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.102 | 0.310 | 0.031 | 133.6 | 0.750 | 0.625 | 0.375 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.102 | 0.310 | 0.031 | 133.6 | 0.750 | 0.625 | 0.375 | 1.000 |
| group_robust_value_risk_fallback | -0.106 | 0.314 | 0.031 | 137.6 | 0.578 | 0.578 | 0.375 | 0.250 |
| value_risk_fallback | -0.106 | 0.314 | 0.031 | 137.6 | 0.578 | 0.578 | 0.375 | 0.250 |
| delta_threshold_b0_b1 | -0.112 | 0.320 | 0.031 | 143.2 | 0.625 | 0.500 | 0.375 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.112 | 0.320 | 0.031 | 143.2 | 0.625 | 0.500 | 0.375 | 0.000 |
| delta_ridge_b0_b1 | -0.115 | 0.323 | 0.031 | 146.2 | 0.578 | 0.453 | 0.375 | 0.000 |
| always_b2 | -0.221 | 0.429 | 0.344 | 565.2 | 1.000 | 0.125 | 0.828 | 0.000 |
