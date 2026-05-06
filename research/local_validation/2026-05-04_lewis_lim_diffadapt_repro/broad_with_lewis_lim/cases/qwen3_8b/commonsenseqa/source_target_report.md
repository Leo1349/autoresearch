# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::commonsenseqa::qwen3_8b::direct, BENCH::commonsenseqa::qwen3_8b::short`
- Test environments: `BENCH::commonsenseqa::qwen3_8b::structured`
- Train counts: `{'BENCH::commonsenseqa::qwen3_8b::direct': 64, 'BENCH::commonsenseqa::qwen3_8b::short': 64}`
- Test counts: `{'BENCH::commonsenseqa::qwen3_8b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.053 | 0.195 | 0.172 | 225.1 | 1.000 | 0.156 | 0.219 | 0.000 |
| prompt_style_rule_b0_b1 | -0.053 | 0.195 | 0.172 | 225.1 | 0.156 | 0.156 | 0.219 | 0.000 |
| always_b0 | -0.113 | 0.255 | 0.016 | 129.1 | 1.000 | 0.625 | 0.375 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| delta_ridge_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| delta_support_guard_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 1.000 |
| delta_threshold_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| group_robust_value_risk_fallback | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 1.000 |
| value_ridge_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| value_risk_fallback | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| always_b2 | -0.265 | 0.407 | 0.344 | 609.1 | 1.000 | 0.219 | 0.781 | 0.000 |

## BENCH::commonsenseqa::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.053 | 0.195 | 0.172 | 225.1 | 1.000 | 0.156 | 0.219 | 0.000 |
| prompt_style_rule_b0_b1 | -0.053 | 0.195 | 0.172 | 225.1 | 0.156 | 0.156 | 0.219 | 0.000 |
| always_b0 | -0.113 | 0.255 | 0.016 | 129.1 | 1.000 | 0.625 | 0.375 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| delta_ridge_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| delta_support_guard_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 1.000 |
| delta_threshold_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| group_robust_value_risk_fallback | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.113 | 0.255 | 0.016 | 129.1 | 0.844 | 0.625 | 0.375 | 1.000 |
| value_ridge_b0_b1_b2 | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| value_risk_fallback | -0.113 | 0.255 | 0.016 | 129.1 | 0.625 | 0.625 | 0.375 | 0.000 |
| always_b2 | -0.265 | 0.407 | 0.344 | 609.1 | 1.000 | 0.219 | 0.781 | 0.000 |
