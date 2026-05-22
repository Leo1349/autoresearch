# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::bbh4::phi4_mini::direct, BENCH::bbh4::phi4_mini::short`
- Test environments: `BENCH::bbh4::phi4_mini::structured`
- Train counts: `{'BENCH::bbh4::phi4_mini::direct': 256, 'BENCH::bbh4::phi4_mini::short': 256}`
- Test counts: `{'BENCH::bbh4::phi4_mini::structured': 256}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_ridge_b0_b1 | 0.126 | 0.099 | 0.309 | 182.2 | 0.453 | 0.449 | 0.102 | 0.000 |
| value_ridge_b0_b1_b2 | 0.122 | 0.104 | 0.309 | 186.7 | 0.402 | 0.402 | 0.102 | 0.000 |
| always_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 1.000 | 0.281 | 0.102 | 0.000 |
| prompt_style_rule_b0_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| group_robust_value_risk_fallback | 0.047 | 0.179 | 0.195 | 148.5 | 0.688 | 0.688 | 0.215 | 0.574 |
| value_risk_fallback | 0.047 | 0.179 | 0.195 | 148.5 | 0.688 | 0.688 | 0.215 | 0.574 |
| confidence_early_stop_b0_b1_b2 | -0.043 | 0.269 | 0.141 | 183.6 | 0.156 | 0.156 | 0.270 | 0.000 |
| always_b0 | -0.101 | 0.327 | 0.031 | 132.7 | 1.000 | 0.621 | 0.379 | 0.000 |
| delta_support_guard_b0_b1 | -0.101 | 0.327 | 0.031 | 132.7 | 0.719 | 0.621 | 0.379 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.101 | 0.327 | 0.031 | 132.7 | 0.621 | 0.621 | 0.379 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.101 | 0.327 | 0.031 | 132.7 | 0.719 | 0.621 | 0.379 | 1.000 |
| delta_threshold_b0_b1 | -0.108 | 0.333 | 0.031 | 138.9 | 0.633 | 0.539 | 0.379 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.108 | 0.333 | 0.031 | 138.9 | 0.633 | 0.539 | 0.379 | 0.000 |
| always_b2 | -0.242 | 0.468 | 0.324 | 566.4 | 1.000 | 0.098 | 0.871 | 0.000 |

## BENCH::bbh4::phi4_mini::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_ridge_b0_b1 | 0.126 | 0.099 | 0.309 | 182.2 | 0.453 | 0.449 | 0.102 | 0.000 |
| value_ridge_b0_b1_b2 | 0.122 | 0.104 | 0.309 | 186.7 | 0.402 | 0.402 | 0.102 | 0.000 |
| always_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 1.000 | 0.281 | 0.102 | 0.000 |
| prompt_style_rule_b0_b1 | 0.113 | 0.113 | 0.309 | 195.8 | 0.281 | 0.281 | 0.102 | 0.000 |
| group_robust_value_risk_fallback | 0.047 | 0.179 | 0.195 | 148.5 | 0.688 | 0.688 | 0.215 | 0.574 |
| value_risk_fallback | 0.047 | 0.179 | 0.195 | 148.5 | 0.688 | 0.688 | 0.215 | 0.574 |
| confidence_early_stop_b0_b1_b2 | -0.043 | 0.269 | 0.141 | 183.6 | 0.156 | 0.156 | 0.270 | 0.000 |
| always_b0 | -0.101 | 0.327 | 0.031 | 132.7 | 1.000 | 0.621 | 0.379 | 0.000 |
| delta_support_guard_b0_b1 | -0.101 | 0.327 | 0.031 | 132.7 | 0.719 | 0.621 | 0.379 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.101 | 0.327 | 0.031 | 132.7 | 0.621 | 0.621 | 0.379 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.101 | 0.327 | 0.031 | 132.7 | 0.719 | 0.621 | 0.379 | 1.000 |
| delta_threshold_b0_b1 | -0.108 | 0.333 | 0.031 | 138.9 | 0.633 | 0.539 | 0.379 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.108 | 0.333 | 0.031 | 138.9 | 0.633 | 0.539 | 0.379 | 0.000 |
| always_b2 | -0.242 | 0.468 | 0.324 | 566.4 | 1.000 | 0.098 | 0.871 | 0.000 |
