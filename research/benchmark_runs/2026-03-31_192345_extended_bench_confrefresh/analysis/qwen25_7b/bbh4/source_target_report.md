# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::bbh4::qwen25_7b::direct, BENCH::bbh4::qwen25_7b::short`
- Test environments: `BENCH::bbh4::qwen25_7b::structured`
- Train counts: `{'BENCH::bbh4::qwen25_7b::direct': 32, 'BENCH::bbh4::qwen25_7b::short': 32}`
- Test counts: `{'BENCH::bbh4::qwen25_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | -0.055 | 0.033 | 0.125 | 179.8 | 0.656 | 0.656 | 0.000 | 0.312 |
| delta_threshold_b0_b1 | -0.079 | 0.057 | 0.125 | 203.8 | 0.406 | 0.406 | 0.000 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.079 | 0.057 | 0.125 | 203.8 | 0.406 | 0.406 | 0.000 | 0.000 |
| value_risk_fallback | -0.079 | 0.057 | 0.125 | 203.8 | 0.406 | 0.406 | 0.000 | 0.062 |
| value_ridge_b0_b1_b2 | -0.085 | 0.063 | 0.125 | 209.8 | 0.344 | 0.344 | 0.000 | 0.000 |
| always_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 1.000 | 0.125 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 | 0.125 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 | 0.125 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 | 0.125 | 0.000 | 0.000 |
| always_b0 | -0.135 | 0.113 | 0.000 | 135.1 | 1.000 | 0.875 | 0.125 | 0.000 |
| delta_support_guard_b0_b1 | -0.135 | 0.113 | 0.000 | 135.1 | 0.875 | 0.875 | 0.125 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.135 | 0.113 | 0.000 | 135.1 | 0.875 | 0.875 | 0.125 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.135 | 0.113 | 0.000 | 135.1 | 0.875 | 0.875 | 0.125 | 1.000 |
| always_b2 | -0.490 | 0.468 | 0.125 | 615.1 | 1.000 | 0.000 | 1.000 | 0.000 |

## BENCH::bbh4::qwen25_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | -0.055 | 0.033 | 0.125 | 179.8 | 0.656 | 0.656 | 0.000 | 0.312 |
| delta_threshold_b0_b1 | -0.079 | 0.057 | 0.125 | 203.8 | 0.406 | 0.406 | 0.000 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.079 | 0.057 | 0.125 | 203.8 | 0.406 | 0.406 | 0.000 | 0.000 |
| value_risk_fallback | -0.079 | 0.057 | 0.125 | 203.8 | 0.406 | 0.406 | 0.000 | 0.062 |
| value_ridge_b0_b1_b2 | -0.085 | 0.063 | 0.125 | 209.8 | 0.344 | 0.344 | 0.000 | 0.000 |
| always_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 1.000 | 0.125 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 | 0.125 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 | 0.125 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.106 | 0.084 | 0.125 | 230.8 | 0.125 | 0.125 | 0.000 | 0.000 |
| always_b0 | -0.135 | 0.113 | 0.000 | 135.1 | 1.000 | 0.875 | 0.125 | 0.000 |
| delta_support_guard_b0_b1 | -0.135 | 0.113 | 0.000 | 135.1 | 0.875 | 0.875 | 0.125 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.135 | 0.113 | 0.000 | 135.1 | 0.875 | 0.875 | 0.125 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.135 | 0.113 | 0.000 | 135.1 | 0.875 | 0.875 | 0.125 | 1.000 |
| always_b2 | -0.490 | 0.468 | 0.125 | 615.1 | 1.000 | 0.000 | 1.000 | 0.000 |
