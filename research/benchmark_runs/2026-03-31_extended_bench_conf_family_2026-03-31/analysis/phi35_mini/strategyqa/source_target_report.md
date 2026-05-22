# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::phi35_mini::direct, BENCH::strategyqa::phi35_mini::short`
- Test environments: `BENCH::strategyqa::phi35_mini::structured`
- Train counts: `{'BENCH::strategyqa::phi35_mini::direct': 32, 'BENCH::strategyqa::phi35_mini::short': 32}`
- Test counts: `{'BENCH::strategyqa::phi35_mini::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 1.000 | 0.562 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| delta_threshold_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| always_b2 | 0.050 | 0.403 | 0.594 | 544.0 | 1.000 | 0.062 | 0.938 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| group_robust_value_risk_fallback | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| value_ridge_b0_b1_b2 | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| value_risk_fallback | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| always_b0 | -0.116 | 0.569 | 0.000 | 116.0 | 1.000 | 0.375 | 0.625 | 0.000 |
| delta_support_guard_b0_b1 | -0.116 | 0.569 | 0.000 | 116.0 | 0.438 | 0.375 | 0.625 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.116 | 0.569 | 0.000 | 116.0 | 0.438 | 0.375 | 0.625 | 1.000 |

## BENCH::strategyqa::phi35_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 1.000 | 0.562 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| delta_threshold_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | 0.385 | 0.068 | 0.562 | 177.8 | 0.562 | 0.562 | 0.062 | 0.000 |
| always_b2 | 0.050 | 0.403 | 0.594 | 544.0 | 1.000 | 0.062 | 0.938 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| group_robust_value_risk_fallback | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| value_ridge_b0_b1_b2 | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| value_risk_fallback | 0.050 | 0.403 | 0.594 | 544.0 | 0.062 | 0.062 | 0.938 | 0.000 |
| always_b0 | -0.116 | 0.569 | 0.000 | 116.0 | 1.000 | 0.375 | 0.625 | 0.000 |
| delta_support_guard_b0_b1 | -0.116 | 0.569 | 0.000 | 116.0 | 0.438 | 0.375 | 0.625 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.116 | 0.569 | 0.000 | 116.0 | 0.438 | 0.375 | 0.625 | 1.000 |
