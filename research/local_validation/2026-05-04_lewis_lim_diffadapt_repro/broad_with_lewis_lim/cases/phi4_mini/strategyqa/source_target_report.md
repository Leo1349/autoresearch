# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::phi4_mini::direct, BENCH::strategyqa::phi4_mini::short`
- Test environments: `BENCH::strategyqa::phi4_mini::structured`
- Train counts: `{'BENCH::strategyqa::phi4_mini::direct': 64, 'BENCH::strategyqa::phi4_mini::short': 64}`
- Test counts: `{'BENCH::strategyqa::phi4_mini::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b2 | 0.055 | 0.260 | 0.500 | 444.8 | 1.000 | 0.344 | 0.562 | 0.000 |
| value_ridge_b0_b1_b2 | 0.054 | 0.262 | 0.203 | 149.2 | 0.250 | 0.250 | 0.344 | 0.000 |
| always_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 1.000 | 0.203 | 0.344 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| delta_ridge_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| delta_threshold_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| prompt_style_rule_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| group_robust_value_risk_fallback | -0.008 | 0.324 | 0.125 | 133.2 | 0.312 | 0.312 | 0.422 | 0.375 |
| value_risk_fallback | -0.008 | 0.324 | 0.125 | 133.2 | 0.312 | 0.312 | 0.422 | 0.375 |
| best_route_bo1_b0_b1_b2 | -0.043 | 0.358 | 0.094 | 136.5 | 0.312 | 0.312 | 0.484 | 0.000 |
| always_b0 | -0.106 | 0.421 | 0.000 | 105.7 | 1.000 | 0.453 | 0.547 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.421 | 0.000 | 105.7 | 0.797 | 0.453 | 0.547 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.421 | 0.000 | 105.7 | 0.453 | 0.453 | 0.547 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.421 | 0.000 | 105.7 | 0.797 | 0.453 | 0.547 | 1.000 |

## BENCH::strategyqa::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b2 | 0.055 | 0.260 | 0.500 | 444.8 | 1.000 | 0.344 | 0.562 | 0.000 |
| value_ridge_b0_b1_b2 | 0.054 | 0.262 | 0.203 | 149.2 | 0.250 | 0.250 | 0.344 | 0.000 |
| always_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 1.000 | 0.203 | 0.344 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| delta_ridge_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| delta_threshold_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| prompt_style_rule_b0_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 | 0.203 | 0.344 | 0.000 |
| group_robust_value_risk_fallback | -0.008 | 0.324 | 0.125 | 133.2 | 0.312 | 0.312 | 0.422 | 0.375 |
| value_risk_fallback | -0.008 | 0.324 | 0.125 | 133.2 | 0.312 | 0.312 | 0.422 | 0.375 |
| best_route_bo1_b0_b1_b2 | -0.043 | 0.358 | 0.094 | 136.5 | 0.312 | 0.312 | 0.484 | 0.000 |
| always_b0 | -0.106 | 0.421 | 0.000 | 105.7 | 1.000 | 0.453 | 0.547 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.421 | 0.000 | 105.7 | 0.797 | 0.453 | 0.547 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.421 | 0.000 | 105.7 | 0.453 | 0.453 | 0.547 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.421 | 0.000 | 105.7 | 0.797 | 0.453 | 0.547 | 1.000 |
