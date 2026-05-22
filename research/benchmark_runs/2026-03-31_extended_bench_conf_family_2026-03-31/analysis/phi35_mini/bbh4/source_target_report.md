# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::bbh4::phi35_mini::direct, BENCH::bbh4::phi35_mini::short`
- Test environments: `BENCH::bbh4::phi35_mini::structured`
- Train counts: `{'BENCH::bbh4::phi35_mini::direct': 32, 'BENCH::bbh4::phi35_mini::short': 32}`
- Test counts: `{'BENCH::bbh4::phi35_mini::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.086 | 0.178 | 0.156 | 242.2 | 1.000 | 0.156 | 0.188 | 0.000 |
| prompt_style_rule_b0_b1 | -0.086 | 0.178 | 0.156 | 242.2 | 0.156 | 0.156 | 0.188 | 0.000 |
| always_b0 | -0.147 | 0.239 | 0.000 | 146.6 | 1.000 | 0.656 | 0.344 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.147 | 0.239 | 0.000 | 146.6 | 0.656 | 0.656 | 0.344 | 0.000 |
| delta_ridge_b0_b1 | -0.147 | 0.239 | 0.000 | 146.6 | 0.844 | 0.656 | 0.344 | 0.000 |
| delta_support_guard_b0_b1 | -0.147 | 0.239 | 0.000 | 146.6 | 0.844 | 0.656 | 0.344 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.147 | 0.239 | 0.000 | 146.6 | 0.844 | 0.656 | 0.344 | 1.000 |
| group_robust_value_risk_fallback | -0.150 | 0.242 | 0.000 | 149.6 | 0.625 | 0.625 | 0.344 | 0.062 |
| value_risk_fallback | -0.150 | 0.242 | 0.000 | 149.6 | 0.625 | 0.625 | 0.344 | 0.062 |
| value_ridge_b0_b1_b2 | -0.156 | 0.248 | 0.000 | 155.6 | 0.562 | 0.562 | 0.344 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.162 | 0.254 | 0.000 | 161.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| delta_threshold_b0_b1 | -0.164 | 0.256 | 0.000 | 164.2 | 0.656 | 0.469 | 0.344 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.164 | 0.256 | 0.000 | 164.2 | 0.656 | 0.469 | 0.344 | 0.000 |
| always_b2 | -0.283 | 0.375 | 0.344 | 626.6 | 1.000 | 0.188 | 0.812 | 0.000 |

## BENCH::bbh4::phi35_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.086 | 0.178 | 0.156 | 242.2 | 1.000 | 0.156 | 0.188 | 0.000 |
| prompt_style_rule_b0_b1 | -0.086 | 0.178 | 0.156 | 242.2 | 0.156 | 0.156 | 0.188 | 0.000 |
| always_b0 | -0.147 | 0.239 | 0.000 | 146.6 | 1.000 | 0.656 | 0.344 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.147 | 0.239 | 0.000 | 146.6 | 0.656 | 0.656 | 0.344 | 0.000 |
| delta_ridge_b0_b1 | -0.147 | 0.239 | 0.000 | 146.6 | 0.844 | 0.656 | 0.344 | 0.000 |
| delta_support_guard_b0_b1 | -0.147 | 0.239 | 0.000 | 146.6 | 0.844 | 0.656 | 0.344 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.147 | 0.239 | 0.000 | 146.6 | 0.844 | 0.656 | 0.344 | 1.000 |
| group_robust_value_risk_fallback | -0.150 | 0.242 | 0.000 | 149.6 | 0.625 | 0.625 | 0.344 | 0.062 |
| value_risk_fallback | -0.150 | 0.242 | 0.000 | 149.6 | 0.625 | 0.625 | 0.344 | 0.062 |
| value_ridge_b0_b1_b2 | -0.156 | 0.248 | 0.000 | 155.6 | 0.562 | 0.562 | 0.344 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.162 | 0.254 | 0.000 | 161.6 | 0.625 | 0.625 | 0.375 | 0.000 |
| delta_threshold_b0_b1 | -0.164 | 0.256 | 0.000 | 164.2 | 0.656 | 0.469 | 0.344 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.164 | 0.256 | 0.000 | 164.2 | 0.656 | 0.469 | 0.344 | 0.000 |
| always_b2 | -0.283 | 0.375 | 0.344 | 626.6 | 1.000 | 0.188 | 0.812 | 0.000 |
