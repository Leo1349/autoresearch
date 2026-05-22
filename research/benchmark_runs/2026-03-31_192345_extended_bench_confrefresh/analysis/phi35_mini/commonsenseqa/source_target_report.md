# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::commonsenseqa::phi35_mini::direct, BENCH::commonsenseqa::phi35_mini::short`
- Test environments: `BENCH::commonsenseqa::phi35_mini::structured`
- Train counts: `{'BENCH::commonsenseqa::phi35_mini::direct': 32, 'BENCH::commonsenseqa::phi35_mini::short': 32}`
- Test counts: `{'BENCH::commonsenseqa::phi35_mini::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 1.000 | 0.625 | 0.094 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| group_robust_value_risk_fallback | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| value_ridge_b0_b1_b2 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| value_risk_fallback | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | 0.371 | 0.111 | 0.594 | 222.8 | 0.594 | 0.594 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.371 | 0.111 | 0.594 | 222.8 | 0.594 | 0.594 | 0.125 | 0.000 |
| always_b2 | -0.023 | 0.505 | 0.594 | 617.2 | 1.000 | 0.094 | 0.906 | 0.000 |
| always_b0 | -0.144 | 0.626 | 0.000 | 143.9 | 1.000 | 0.281 | 0.719 | 0.000 |
| delta_support_guard_b0_b1 | -0.144 | 0.626 | 0.000 | 143.9 | 0.375 | 0.281 | 0.719 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.144 | 0.626 | 0.000 | 143.9 | 0.375 | 0.281 | 0.719 | 1.000 |

## BENCH::commonsenseqa::phi35_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 1.000 | 0.625 | 0.094 | 0.000 |
| confidence_early_stop_b0_b1_b2 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| difficulty_router_b0_b1_b2 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| group_robust_value_risk_fallback | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| value_ridge_b0_b1_b2 | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| value_risk_fallback | 0.399 | 0.083 | 0.625 | 225.8 | 0.625 | 0.625 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | 0.371 | 0.111 | 0.594 | 222.8 | 0.594 | 0.594 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.371 | 0.111 | 0.594 | 222.8 | 0.594 | 0.594 | 0.125 | 0.000 |
| always_b2 | -0.023 | 0.505 | 0.594 | 617.2 | 1.000 | 0.094 | 0.906 | 0.000 |
| always_b0 | -0.144 | 0.626 | 0.000 | 143.9 | 1.000 | 0.281 | 0.719 | 0.000 |
| delta_support_guard_b0_b1 | -0.144 | 0.626 | 0.000 | 143.9 | 0.375 | 0.281 | 0.719 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.144 | 0.626 | 0.000 | 143.9 | 0.375 | 0.281 | 0.719 | 1.000 |
