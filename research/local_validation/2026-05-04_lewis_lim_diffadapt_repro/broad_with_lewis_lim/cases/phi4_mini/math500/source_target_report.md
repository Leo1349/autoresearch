# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::math500::phi4_mini::direct, BENCH::math500::phi4_mini::short`
- Test environments: `BENCH::math500::phi4_mini::structured`
- Train counts: `{'BENCH::math500::phi4_mini::direct': 64, 'BENCH::math500::phi4_mini::short': 64}`
- Test counts: `{'BENCH::math500::phi4_mini::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.148 | 0.081 | 0.016 | 163.5 | 0.859 | 0.781 | 0.109 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.148 | 0.081 | 0.016 | 163.5 | 0.859 | 0.781 | 0.109 | 0.000 |
| value_ridge_b0_b1_b2 | -0.148 | 0.082 | 0.031 | 179.6 | 0.688 | 0.688 | 0.094 | 0.000 |
| always_b0 | -0.152 | 0.085 | 0.000 | 151.6 | 1.000 | 0.875 | 0.125 | 0.000 |
| delta_support_guard_b0_b1 | -0.152 | 0.085 | 0.000 | 151.6 | 0.953 | 0.875 | 0.125 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.152 | 0.085 | 0.000 | 151.6 | 0.875 | 0.875 | 0.125 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.152 | 0.085 | 0.000 | 151.6 | 0.953 | 0.875 | 0.125 | 1.000 |
| group_robust_value_risk_fallback | -0.153 | 0.087 | 0.000 | 153.1 | 0.859 | 0.859 | 0.125 | 0.281 |
| value_risk_fallback | -0.153 | 0.087 | 0.000 | 153.1 | 0.859 | 0.859 | 0.125 | 0.281 |
| delta_ridge_b0_b1 | -0.155 | 0.088 | 0.047 | 201.7 | 0.500 | 0.484 | 0.078 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.161 | 0.094 | 0.000 | 160.6 | 0.844 | 0.844 | 0.141 | 0.000 |
| always_b1 | -0.198 | 0.131 | 0.047 | 244.5 | 1.000 | 0.047 | 0.078 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.198 | 0.131 | 0.047 | 244.5 | 0.047 | 0.047 | 0.078 | 0.000 |
| prompt_style_rule_b0_b1 | -0.198 | 0.131 | 0.047 | 244.5 | 0.047 | 0.047 | 0.078 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.207 | 0.141 | 0.031 | 238.4 | 0.094 | 0.094 | 0.094 | 0.000 |
| always_b2 | -0.519 | 0.453 | 0.109 | 628.5 | 1.000 | 0.078 | 0.922 | 0.000 |

## BENCH::math500::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.148 | 0.081 | 0.016 | 163.5 | 0.859 | 0.781 | 0.109 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.148 | 0.081 | 0.016 | 163.5 | 0.859 | 0.781 | 0.109 | 0.000 |
| value_ridge_b0_b1_b2 | -0.148 | 0.082 | 0.031 | 179.6 | 0.688 | 0.688 | 0.094 | 0.000 |
| always_b0 | -0.152 | 0.085 | 0.000 | 151.6 | 1.000 | 0.875 | 0.125 | 0.000 |
| delta_support_guard_b0_b1 | -0.152 | 0.085 | 0.000 | 151.6 | 0.953 | 0.875 | 0.125 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.152 | 0.085 | 0.000 | 151.6 | 0.875 | 0.875 | 0.125 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.152 | 0.085 | 0.000 | 151.6 | 0.953 | 0.875 | 0.125 | 1.000 |
| group_robust_value_risk_fallback | -0.153 | 0.087 | 0.000 | 153.1 | 0.859 | 0.859 | 0.125 | 0.281 |
| value_risk_fallback | -0.153 | 0.087 | 0.000 | 153.1 | 0.859 | 0.859 | 0.125 | 0.281 |
| delta_ridge_b0_b1 | -0.155 | 0.088 | 0.047 | 201.7 | 0.500 | 0.484 | 0.078 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.161 | 0.094 | 0.000 | 160.6 | 0.844 | 0.844 | 0.141 | 0.000 |
| always_b1 | -0.198 | 0.131 | 0.047 | 244.5 | 1.000 | 0.047 | 0.078 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.198 | 0.131 | 0.047 | 244.5 | 0.047 | 0.047 | 0.078 | 0.000 |
| prompt_style_rule_b0_b1 | -0.198 | 0.131 | 0.047 | 244.5 | 0.047 | 0.047 | 0.078 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.207 | 0.141 | 0.031 | 238.4 | 0.094 | 0.094 | 0.094 | 0.000 |
| always_b2 | -0.519 | 0.453 | 0.109 | 628.5 | 1.000 | 0.078 | 0.922 | 0.000 |
