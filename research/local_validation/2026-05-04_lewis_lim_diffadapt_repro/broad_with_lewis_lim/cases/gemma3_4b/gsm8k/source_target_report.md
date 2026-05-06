# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::gsm8k::gemma3_4b::direct, BENCH::gsm8k::gemma3_4b::short`
- Test environments: `BENCH::gsm8k::gemma3_4b::structured`
- Train counts: `{'BENCH::gsm8k::gemma3_4b::direct': 64, 'BENCH::gsm8k::gemma3_4b::short': 64}`
- Test counts: `{'BENCH::gsm8k::gemma3_4b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.112 | 0.074 | 0.094 | 205.9 | 0.531 | 0.516 | 0.047 | 0.438 |
| group_robust_value_risk_fallback | -0.120 | 0.081 | 0.094 | 213.4 | 0.453 | 0.453 | 0.047 | 0.375 |
| difficulty_router_b0_b1_b2 | -0.122 | 0.084 | 0.109 | 231.4 | 0.297 | 0.297 | 0.031 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.139 | 0.100 | 0.109 | 247.9 | 0.125 | 0.125 | 0.031 | 0.000 |
| always_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 1.000 | 0.109 | 0.031 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| delta_ridge_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| value_ridge_b0_b1_b2 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| value_risk_fallback | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| always_b0 | -0.153 | 0.115 | 0.000 | 153.4 | 1.000 | 0.859 | 0.141 | 0.000 |
| delta_support_guard_b0_b1 | -0.153 | 0.115 | 0.000 | 153.4 | 0.891 | 0.859 | 0.141 | 1.000 |
| always_b2 | -0.493 | 0.455 | 0.141 | 633.4 | 1.000 | 0.031 | 0.969 | 0.000 |

## BENCH::gsm8k::gemma3_4b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.112 | 0.074 | 0.094 | 205.9 | 0.531 | 0.516 | 0.047 | 0.438 |
| group_robust_value_risk_fallback | -0.120 | 0.081 | 0.094 | 213.4 | 0.453 | 0.453 | 0.047 | 0.375 |
| difficulty_router_b0_b1_b2 | -0.122 | 0.084 | 0.109 | 231.4 | 0.297 | 0.297 | 0.031 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.139 | 0.100 | 0.109 | 247.9 | 0.125 | 0.125 | 0.031 | 0.000 |
| always_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 1.000 | 0.109 | 0.031 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| delta_ridge_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| value_ridge_b0_b1_b2 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| value_risk_fallback | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 | 0.109 | 0.031 | 0.000 |
| always_b0 | -0.153 | 0.115 | 0.000 | 153.4 | 1.000 | 0.859 | 0.141 | 0.000 |
| delta_support_guard_b0_b1 | -0.153 | 0.115 | 0.000 | 153.4 | 0.891 | 0.859 | 0.141 | 1.000 |
| always_b2 | -0.493 | 0.455 | 0.141 | 633.4 | 1.000 | 0.031 | 0.969 | 0.000 |
