# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::qwen3_8b::direct, BENCH::strategyqa::qwen3_8b::short`
- Test environments: `BENCH::strategyqa::qwen3_8b::structured`
- Train counts: `{'BENCH::strategyqa::qwen3_8b::direct': 64, 'BENCH::strategyqa::qwen3_8b::short': 64}`
- Test counts: `{'BENCH::strategyqa::qwen3_8b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.157 | 0.183 | 0.359 | 201.9 | 1.000 | 0.359 | 0.234 | 0.000 |
| prompt_style_rule_b0_b1 | 0.157 | 0.183 | 0.359 | 201.9 | 0.359 | 0.359 | 0.234 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.025 | 0.315 | 0.172 | 146.5 | 0.562 | 0.453 | 0.422 | 0.000 |
| always_b2 | -0.055 | 0.395 | 0.531 | 586.0 | 1.000 | 0.234 | 0.766 | 0.000 |
| always_b0 | -0.106 | 0.447 | 0.000 | 106.0 | 1.000 | 0.406 | 0.594 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.106 | 0.447 | 0.000 | 106.0 | 0.406 | 0.406 | 0.594 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.106 | 0.447 | 0.000 | 106.0 | 0.406 | 0.406 | 0.594 | 0.000 |
| delta_ridge_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.447 | 0.000 | 106.0 | 0.406 | 0.406 | 0.594 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 1.000 |
| delta_threshold_b0_b1 | -0.108 | 0.448 | 0.000 | 107.5 | 0.625 | 0.406 | 0.594 | 0.000 |
| group_robust_value_risk_fallback | -0.111 | 0.451 | 0.000 | 110.5 | 0.375 | 0.375 | 0.594 | 0.047 |
| value_risk_fallback | -0.111 | 0.451 | 0.000 | 110.5 | 0.375 | 0.375 | 0.594 | 0.047 |
| value_ridge_b0_b1_b2 | -0.115 | 0.456 | 0.000 | 115.0 | 0.344 | 0.344 | 0.594 | 0.000 |

## BENCH::strategyqa::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.157 | 0.183 | 0.359 | 201.9 | 1.000 | 0.359 | 0.234 | 0.000 |
| prompt_style_rule_b0_b1 | 0.157 | 0.183 | 0.359 | 201.9 | 0.359 | 0.359 | 0.234 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.025 | 0.315 | 0.172 | 146.5 | 0.562 | 0.453 | 0.422 | 0.000 |
| always_b2 | -0.055 | 0.395 | 0.531 | 586.0 | 1.000 | 0.234 | 0.766 | 0.000 |
| always_b0 | -0.106 | 0.447 | 0.000 | 106.0 | 1.000 | 0.406 | 0.594 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.106 | 0.447 | 0.000 | 106.0 | 0.406 | 0.406 | 0.594 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.106 | 0.447 | 0.000 | 106.0 | 0.406 | 0.406 | 0.594 | 0.000 |
| delta_ridge_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.447 | 0.000 | 106.0 | 0.406 | 0.406 | 0.594 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | 0.641 | 0.406 | 0.594 | 1.000 |
| delta_threshold_b0_b1 | -0.108 | 0.448 | 0.000 | 107.5 | 0.625 | 0.406 | 0.594 | 0.000 |
| group_robust_value_risk_fallback | -0.111 | 0.451 | 0.000 | 110.5 | 0.375 | 0.375 | 0.594 | 0.047 |
| value_risk_fallback | -0.111 | 0.451 | 0.000 | 110.5 | 0.375 | 0.375 | 0.594 | 0.047 |
| value_ridge_b0_b1_b2 | -0.115 | 0.456 | 0.000 | 115.0 | 0.344 | 0.344 | 0.594 | 0.000 |
