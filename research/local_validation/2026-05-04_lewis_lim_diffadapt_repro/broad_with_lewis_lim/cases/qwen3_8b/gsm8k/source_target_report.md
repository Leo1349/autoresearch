# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::gsm8k::qwen3_8b::direct, BENCH::gsm8k::qwen3_8b::short`
- Test environments: `BENCH::gsm8k::qwen3_8b::structured`
- Train counts: `{'BENCH::gsm8k::qwen3_8b::direct': 64, 'BENCH::gsm8k::qwen3_8b::short': 64}`
- Test counts: `{'BENCH::gsm8k::qwen3_8b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 1.000 | 0.328 | 0.062 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 0.328 | 0.328 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 0.328 | 0.328 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.007 | 0.188 | 0.219 | 225.5 | 0.297 | 0.297 | 0.172 | 0.000 |
| always_b0 | -0.148 | 0.329 | 0.000 | 147.7 | 1.000 | 0.609 | 0.391 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| delta_ridge_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 0.000 |
| delta_support_guard_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 1.000 |
| delta_threshold_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 0.000 |
| group_robust_value_risk_fallback | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 1.000 |
| value_ridge_b0_b1_b2 | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| value_risk_fallback | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| always_b2 | -0.237 | 0.419 | 0.391 | 627.7 | 1.000 | 0.062 | 0.938 | 0.000 |

## BENCH::gsm8k::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 1.000 | 0.328 | 0.062 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 0.328 | 0.328 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 0.328 | 0.328 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.007 | 0.188 | 0.219 | 225.5 | 0.297 | 0.297 | 0.172 | 0.000 |
| always_b0 | -0.148 | 0.329 | 0.000 | 147.7 | 1.000 | 0.609 | 0.391 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| delta_ridge_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 0.000 |
| delta_support_guard_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 1.000 |
| delta_threshold_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 0.000 |
| group_robust_value_risk_fallback | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.148 | 0.329 | 0.000 | 147.7 | 0.672 | 0.609 | 0.391 | 1.000 |
| value_ridge_b0_b1_b2 | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| value_risk_fallback | -0.148 | 0.329 | 0.000 | 147.7 | 0.609 | 0.609 | 0.391 | 0.000 |
| always_b2 | -0.237 | 0.419 | 0.391 | 627.7 | 1.000 | 0.062 | 0.938 | 0.000 |
