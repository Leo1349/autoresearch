# Mixed Targets Balanced-256 pool3 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_threshold_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.080 | 0.098 | 0.052 | 131.2 | 0.861 |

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
| 2 | -0.080 | 0.015 | 0.109 | 0.016 | -0.000 | -0.011 | 0.026 | 0.027 |
| 4 | -0.073 | 0.015 | 0.102 | 0.016 | 0.006 | -0.004 | 0.020 | 0.020 |
| 8 | -0.067 | 0.012 | 0.096 | 0.012 | 0.013 | 0.002 | 0.013 | 0.014 |
| 16 | -0.061 | 0.010 | 0.091 | 0.010 | 0.019 | 0.007 | 0.007 | 0.009 |
| 24 | -0.060 | 0.011 | 0.091 | 0.012 | 0.020 | 0.006 | 0.006 | 0.010 |
| 32 | -0.056 | 0.007 | 0.088 | 0.007 | 0.024 | 0.010 | 0.002 | 0.006 |
