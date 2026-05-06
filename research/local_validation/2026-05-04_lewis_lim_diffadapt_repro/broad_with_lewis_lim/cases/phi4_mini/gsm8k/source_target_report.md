# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::gsm8k::phi4_mini::direct, BENCH::gsm8k::phi4_mini::short`
- Test environments: `BENCH::gsm8k::phi4_mini::structured`
- Train counts: `{'BENCH::gsm8k::phi4_mini::direct': 64, 'BENCH::gsm8k::phi4_mini::short': 64}`
- Test counts: `{'BENCH::gsm8k::phi4_mini::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 1.000 | 0.281 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.012 | 0.151 | 0.203 | 190.8 | 0.578 | 0.500 | 0.172 | 0.438 |
| confidence_early_stop_b0_b1_b2 | 0.003 | 0.161 | 0.219 | 215.8 | 0.328 | 0.328 | 0.156 | 0.000 |
| value_ridge_b0_b1_b2 | -0.043 | 0.207 | 0.328 | 371.4 | 0.250 | 0.250 | 0.359 | 0.000 |
| group_robust_value_risk_fallback | -0.134 | 0.297 | 0.109 | 243.0 | 0.391 | 0.391 | 0.406 | 0.547 |
| value_risk_fallback | -0.134 | 0.297 | 0.109 | 243.0 | 0.391 | 0.391 | 0.406 | 0.547 |
| always_b0 | -0.144 | 0.308 | 0.000 | 143.8 | 1.000 | 0.625 | 0.375 | 0.000 |
| delta_support_guard_b0_b1 | -0.144 | 0.308 | 0.000 | 143.8 | 0.719 | 0.625 | 0.375 | 1.000 |
| best_route_bo1_b0_b1_b2 | -0.243 | 0.407 | 0.344 | 587.1 | 0.109 | 0.109 | 0.875 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.249 | 0.413 | 0.344 | 593.1 | 0.109 | 0.109 | 0.891 | 0.000 |
| always_b2 | -0.256 | 0.420 | 0.359 | 615.6 | 1.000 | 0.094 | 0.906 | 0.000 |

## BENCH::gsm8k::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 1.000 | 0.281 | 0.094 | 0.000 |
| delta_ridge_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| prompt_style_rule_b0_b1 | 0.048 | 0.116 | 0.281 | 233.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| source_composition_two_stage_b0_b1 | 0.012 | 0.151 | 0.203 | 190.8 | 0.578 | 0.500 | 0.172 | 0.438 |
| confidence_early_stop_b0_b1_b2 | 0.003 | 0.161 | 0.219 | 215.8 | 0.328 | 0.328 | 0.156 | 0.000 |
| value_ridge_b0_b1_b2 | -0.043 | 0.207 | 0.328 | 371.4 | 0.250 | 0.250 | 0.359 | 0.000 |
| group_robust_value_risk_fallback | -0.134 | 0.297 | 0.109 | 243.0 | 0.391 | 0.391 | 0.406 | 0.547 |
| value_risk_fallback | -0.134 | 0.297 | 0.109 | 243.0 | 0.391 | 0.391 | 0.406 | 0.547 |
| always_b0 | -0.144 | 0.308 | 0.000 | 143.8 | 1.000 | 0.625 | 0.375 | 0.000 |
| delta_support_guard_b0_b1 | -0.144 | 0.308 | 0.000 | 143.8 | 0.719 | 0.625 | 0.375 | 1.000 |
| best_route_bo1_b0_b1_b2 | -0.243 | 0.407 | 0.344 | 587.1 | 0.109 | 0.109 | 0.875 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.249 | 0.413 | 0.344 | 593.1 | 0.109 | 0.109 | 0.891 | 0.000 |
| always_b2 | -0.256 | 0.420 | 0.359 | 615.6 | 1.000 | 0.094 | 0.906 | 0.000 |
