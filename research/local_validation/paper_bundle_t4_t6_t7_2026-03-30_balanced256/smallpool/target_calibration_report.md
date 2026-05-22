# T4/T6/T7 Holdout Balanced-256 smallpool Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.085 | 0.151 | 0.143 | 227.4 | 0.156 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.045 | 0.149 | 0.143 | 188.0 | 0.424 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.093 | 0.037 | 0.198 | 0.038 | -0.009 | -0.048 | 0.049 | 0.049 |
| 4 | -0.084 | 0.034 | 0.189 | 0.035 | 0.001 | -0.039 | 0.039 | 0.040 |
| 8 | -0.065 | 0.022 | 0.171 | 0.023 | 0.019 | -0.020 | 0.021 | 0.021 |
| 16 | -0.064 | 0.024 | 0.171 | 0.026 | 0.021 | -0.021 | 0.019 | 0.022 |
| 24 | -0.060 | 0.027 | 0.169 | 0.029 | 0.025 | -0.019 | 0.015 | 0.020 |
| 32 | -0.051 | 0.022 | 0.163 | 0.024 | 0.034 | -0.012 | 0.006 | 0.013 |
