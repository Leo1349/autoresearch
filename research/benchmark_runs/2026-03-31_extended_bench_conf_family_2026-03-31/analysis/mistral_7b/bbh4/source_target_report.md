# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::bbh4::mistral_7b::direct, BENCH::bbh4::mistral_7b::short`
- Test environments: `BENCH::bbh4::mistral_7b::structured`
- Train counts: `{'BENCH::bbh4::mistral_7b::direct': 32, 'BENCH::bbh4::mistral_7b::short': 32}`
- Test counts: `{'BENCH::bbh4::mistral_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | 0.019 | 0.045 | 0.188 | 168.7 | 0.812 | 0.812 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.019 | 0.045 | 0.188 | 168.7 | 0.812 | 0.812 | 0.062 | 0.000 |
| value_ridge_b0_b1_b2 | 0.006 | 0.058 | 0.188 | 181.5 | 0.656 | 0.656 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.010 | 0.074 | 0.188 | 197.5 | 0.438 | 0.438 | 0.062 | 0.000 |
| always_b1 | -0.031 | 0.095 | 0.188 | 218.5 | 1.000 | 0.188 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.031 | 0.095 | 0.188 | 218.5 | 0.188 | 0.188 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | -0.031 | 0.095 | 0.188 | 218.5 | 0.188 | 0.188 | 0.062 | 0.000 |
| group_robust_value_risk_fallback | -0.044 | 0.108 | 0.125 | 168.9 | 0.750 | 0.750 | 0.125 | 0.219 |
| value_risk_fallback | -0.044 | 0.108 | 0.125 | 168.9 | 0.750 | 0.750 | 0.125 | 0.219 |
| always_b0 | -0.149 | 0.212 | 0.000 | 148.8 | 1.000 | 0.750 | 0.250 | 0.000 |
| delta_support_guard_b0_b1 | -0.149 | 0.212 | 0.000 | 148.8 | 0.812 | 0.750 | 0.250 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.149 | 0.212 | 0.000 | 148.8 | 0.750 | 0.750 | 0.250 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.150 | 0.214 | 0.000 | 150.3 | 0.781 | 0.719 | 0.250 | 0.969 |
| always_b2 | -0.418 | 0.481 | 0.188 | 605.1 | 1.000 | 0.062 | 0.938 | 0.000 |

## BENCH::bbh4::mistral_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | 0.019 | 0.045 | 0.188 | 168.7 | 0.812 | 0.812 | 0.062 | 0.000 |
| group_robust_delta_threshold_b0_b1 | 0.019 | 0.045 | 0.188 | 168.7 | 0.812 | 0.812 | 0.062 | 0.000 |
| value_ridge_b0_b1_b2 | 0.006 | 0.058 | 0.188 | 181.5 | 0.656 | 0.656 | 0.062 | 0.000 |
| delta_ridge_b0_b1 | -0.010 | 0.074 | 0.188 | 197.5 | 0.438 | 0.438 | 0.062 | 0.000 |
| always_b1 | -0.031 | 0.095 | 0.188 | 218.5 | 1.000 | 0.188 | 0.062 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.031 | 0.095 | 0.188 | 218.5 | 0.188 | 0.188 | 0.062 | 0.000 |
| prompt_style_rule_b0_b1 | -0.031 | 0.095 | 0.188 | 218.5 | 0.188 | 0.188 | 0.062 | 0.000 |
| group_robust_value_risk_fallback | -0.044 | 0.108 | 0.125 | 168.9 | 0.750 | 0.750 | 0.125 | 0.219 |
| value_risk_fallback | -0.044 | 0.108 | 0.125 | 168.9 | 0.750 | 0.750 | 0.125 | 0.219 |
| always_b0 | -0.149 | 0.212 | 0.000 | 148.8 | 1.000 | 0.750 | 0.250 | 0.000 |
| delta_support_guard_b0_b1 | -0.149 | 0.212 | 0.000 | 148.8 | 0.812 | 0.750 | 0.250 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.149 | 0.212 | 0.000 | 148.8 | 0.750 | 0.750 | 0.250 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.150 | 0.214 | 0.000 | 150.3 | 0.781 | 0.719 | 0.250 | 0.969 |
| always_b2 | -0.418 | 0.481 | 0.188 | 605.1 | 1.000 | 0.062 | 0.938 | 0.000 |
