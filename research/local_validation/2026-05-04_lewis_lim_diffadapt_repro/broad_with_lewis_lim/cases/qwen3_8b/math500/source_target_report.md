# Source-Target Router Report

> Note: This is a fixed source-target protocol: policies are fit on source environments only and then frozen for target evaluation.
> Note: environment-aware routers are intentionally excluded from the main table because they are not deployable under unseen-environment shift.

## Protocol

- Train environments: `BENCH::math500::qwen3_8b::direct, BENCH::math500::qwen3_8b::short`
- Test environments: `BENCH::math500::qwen3_8b::structured`
- Train counts: `{'BENCH::math500::qwen3_8b::direct': 64, 'BENCH::math500::qwen3_8b::short': 64}`
- Test counts: `{'BENCH::math500::qwen3_8b::structured': 64}`

## Overall Target Summary

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.029 | 0.142 | 0.125 | 154.4 | 1.000 | 0.797 | 0.203 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| delta_ridge_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| delta_support_guard_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 1.000 |
| delta_threshold_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| group_robust_value_risk_fallback | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 1.000 |
| value_ridge_b0_b1_b2 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| value_risk_fallback | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.051 | 0.164 | 0.141 | 191.9 | 0.750 | 0.750 | 0.250 | 0.000 |
| always_b1 | -0.063 | 0.175 | 0.188 | 250.4 | 1.000 | 0.094 | 0.141 | 0.000 |
| prompt_style_rule_b0_b1 | -0.063 | 0.175 | 0.188 | 250.4 | 0.094 | 0.094 | 0.141 | 0.000 |
| always_b2 | -0.384 | 0.497 | 0.250 | 634.4 | 1.000 | 0.109 | 0.891 | 0.000 |

## BENCH::math500::qwen3_8b::structured

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Best Enabled Acc | Oracle Match | High Regret | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.029 | 0.142 | 0.125 | 154.4 | 1.000 | 0.797 | 0.203 | 0.000 |
| confidence_early_stop_b0_b1_b2 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| delta_ridge_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| delta_support_guard_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 1.000 |
| delta_threshold_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| difficulty_router_b0_b1_b2 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| group_robust_delta_threshold_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| group_robust_value_risk_fallback | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| lewis_lim_confidence_cot_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 0.000 |
| source_composition_two_stage_b0_b1 | -0.029 | 0.142 | 0.125 | 154.4 | 0.906 | 0.797 | 0.203 | 1.000 |
| value_ridge_b0_b1_b2 | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| value_risk_fallback | -0.029 | 0.142 | 0.125 | 154.4 | 0.797 | 0.797 | 0.203 | 0.000 |
| best_route_bo1_b0_b1_b2 | -0.051 | 0.164 | 0.141 | 191.9 | 0.750 | 0.750 | 0.250 | 0.000 |
| always_b1 | -0.063 | 0.175 | 0.188 | 250.4 | 1.000 | 0.094 | 0.141 | 0.000 |
| prompt_style_rule_b0_b1 | -0.063 | 0.175 | 0.188 | 250.4 | 0.094 | 0.094 | 0.141 | 0.000 |
| always_b2 | -0.384 | 0.497 | 0.250 | 634.4 | 1.000 | 0.109 | 0.891 | 0.000 |
