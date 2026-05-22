# Mixed Targets Balanced-256 smallpool Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_support_guard_b0_b1 | -0.075 | 0.093 | 0.081 | 156.5 | 0.640 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.054 | 0.082 | 0.099 | 152.9 | 0.724 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0 | -0.149 | 0.072 | 0.000 | 149.1 | 0.891 |
| T2 | always_b0 | 0.024 | 0.020 | 0.156 | 132.7 | 0.961 |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T5 | always_b0 | -0.149 | 0.072 | 0.000 | 149.1 | 0.891 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.080 | 0.015 | 0.109 | 0.015 | -0.005 | -0.016 | 0.027 | 0.027 |
| 4 | -0.075 | 0.013 | 0.104 | 0.014 | 0.001 | -0.010 | 0.021 | 0.022 |
| 8 | -0.068 | 0.010 | 0.098 | 0.011 | 0.007 | -0.004 | 0.015 | 0.016 |
| 16 | -0.066 | 0.008 | 0.096 | 0.009 | 0.009 | -0.003 | 0.012 | 0.014 |
| 24 | -0.063 | 0.010 | 0.094 | 0.011 | 0.013 | -0.001 | 0.009 | 0.012 |
| 32 | -0.060 | 0.009 | 0.092 | 0.009 | 0.016 | 0.001 | 0.006 | 0.010 |
