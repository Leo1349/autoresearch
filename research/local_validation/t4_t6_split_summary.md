# Source-Target Prediction Summary

- Input files: `1`
- Unified best policy: `delta_threshold_b0_b1`
- Unified best mean utility: `-0.052`
- Weighted best-per-environment mean utility: `-0.025`
- Weighted mixture penalty: `0.027`

## Per-Environment Summary

| Environment | Best Policy | Best Utility | Unified Policy | Unified Utility | Mixture Penalty | Examples |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | delta_threshold_b0_b1 | 0.014 | 0.000 | 256 |
| T6 | always_b0 | -0.064 | delta_threshold_b0_b1 | -0.118 | 0.054 | 256 |

## Policy Ranking

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback | Rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.052 | 0.129 | 0.143 | 194.5 | 0.117 | 0.000 | 512 |
| group_robust_delta_threshold_b0_b1 | -0.052 | 0.129 | 0.143 | 194.5 | 0.117 | 0.000 | 512 |
| always_b1 | -0.053 | 0.129 | 0.143 | 195.2 | 0.111 | 0.000 | 512 |
| delta_ridge_b0_b1 | -0.053 | 0.129 | 0.143 | 195.2 | 0.111 | 0.000 | 512 |
| global_mean_utility | -0.053 | 0.129 | 0.143 | 195.2 | 0.111 | 0.000 | 512 |
| delta_support_guard_b0_b1 | -0.058 | 0.135 | 0.107 | 165.7 | 0.350 | 0.348 | 512 |
| source_composition_two_stage_b0_b1 | -0.058 | 0.135 | 0.107 | 165.7 | 0.350 | 0.348 | 512 |
| group_robust_value_risk_fallback | -0.064 | 0.141 | 0.141 | 204.4 | 0.166 | 0.000 | 512 |
| value_ridge_b0_b1_b2 | -0.064 | 0.141 | 0.141 | 204.4 | 0.166 | 0.000 | 512 |
| value_risk_fallback | -0.064 | 0.141 | 0.141 | 204.4 | 0.166 | 0.000 | 512 |
| always_b0 | -0.084 | 0.161 | 0.031 | 115.6 | 0.779 | 0.000 | 512 |
| prompt_style_rule_b0_b1 | -0.085 | 0.161 | 0.031 | 115.8 | 0.775 | 0.000 | 512 |
| always_b2 | -0.375 | 0.451 | 0.211 | 585.6 | 0.109 | 0.000 | 512 |
