# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::commonsenseqa::qwen25_7b::direct, BENCH::commonsenseqa::qwen25_7b::short`
- Test environments: `BENCH::commonsenseqa::qwen25_7b::structured`
- Train counts: `{'BENCH::commonsenseqa::qwen25_7b::direct': 32, 'BENCH::commonsenseqa::qwen25_7b::short': 32}`
- Test counts: `{'BENCH::commonsenseqa::qwen25_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.128 | 0.045 | 0.000 | 128.1 | 1.000 | 0.938 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 1.000 |
| delta_threshold_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 0.000 |
| group_robust_value_risk_fallback | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 1.000 |
| value_ridge_b0_b1_b2 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| value_risk_fallback | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| always_b1 | -0.192 | 0.108 | 0.031 | 222.8 | 1.000 | 0.031 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.192 | 0.108 | 0.031 | 222.8 | 0.031 | 0.031 | 0.031 | 0.000 |
| always_b2 | -0.577 | 0.494 | 0.031 | 608.1 | 1.000 | 0.031 | 0.969 | 0.000 |

## BENCH::commonsenseqa::qwen25_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.128 | 0.045 | 0.000 | 128.1 | 1.000 | 0.938 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 1.000 |
| delta_threshold_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 0.000 |
| group_robust_value_risk_fallback | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.128 | 0.045 | 0.000 | 128.1 | 0.969 | 0.938 | 0.062 | 1.000 |
| value_ridge_b0_b1_b2 | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| value_risk_fallback | -0.128 | 0.045 | 0.000 | 128.1 | 0.938 | 0.938 | 0.062 | 0.000 |
| always_b1 | -0.192 | 0.108 | 0.031 | 222.8 | 1.000 | 0.031 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.192 | 0.108 | 0.031 | 222.8 | 0.031 | 0.031 | 0.031 | 0.000 |
| always_b2 | -0.577 | 0.494 | 0.031 | 608.1 | 1.000 | 0.031 | 0.969 | 0.000 |
