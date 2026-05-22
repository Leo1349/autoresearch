# T4/T6/T7 Holdout Balanced-256 pool2 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.087 | 0.152 | 0.143 | 229.2 | 0.139 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.045 | 0.150 | 0.143 | 188.5 | 0.422 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.090 | 0.039 | 0.195 | 0.040 | -0.004 | -0.043 | 0.045 | 0.045 |
| 4 | -0.078 | 0.040 | 0.182 | 0.041 | 0.009 | -0.030 | 0.032 | 0.032 |
| 8 | -0.058 | 0.024 | 0.163 | 0.024 | 0.029 | -0.011 | 0.012 | 0.013 |
| 16 | -0.056 | 0.027 | 0.163 | 0.028 | 0.031 | -0.011 | 0.010 | 0.013 |
| 24 | -0.055 | 0.028 | 0.165 | 0.029 | 0.031 | -0.012 | 0.010 | 0.015 |
| 32 | -0.048 | 0.020 | 0.159 | 0.022 | 0.039 | -0.007 | 0.002 | 0.009 |
