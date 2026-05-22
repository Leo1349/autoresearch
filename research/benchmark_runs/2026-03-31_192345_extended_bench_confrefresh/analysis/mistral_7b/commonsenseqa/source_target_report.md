# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::commonsenseqa::mistral_7b::direct, BENCH::commonsenseqa::mistral_7b::short`
- Test environments: `BENCH::commonsenseqa::mistral_7b::structured`
- Train counts: `{'BENCH::commonsenseqa::mistral_7b::direct': 32, 'BENCH::commonsenseqa::mistral_7b::short': 32}`
- Test counts: `{'BENCH::commonsenseqa::mistral_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | 0.008 | 0.076 | 0.156 | 148.4 | 0.812 | 0.812 | 0.125 | 0.625 |
| value_risk_fallback | -0.005 | 0.088 | 0.156 | 160.8 | 0.562 | 0.562 | 0.125 | 0.344 |
| value_ridge_b0_b1_b2 | -0.007 | 0.090 | 0.188 | 194.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | -0.031 | 0.114 | 0.156 | 187.0 | 0.188 | 0.094 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.031 | 0.114 | 0.156 | 187.0 | 0.188 | 0.094 | 0.125 | 0.000 |
| delta_ridge_b0_b1 | -0.036 | 0.120 | 0.156 | 192.6 | 0.094 | 0.062 | 0.125 | 0.000 |
| always_b1 | -0.039 | 0.123 | 0.156 | 195.6 | 1.000 | 0.062 | 0.125 | 0.000 |
| prompt_style_rule_b0_b1 | -0.039 | 0.123 | 0.156 | 195.6 | 0.062 | 0.062 | 0.125 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.045 | 0.129 | 0.125 | 170.1 | 0.312 | 0.312 | 0.156 | 0.000 |
| always_b0 | -0.049 | 0.132 | 0.094 | 142.5 | 1.000 | 0.812 | 0.188 | 0.000 |
| delta_support_guard_b0_b1 | -0.049 | 0.132 | 0.094 | 142.5 | 0.938 | 0.812 | 0.188 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.049 | 0.132 | 0.094 | 142.5 | 0.938 | 0.812 | 0.188 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.070 | 0.154 | 0.125 | 194.9 | 0.750 | 0.750 | 0.250 | 0.000 |
| always_b2 | -0.353 | 0.437 | 0.219 | 571.7 | 1.000 | 0.125 | 0.812 | 0.000 |

## BENCH::commonsenseqa::mistral_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| group_robust_value_risk_fallback | 0.008 | 0.076 | 0.156 | 148.4 | 0.812 | 0.812 | 0.125 | 0.625 |
| value_risk_fallback | -0.005 | 0.088 | 0.156 | 160.8 | 0.562 | 0.562 | 0.125 | 0.344 |
| value_ridge_b0_b1_b2 | -0.007 | 0.090 | 0.188 | 194.2 | 0.281 | 0.281 | 0.094 | 0.000 |
| delta_threshold_b0_b1 | -0.031 | 0.114 | 0.156 | 187.0 | 0.188 | 0.094 | 0.125 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.031 | 0.114 | 0.156 | 187.0 | 0.188 | 0.094 | 0.125 | 0.000 |
| delta_ridge_b0_b1 | -0.036 | 0.120 | 0.156 | 192.6 | 0.094 | 0.062 | 0.125 | 0.000 |
| always_b1 | -0.039 | 0.123 | 0.156 | 195.6 | 1.000 | 0.062 | 0.125 | 0.000 |
| prompt_style_rule_b0_b1 | -0.039 | 0.123 | 0.156 | 195.6 | 0.062 | 0.062 | 0.125 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.045 | 0.129 | 0.125 | 170.1 | 0.312 | 0.312 | 0.156 | 0.000 |
| always_b0 | -0.049 | 0.132 | 0.094 | 142.5 | 1.000 | 0.812 | 0.188 | 0.000 |
| delta_support_guard_b0_b1 | -0.049 | 0.132 | 0.094 | 142.5 | 0.938 | 0.812 | 0.188 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.049 | 0.132 | 0.094 | 142.5 | 0.938 | 0.812 | 0.188 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.070 | 0.154 | 0.125 | 194.9 | 0.750 | 0.750 | 0.250 | 0.000 |
| always_b2 | -0.353 | 0.437 | 0.219 | 571.7 | 1.000 | 0.125 | 0.812 | 0.000 |
