# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::mistral_7b::direct, BENCH::strategyqa::mistral_7b::short`
- Test environments: `BENCH::strategyqa::mistral_7b::structured`
- Train counts: `{'BENCH::strategyqa::mistral_7b::direct': 32, 'BENCH::strategyqa::mistral_7b::short': 32}`
- Test counts: `{'BENCH::strategyqa::mistral_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.353 | 0.139 | 0.531 | 177.9 | 1.000 | 0.531 | 0.188 | 0.000 |
| prompt_style_rule_b0_b1 | 0.353 | 0.139 | 0.531 | 177.9 | 0.531 | 0.531 | 0.188 | 0.000 |
| group_robust_value_risk_fallback | 0.043 | 0.449 | 0.562 | 519.2 | 0.188 | 0.188 | 0.750 | 0.031 |
| value_risk_fallback | 0.043 | 0.449 | 0.562 | 519.2 | 0.188 | 0.188 | 0.750 | 0.031 |
| always_b2 | 0.028 | 0.464 | 0.562 | 534.2 | 1.000 | 0.188 | 0.750 | 0.000 |
| value_ridge_b0_b1_b2 | 0.028 | 0.464 | 0.562 | 534.2 | 0.188 | 0.188 | 0.750 | 0.000 |
| delta_threshold_b0_b1 | -0.062 | 0.555 | 0.062 | 124.6 | 0.469 | 0.312 | 0.656 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.071 | 0.564 | 0.062 | 133.5 | 0.312 | 0.312 | 0.688 | 0.000 |
| delta_ridge_b0_b1 | -0.088 | 0.581 | 0.031 | 119.6 | 0.500 | 0.312 | 0.688 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.088 | 0.581 | 0.031 | 119.6 | 0.500 | 0.312 | 0.688 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.090 | 0.583 | 0.031 | 121.3 | 0.281 | 0.281 | 0.688 | 0.000 |
| always_b0 | -0.118 | 0.610 | 0.000 | 117.5 | 1.000 | 0.281 | 0.719 | 0.000 |
| delta_support_guard_b0_b1 | -0.118 | 0.610 | 0.000 | 117.5 | 0.469 | 0.281 | 0.719 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.118 | 0.610 | 0.000 | 117.5 | 0.469 | 0.281 | 0.719 | 1.000 |

## BENCH::strategyqa::mistral_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.353 | 0.139 | 0.531 | 177.9 | 1.000 | 0.531 | 0.188 | 0.000 |
| prompt_style_rule_b0_b1 | 0.353 | 0.139 | 0.531 | 177.9 | 0.531 | 0.531 | 0.188 | 0.000 |
| group_robust_value_risk_fallback | 0.043 | 0.449 | 0.562 | 519.2 | 0.188 | 0.188 | 0.750 | 0.031 |
| value_risk_fallback | 0.043 | 0.449 | 0.562 | 519.2 | 0.188 | 0.188 | 0.750 | 0.031 |
| always_b2 | 0.028 | 0.464 | 0.562 | 534.2 | 1.000 | 0.188 | 0.750 | 0.000 |
| value_ridge_b0_b1_b2 | 0.028 | 0.464 | 0.562 | 534.2 | 0.188 | 0.188 | 0.750 | 0.000 |
| delta_threshold_b0_b1 | -0.062 | 0.555 | 0.062 | 124.6 | 0.469 | 0.312 | 0.656 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.071 | 0.564 | 0.062 | 133.5 | 0.312 | 0.312 | 0.688 | 0.000 |
| delta_ridge_b0_b1 | -0.088 | 0.581 | 0.031 | 119.6 | 0.500 | 0.312 | 0.688 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.088 | 0.581 | 0.031 | 119.6 | 0.500 | 0.312 | 0.688 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.090 | 0.583 | 0.031 | 121.3 | 0.281 | 0.281 | 0.688 | 0.000 |
| always_b0 | -0.118 | 0.610 | 0.000 | 117.5 | 1.000 | 0.281 | 0.719 | 0.000 |
| delta_support_guard_b0_b1 | -0.118 | 0.610 | 0.000 | 117.5 | 0.469 | 0.281 | 0.719 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.118 | 0.610 | 0.000 | 117.5 | 0.469 | 0.281 | 0.719 | 1.000 |
