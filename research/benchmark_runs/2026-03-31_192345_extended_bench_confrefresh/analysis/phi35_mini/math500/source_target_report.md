# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::math500::phi35_mini::direct, BENCH::math500::phi35_mini::short`
- Test environments: `BENCH::math500::phi35_mini::structured`
- Train counts: `{'BENCH::math500::phi35_mini::direct': 32, 'BENCH::math500::phi35_mini::short': 32}`
- Test counts: `{'BENCH::math500::phi35_mini::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.184 | 0.000 | 0.000 | 184.0 | 1.000 | 1.000 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.184 | 0.000 | 0.000 | 184.0 | 1.000 | 1.000 | 0.000 | 0.000 |
| delta_support_guard_b0_b1 | -0.184 | 0.000 | 0.000 | 184.0 | 1.000 | 1.000 | 0.000 | 0.531 |
| difficulty_router_b0_b1_b2 | -0.187 | 0.003 | 0.000 | 187.0 | 0.969 | 0.969 | 0.000 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.190 | 0.006 | 0.000 | 190.0 | 0.938 | 0.938 | 0.000 | 0.344 |
| group_robust_value_risk_fallback | -0.190 | 0.006 | 0.000 | 190.0 | 0.938 | 0.938 | 0.000 | 0.094 |
| value_risk_fallback | -0.190 | 0.006 | 0.000 | 190.0 | 0.938 | 0.938 | 0.000 | 0.094 |
| group_robust_delta_threshold_b0_b1 | -0.193 | 0.009 | 0.000 | 193.0 | 0.906 | 0.906 | 0.000 | 0.000 |
| delta_threshold_b0_b1 | -0.196 | 0.012 | 0.000 | 196.0 | 0.875 | 0.875 | 0.000 | 0.000 |
| value_ridge_b0_b1_b2 | -0.199 | 0.015 | 0.000 | 199.0 | 0.844 | 0.844 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.202 | 0.018 | 0.000 | 202.0 | 0.812 | 0.812 | 0.000 | 0.000 |
| always_b1 | -0.280 | 0.096 | 0.000 | 280.0 | 1.000 | 0.000 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.280 | 0.096 | 0.000 | 280.0 | 0.000 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.664 | 0.480 | 0.000 | 664.0 | 1.000 | 0.000 | 1.000 | 0.000 |

## BENCH::math500::phi35_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.184 | 0.000 | 0.000 | 184.0 | 1.000 | 1.000 | 0.000 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.184 | 0.000 | 0.000 | 184.0 | 1.000 | 1.000 | 0.000 | 0.000 |
| delta_support_guard_b0_b1 | -0.184 | 0.000 | 0.000 | 184.0 | 1.000 | 1.000 | 0.000 | 0.531 |
| difficulty_router_b0_b1_b2 | -0.187 | 0.003 | 0.000 | 187.0 | 0.969 | 0.969 | 0.000 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.190 | 0.006 | 0.000 | 190.0 | 0.938 | 0.938 | 0.000 | 0.344 |
| group_robust_value_risk_fallback | -0.190 | 0.006 | 0.000 | 190.0 | 0.938 | 0.938 | 0.000 | 0.094 |
| value_risk_fallback | -0.190 | 0.006 | 0.000 | 190.0 | 0.938 | 0.938 | 0.000 | 0.094 |
| group_robust_delta_threshold_b0_b1 | -0.193 | 0.009 | 0.000 | 193.0 | 0.906 | 0.906 | 0.000 | 0.000 |
| delta_threshold_b0_b1 | -0.196 | 0.012 | 0.000 | 196.0 | 0.875 | 0.875 | 0.000 | 0.000 |
| value_ridge_b0_b1_b2 | -0.199 | 0.015 | 0.000 | 199.0 | 0.844 | 0.844 | 0.000 | 0.000 |
| delta_ridge_b0_b1 | -0.202 | 0.018 | 0.000 | 202.0 | 0.812 | 0.812 | 0.000 | 0.000 |
| always_b1 | -0.280 | 0.096 | 0.000 | 280.0 | 1.000 | 0.000 | 0.000 | 0.000 |
| prompt_style_rule_b0_b1 | -0.280 | 0.096 | 0.000 | 280.0 | 0.000 | 0.000 | 0.000 | 0.000 |
| always_b2 | -0.664 | 0.480 | 0.000 | 664.0 | 1.000 | 0.000 | 1.000 | 0.000 |
