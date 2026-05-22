# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::qwen25_7b::direct, BENCH::strategyqa::qwen25_7b::short`
- Test environments: `BENCH::strategyqa::qwen25_7b::structured`
- Train counts: `{'BENCH::strategyqa::qwen25_7b::direct': 64, 'BENCH::strategyqa::qwen25_7b::short': 64}`
- Test counts: `{'BENCH::strategyqa::qwen25_7b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 1.000 | 0.188 | 0.125 | 0.000 |
| delta_ridge_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| delta_threshold_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| prompt_style_rule_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| always_b0 | -0.106 | 0.236 | 0.000 | 106.0 | 1.000 | 0.688 | 0.312 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.236 | 0.000 | 106.0 | 0.812 | 0.688 | 0.312 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| group_robust_value_risk_fallback | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.236 | 0.000 | 106.0 | 0.812 | 0.688 | 0.312 | 1.000 |
| value_ridge_b0_b1_b2 | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| value_risk_fallback | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| always_b2 | -0.305 | 0.435 | 0.281 | 586.0 | 1.000 | 0.125 | 0.875 | 0.000 |

## BENCH::strategyqa::qwen25_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 1.000 | 0.188 | 0.125 | 0.000 |
| delta_ridge_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| delta_threshold_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| prompt_style_rule_b0_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 | 0.188 | 0.125 | 0.000 |
| always_b0 | -0.106 | 0.236 | 0.000 | 106.0 | 1.000 | 0.688 | 0.312 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.236 | 0.000 | 106.0 | 0.812 | 0.688 | 0.312 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| group_robust_value_risk_fallback | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.236 | 0.000 | 106.0 | 0.812 | 0.688 | 0.312 | 1.000 |
| value_ridge_b0_b1_b2 | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| value_risk_fallback | -0.106 | 0.236 | 0.000 | 106.0 | 0.688 | 0.688 | 0.312 | 0.000 |
| always_b2 | -0.305 | 0.435 | 0.281 | 586.0 | 1.000 | 0.125 | 0.875 | 0.000 |
