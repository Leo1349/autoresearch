# T4/T6 Small-Pool Target Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.052 | 0.129 | 0.143 | 194.5 | 0.117 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.025 | 0.102 | 0.135 | 159.5 | 0.584 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | -0.049 | 0.023 | 0.125 | 0.024 | 0.003 | 0.003 | 0.025 | 0.024 |
| 8 | -0.038 | 0.012 | 0.114 | 0.012 | 0.014 | 0.015 | 0.013 | 0.013 |
| 16 | -0.039 | 0.014 | 0.116 | 0.013 | 0.013 | 0.013 | 0.014 | 0.014 |
| 32 | -0.034 | 0.013 | 0.109 | 0.012 | 0.018 | 0.020 | 0.009 | 0.007 |
