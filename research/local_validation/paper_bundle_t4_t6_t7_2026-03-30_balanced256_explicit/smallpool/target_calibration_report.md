# T4/T6/T7 Holdout Balanced-256 Explicit smallpool Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.090 | 0.122 | 0.092 | 182.4 | 0.392 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.052 | 0.101 | 0.108 | 160.3 | 0.637 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.081 | 0.022 | 0.130 | 0.022 | 0.009 | -0.008 | 0.029 | 0.029 |
| 4 | -0.077 | 0.020 | 0.125 | 0.020 | 0.013 | -0.003 | 0.024 | 0.024 |
| 8 | -0.066 | 0.013 | 0.114 | 0.014 | 0.024 | 0.008 | 0.013 | 0.013 |
| 16 | -0.066 | 0.015 | 0.116 | 0.016 | 0.024 | 0.007 | 0.013 | 0.014 |
| 24 | -0.062 | 0.016 | 0.113 | 0.019 | 0.028 | 0.009 | 0.010 | 0.012 |
| 32 | -0.057 | 0.013 | 0.108 | 0.015 | 0.033 | 0.014 | 0.004 | 0.007 |
