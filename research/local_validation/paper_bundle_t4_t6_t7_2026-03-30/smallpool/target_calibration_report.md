# T4/T6/T7 Holdout smallpool Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_s2only_qwen_l256_t4_t6_t7_holdout\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.075 | 0.126 | 0.100 | 175.2 | 0.381 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.048 | 0.100 | 0.122 | 170.2 | 0.569 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | delta_support_guard_b0_b1 | -0.142 | 0.092 | 0.070 | 212.8 | 0.508 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.078 | 0.022 | 0.130 | 0.022 | -0.003 | -0.003 | 0.030 | 0.030 |
| 4 | -0.072 | 0.017 | 0.123 | 0.018 | 0.003 | 0.004 | 0.024 | 0.023 |
| 8 | -0.062 | 0.009 | 0.114 | 0.009 | 0.013 | 0.013 | 0.014 | 0.014 |
| 16 | -0.062 | 0.011 | 0.115 | 0.011 | 0.013 | 0.011 | 0.014 | 0.016 |
| 24 | -0.054 | 0.009 | 0.110 | 0.008 | 0.021 | 0.017 | 0.006 | 0.010 |
| 32 | -0.056 | 0.010 | 0.110 | 0.008 | 0.019 | 0.016 | 0.007 | 0.011 |
