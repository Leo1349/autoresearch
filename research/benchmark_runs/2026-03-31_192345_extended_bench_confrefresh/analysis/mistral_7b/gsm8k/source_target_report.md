# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::gsm8k::mistral_7b::direct, BENCH::gsm8k::mistral_7b::short`
- Test environments: `BENCH::gsm8k::mistral_7b::structured`
- Train counts: `{'BENCH::gsm8k::mistral_7b::direct': 32, 'BENCH::gsm8k::mistral_7b::short': 32}`
- Test counts: `{'BENCH::gsm8k::mistral_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.160 | 0.138 | 0.000 | 160.3 | 1.000 | 0.781 | 0.219 | 0.000 |
| delta_support_guard_b0_b1 | -0.160 | 0.138 | 0.000 | 160.3 | 0.938 | 0.781 | 0.219 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.163 | 0.141 | 0.000 | 163.3 | 0.750 | 0.750 | 0.219 | 0.000 |
| always_b1 | -0.194 | 0.171 | 0.062 | 256.3 | 1.000 | 0.062 | 0.156 | 0.000 |
| prompt_style_rule_b0_b1 | -0.194 | 0.171 | 0.062 | 256.3 | 0.062 | 0.062 | 0.156 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.199 | 0.177 | 0.000 | 199.3 | 0.438 | 0.438 | 0.219 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.201 | 0.179 | 0.031 | 232.3 | 0.250 | 0.219 | 0.188 | 0.094 |
| group_robust_value_risk_fallback | -0.204 | 0.182 | 0.031 | 235.3 | 0.188 | 0.188 | 0.188 | 0.094 |
| value_risk_fallback | -0.204 | 0.182 | 0.031 | 235.3 | 0.188 | 0.188 | 0.188 | 0.094 |
| delta_threshold_b0_b1 | -0.210 | 0.188 | 0.031 | 241.3 | 0.156 | 0.125 | 0.188 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.210 | 0.188 | 0.031 | 241.3 | 0.156 | 0.125 | 0.188 | 0.000 |
| delta_ridge_b0_b1 | -0.213 | 0.191 | 0.031 | 244.3 | 0.125 | 0.094 | 0.188 | 0.000 |
| value_ridge_b0_b1_b2 | -0.213 | 0.191 | 0.031 | 244.3 | 0.094 | 0.094 | 0.188 | 0.000 |
| always_b2 | -0.484 | 0.462 | 0.156 | 640.3 | 1.000 | 0.156 | 0.844 | 0.000 |

## BENCH::gsm8k::mistral_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.160 | 0.138 | 0.000 | 160.3 | 1.000 | 0.781 | 0.219 | 0.000 |
| delta_support_guard_b0_b1 | -0.160 | 0.138 | 0.000 | 160.3 | 0.938 | 0.781 | 0.219 | 1.000 |
| difficulty_router_b0_b1_b2 | -0.163 | 0.141 | 0.000 | 163.3 | 0.750 | 0.750 | 0.219 | 0.000 |
| always_b1 | -0.194 | 0.171 | 0.062 | 256.3 | 1.000 | 0.062 | 0.156 | 0.000 |
| prompt_style_rule_b0_b1 | -0.194 | 0.171 | 0.062 | 256.3 | 0.062 | 0.062 | 0.156 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.199 | 0.177 | 0.000 | 199.3 | 0.438 | 0.438 | 0.219 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.201 | 0.179 | 0.031 | 232.3 | 0.250 | 0.219 | 0.188 | 0.094 |
| group_robust_value_risk_fallback | -0.204 | 0.182 | 0.031 | 235.3 | 0.188 | 0.188 | 0.188 | 0.094 |
| value_risk_fallback | -0.204 | 0.182 | 0.031 | 235.3 | 0.188 | 0.188 | 0.188 | 0.094 |
| delta_threshold_b0_b1 | -0.210 | 0.188 | 0.031 | 241.3 | 0.156 | 0.125 | 0.188 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.210 | 0.188 | 0.031 | 241.3 | 0.156 | 0.125 | 0.188 | 0.000 |
| delta_ridge_b0_b1 | -0.213 | 0.191 | 0.031 | 244.3 | 0.125 | 0.094 | 0.188 | 0.000 |
| value_ridge_b0_b1_b2 | -0.213 | 0.191 | 0.031 | 244.3 | 0.094 | 0.094 | 0.188 | 0.000 |
| always_b2 | -0.484 | 0.462 | 0.156 | 640.3 | 1.000 | 0.156 | 0.844 | 0.000 |
