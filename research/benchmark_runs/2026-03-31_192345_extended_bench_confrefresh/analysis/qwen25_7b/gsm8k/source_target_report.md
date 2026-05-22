# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::gsm8k::qwen25_7b::direct, BENCH::gsm8k::qwen25_7b::short`
- Test environments: `BENCH::gsm8k::qwen25_7b::structured`
- Train counts: `{'BENCH::gsm8k::qwen25_7b::direct': 32, 'BENCH::gsm8k::qwen25_7b::short': 32}`
- Test counts: `{'BENCH::gsm8k::qwen25_7b::structured': 32}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.115 | 0.057 | 0.031 | 146.6 | 1.000 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.115 | 0.057 | 0.031 | 146.6 | 0.938 | 0.938 | 0.062 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.140 | 0.081 | 0.094 | 233.6 | 0.156 | 0.156 | 0.000 | 0.094 |
| always_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 1.000 | 0.062 | 0.031 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| delta_ridge_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| value_risk_fallback | -0.340 | 0.281 | 0.031 | 371.6 | 0.500 | 0.500 | 0.500 | 0.500 |
| group_robust_value_risk_fallback | -0.435 | 0.376 | 0.000 | 434.6 | 0.344 | 0.344 | 0.625 | 0.344 |
| value_ridge_b0_b1_b2 | -0.544 | 0.485 | 0.031 | 575.6 | 0.031 | 0.031 | 0.875 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.568 | 0.509 | 0.031 | 599.6 | 0.031 | 0.031 | 0.938 | 0.000 |
| always_b2 | -0.595 | 0.536 | 0.031 | 626.6 | 1.000 | 0.000 | 1.000 | 0.000 |

## BENCH::gsm8k::qwen25_7b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.115 | 0.057 | 0.031 | 146.6 | 1.000 | 0.938 | 0.062 | 0.000 |
| delta_support_guard_b0_b1 | -0.115 | 0.057 | 0.031 | 146.6 | 0.938 | 0.938 | 0.062 | 1.000 |
| source_composition_two_stage_b0_b1 | -0.140 | 0.081 | 0.094 | 233.6 | 0.156 | 0.156 | 0.000 | 0.094 |
| always_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 1.000 | 0.062 | 0.031 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| delta_ridge_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| delta_threshold_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| prompt_style_rule_b0_b1 | -0.180 | 0.121 | 0.062 | 242.6 | 0.062 | 0.062 | 0.031 | 0.000 |
| value_risk_fallback | -0.340 | 0.281 | 0.031 | 371.6 | 0.500 | 0.500 | 0.500 | 0.500 |
| group_robust_value_risk_fallback | -0.435 | 0.376 | 0.000 | 434.6 | 0.344 | 0.344 | 0.625 | 0.344 |
| value_ridge_b0_b1_b2 | -0.544 | 0.485 | 0.031 | 575.6 | 0.031 | 0.031 | 0.875 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.568 | 0.509 | 0.031 | 599.6 | 0.031 | 0.031 | 0.938 | 0.000 |
| always_b2 | -0.595 | 0.536 | 0.031 | 626.6 | 1.000 | 0.000 | 1.000 | 0.000 |
