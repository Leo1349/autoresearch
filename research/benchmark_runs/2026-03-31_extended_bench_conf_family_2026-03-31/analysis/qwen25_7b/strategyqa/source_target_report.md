# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::strategyqa::qwen25_7b::direct, BENCH::strategyqa::qwen25_7b::short`
- Test environments: `BENCH::strategyqa::qwen25_7b::structured`
- Train counts: `{'BENCH::strategyqa::qwen25_7b::direct': 32, 'BENCH::strategyqa::qwen25_7b::short': 32}`
- Test counts: `{'BENCH::strategyqa::qwen25_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 1.000 | 0.156 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.060 | 0.145 | 0.125 | 185.0 | 0.250 | 0.250 | 0.125 | 0.000 |
| always_b0 | -0.106 | 0.191 | 0.000 | 106.1 | 1.000 | 0.750 | 0.250 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.191 | 0.000 | 106.1 | 0.844 | 0.750 | 0.250 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| group_robust_value_risk_fallback | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.191 | 0.000 | 106.1 | 0.844 | 0.750 | 0.250 | 1.000 |
| value_ridge_b0_b1_b2 | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| value_risk_fallback | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| always_b2 | -0.367 | 0.453 | 0.219 | 586.1 | 1.000 | 0.094 | 0.906 | 0.000 |

## BENCH::strategyqa::qwen25_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 1.000 | 0.156 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | -0.043 | 0.129 | 0.156 | 199.6 | 0.156 | 0.156 | 0.094 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.060 | 0.145 | 0.125 | 185.0 | 0.250 | 0.250 | 0.125 | 0.000 |
| always_b0 | -0.106 | 0.191 | 0.000 | 106.1 | 1.000 | 0.750 | 0.250 | 0.000 |
| delta_support_guard_b0_b1 | -0.106 | 0.191 | 0.000 | 106.1 | 0.844 | 0.750 | 0.250 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| group_robust_value_risk_fallback | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.106 | 0.191 | 0.000 | 106.1 | 0.844 | 0.750 | 0.250 | 1.000 |
| value_ridge_b0_b1_b2 | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| value_risk_fallback | -0.106 | 0.191 | 0.000 | 106.1 | 0.750 | 0.750 | 0.250 | 0.000 |
| always_b2 | -0.367 | 0.453 | 0.219 | 586.1 | 1.000 | 0.094 | 0.906 | 0.000 |
