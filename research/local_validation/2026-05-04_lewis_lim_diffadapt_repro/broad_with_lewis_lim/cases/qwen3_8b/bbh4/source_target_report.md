# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::bbh4::qwen3_8b::direct, BENCH::bbh4::qwen3_8b::short`
- Test environments: `BENCH::bbh4::qwen3_8b::structured`
- Train counts: `{'BENCH::bbh4::qwen3_8b::direct': 64, 'BENCH::bbh4::qwen3_8b::short': 64}`
- Test counts: `{'BENCH::bbh4::qwen3_8b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.253 | 0.127 | 0.484 | 231.8 | 1.000 | 0.438 | 0.141 | 0.000 |
| prompt_style_rule_b0_b1 | 0.253 | 0.127 | 0.484 | 231.8 | 0.438 | 0.438 | 0.141 | 0.000 |
| always_b2 | -0.038 | 0.417 | 0.578 | 615.8 | 1.000 | 0.141 | 0.859 | 0.000 |
| always_b0 | -0.089 | 0.469 | 0.047 | 135.8 | 1.000 | 0.422 | 0.578 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| delta_ridge_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| delta_support_guard_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 1.000 |
| delta_threshold_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| group_robust_value_risk_fallback | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 1.000 |
| value_ridge_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| value_risk_fallback | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |

## BENCH::bbh4::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.253 | 0.127 | 0.484 | 231.8 | 1.000 | 0.438 | 0.141 | 0.000 |
| prompt_style_rule_b0_b1 | 0.253 | 0.127 | 0.484 | 231.8 | 0.438 | 0.438 | 0.141 | 0.000 |
| always_b2 | -0.038 | 0.417 | 0.578 | 615.8 | 1.000 | 0.141 | 0.859 | 0.000 |
| always_b0 | -0.089 | 0.469 | 0.047 | 135.8 | 1.000 | 0.422 | 0.578 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| delta_ridge_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| delta_support_guard_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 1.000 |
| delta_threshold_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| group_robust_value_risk_fallback | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.089 | 0.469 | 0.047 | 135.8 | 0.562 | 0.422 | 0.578 | 1.000 |
| value_ridge_b0_b1_b2 | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
| value_risk_fallback | -0.089 | 0.469 | 0.047 | 135.8 | 0.422 | 0.422 | 0.578 | 0.000 |
