# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::gsm8k::phi35_mini::direct, BENCH::gsm8k::phi35_mini::short`
- Test environments: `BENCH::gsm8k::phi35_mini::structured`
- Train counts: `{'BENCH::gsm8k::phi35_mini::direct': 32, 'BENCH::gsm8k::phi35_mini::short': 32}`
- Test counts: `{'BENCH::gsm8k::phi35_mini::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.161 | 0.000 | 0.000 | 161.2 | 1.000 | 1.000 | 0.000 | 0.000 |
| delta_support_guard_b0_b1 | -0.161 | 0.000 | 0.000 | 161.2 | 1.000 | 1.000 | 0.000 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.244 | 0.083 | 0.000 | 244.5 | 0.125 | 0.125 | 0.000 | 0.000 |
| group_robust_value_risk_fallback | -0.247 | 0.086 | 0.000 | 247.5 | 0.094 | 0.094 | 0.000 | 0.094 |
| source_composition_two_stage_b0_b1 | -0.247 | 0.086 | 0.000 | 247.5 | 0.094 | 0.094 | 0.000 | 0.094 |
| always_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 1.000 | 0.000 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| delta_threshold_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| value_ridge_b0_b1_b2 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| value_risk_fallback | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.641 | 0.480 | 0.000 | 641.2 | 1.000 | 0.000 | 1.000 | 0.000 |

## BENCH::gsm8k::phi35_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.161 | 0.000 | 0.000 | 161.2 | 1.000 | 1.000 | 0.000 | 0.000 |
| delta_support_guard_b0_b1 | -0.161 | 0.000 | 0.000 | 161.2 | 1.000 | 1.000 | 0.000 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.244 | 0.083 | 0.000 | 244.5 | 0.125 | 0.125 | 0.000 | 0.000 |
| group_robust_value_risk_fallback | -0.247 | 0.086 | 0.000 | 247.5 | 0.094 | 0.094 | 0.000 | 0.094 |
| source_composition_two_stage_b0_b1 | -0.247 | 0.086 | 0.000 | 247.5 | 0.094 | 0.094 | 0.000 | 0.094 |
| always_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 1.000 | 0.000 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| delta_threshold_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| value_ridge_b0_b1_b2 | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| value_risk_fallback | -0.257 | 0.095 | 0.000 | 256.5 | 0.000 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.641 | 0.480 | 0.000 | 641.2 | 1.000 | 0.000 | 1.000 | 0.000 |
