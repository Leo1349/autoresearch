# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::commonsenseqa::phi4_mini::direct, BENCH::commonsenseqa::phi4_mini::short`
- Test environments: `BENCH::commonsenseqa::phi4_mini::structured`
- Train counts: `{'BENCH::commonsenseqa::phi4_mini::direct': 64, 'BENCH::commonsenseqa::phi4_mini::short': 64}`
- Test counts: `{'BENCH::commonsenseqa::phi4_mini::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.129 | 0.187 | 0.000 | 128.8 | 1.000 | 0.688 | 0.312 | 0.000 |
| delta_support_guard_b0_b1 | -0.129 | 0.187 | 0.000 | 128.8 | 0.938 | 0.688 | 0.312 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.129 | 0.187 | 0.000 | 128.8 | 0.688 | 0.688 | 0.312 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.129 | 0.187 | 0.000 | 128.8 | 0.938 | 0.688 | 0.312 | 1.000 |
| best_route_bo1_b0_b1_b2 | -0.157 | 0.215 | 0.062 | 219.4 | 0.094 | 0.094 | 0.250 | 0.000 |
| group_robust_value_risk_fallback | -0.160 | 0.218 | 0.062 | 222.4 | 0.062 | 0.062 | 0.250 | 0.000 |
| value_ridge_b0_b1_b2 | -0.160 | 0.218 | 0.062 | 222.4 | 0.062 | 0.062 | 0.250 | 0.000 |
| value_risk_fallback | -0.160 | 0.218 | 0.062 | 222.4 | 0.062 | 0.062 | 0.250 | 0.000 |
| always_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 1.000 | 0.062 | 0.250 | 0.000 |
| delta_ridge_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| delta_threshold_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| prompt_style_rule_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| always_b2 | -0.328 | 0.386 | 0.281 | 608.8 | 1.000 | 0.250 | 0.750 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.328 | 0.386 | 0.281 | 608.8 | 0.250 | 0.250 | 0.750 | 0.000 |

## BENCH::commonsenseqa::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.129 | 0.187 | 0.000 | 128.8 | 1.000 | 0.688 | 0.312 | 0.000 |
| delta_support_guard_b0_b1 | -0.129 | 0.187 | 0.000 | 128.8 | 0.938 | 0.688 | 0.312 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.129 | 0.187 | 0.000 | 128.8 | 0.688 | 0.688 | 0.312 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.129 | 0.187 | 0.000 | 128.8 | 0.938 | 0.688 | 0.312 | 1.000 |
| best_route_bo1_b0_b1_b2 | -0.157 | 0.215 | 0.062 | 219.4 | 0.094 | 0.094 | 0.250 | 0.000 |
| group_robust_value_risk_fallback | -0.160 | 0.218 | 0.062 | 222.4 | 0.062 | 0.062 | 0.250 | 0.000 |
| value_ridge_b0_b1_b2 | -0.160 | 0.218 | 0.062 | 222.4 | 0.062 | 0.062 | 0.250 | 0.000 |
| value_risk_fallback | -0.160 | 0.218 | 0.062 | 222.4 | 0.062 | 0.062 | 0.250 | 0.000 |
| always_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 1.000 | 0.062 | 0.250 | 0.000 |
| delta_ridge_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| delta_threshold_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| prompt_style_rule_b0_b1 | -0.161 | 0.219 | 0.062 | 223.8 | 0.062 | 0.062 | 0.250 | 0.000 |
| always_b2 | -0.328 | 0.386 | 0.281 | 608.8 | 1.000 | 0.250 | 0.750 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.328 | 0.386 | 0.281 | 608.8 | 0.250 | 0.250 | 0.750 | 0.000 |
