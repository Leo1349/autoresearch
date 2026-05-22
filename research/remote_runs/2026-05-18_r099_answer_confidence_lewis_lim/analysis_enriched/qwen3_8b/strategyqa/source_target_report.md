# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::qwen3_8b::direct, BENCH::strategyqa::qwen3_8b::short`
- Test environments: `BENCH::strategyqa::qwen3_8b::structured`
- Train counts: `{'BENCH::strategyqa::qwen3_8b::direct': 256, 'BENCH::strategyqa::qwen3_8b::short': 256}`
- Test counts: `{'BENCH::strategyqa::qwen3_8b::structured': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lewis_lim_confidence_cot_b0_b1 | 0.225 | 0.169 | 0.426 | 200.4 | 0.418 | 0.418 | 0.219 | 0.961 |
| always_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 1.000 | 0.406 | 0.219 | 0.000 |
| prompt_style_rule_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| best_route_bo1_b0_b1_b2 | 0.221 | 0.174 | 0.418 | 196.7 | 0.434 | 0.434 | 0.227 | 0.000 |
| value_ridge_b0_b1_b2 | 0.009 | 0.386 | 0.531 | 522.6 | 0.238 | 0.238 | 0.688 | 0.000 |
| group_robust_value_risk_fallback | -0.008 | 0.403 | 0.426 | 433.7 | 0.270 | 0.270 | 0.680 | 0.254 |
| value_risk_fallback | -0.008 | 0.403 | 0.426 | 433.7 | 0.270 | 0.270 | 0.680 | 0.254 |
| always_b2 | -0.035 | 0.430 | 0.551 | 585.7 | 1.000 | 0.219 | 0.781 | 0.000 |
| delta_ridge_b0_b1 | -0.069 | 0.464 | 0.039 | 108.3 | 0.605 | 0.387 | 0.605 | 0.000 |
| delta_threshold_b0_b1 | -0.069 | 0.464 | 0.039 | 108.3 | 0.605 | 0.387 | 0.605 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.069 | 0.464 | 0.039 | 108.3 | 0.605 | 0.387 | 0.605 | 0.000 |
| always_b0 | -0.086 | 0.481 | 0.020 | 105.7 | 1.000 | 0.375 | 0.625 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.086 | 0.481 | 0.020 | 105.7 | 0.375 | 0.375 | 0.625 | 0.000 |
| delta_support_guard_b0_b1 | -0.086 | 0.481 | 0.020 | 105.7 | 0.594 | 0.375 | 0.625 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.086 | 0.481 | 0.020 | 105.7 | 0.594 | 0.375 | 0.625 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.088 | 0.483 | 0.020 | 107.5 | 0.371 | 0.371 | 0.629 | 0.000 |

## BENCH::strategyqa::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lewis_lim_confidence_cot_b0_b1 | 0.225 | 0.169 | 0.426 | 200.4 | 0.418 | 0.418 | 0.219 | 0.961 |
| always_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 1.000 | 0.406 | 0.219 | 0.000 |
| prompt_style_rule_b0_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 | 0.406 | 0.219 | 0.000 |
| best_route_bo1_b0_b1_b2 | 0.221 | 0.174 | 0.418 | 196.7 | 0.434 | 0.434 | 0.227 | 0.000 |
| value_ridge_b0_b1_b2 | 0.009 | 0.386 | 0.531 | 522.6 | 0.238 | 0.238 | 0.688 | 0.000 |
| group_robust_value_risk_fallback | -0.008 | 0.403 | 0.426 | 433.7 | 0.270 | 0.270 | 0.680 | 0.254 |
| value_risk_fallback | -0.008 | 0.403 | 0.426 | 433.7 | 0.270 | 0.270 | 0.680 | 0.254 |
| always_b2 | -0.035 | 0.430 | 0.551 | 585.7 | 1.000 | 0.219 | 0.781 | 0.000 |
| delta_ridge_b0_b1 | -0.069 | 0.464 | 0.039 | 108.3 | 0.605 | 0.387 | 0.605 | 0.000 |
| delta_threshold_b0_b1 | -0.069 | 0.464 | 0.039 | 108.3 | 0.605 | 0.387 | 0.605 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.069 | 0.464 | 0.039 | 108.3 | 0.605 | 0.387 | 0.605 | 0.000 |
| always_b0 | -0.086 | 0.481 | 0.020 | 105.7 | 1.000 | 0.375 | 0.625 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.086 | 0.481 | 0.020 | 105.7 | 0.375 | 0.375 | 0.625 | 0.000 |
| delta_support_guard_b0_b1 | -0.086 | 0.481 | 0.020 | 105.7 | 0.594 | 0.375 | 0.625 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.086 | 0.481 | 0.020 | 105.7 | 0.594 | 0.375 | 0.625 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.088 | 0.483 | 0.020 | 107.5 | 0.371 | 0.371 | 0.629 | 0.000 |
