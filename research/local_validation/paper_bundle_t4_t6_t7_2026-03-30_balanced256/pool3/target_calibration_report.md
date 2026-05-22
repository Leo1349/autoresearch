# T4/T6/T7 Holdout Balanced-256 pool3 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_threshold_b0_b1`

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
| 2 | -0.090 | 0.039 | 0.195 | 0.040 | -0.006 | -0.045 | 0.046 | 0.046 |
| 4 | -0.077 | 0.040 | 0.182 | 0.041 | 0.007 | -0.032 | 0.033 | 0.033 |
| 8 | -0.058 | 0.024 | 0.163 | 0.024 | 0.027 | -0.013 | 0.013 | 0.014 |
| 16 | -0.055 | 0.027 | 0.163 | 0.028 | 0.029 | -0.012 | 0.011 | 0.014 |
| 24 | -0.055 | 0.027 | 0.165 | 0.029 | 0.030 | -0.014 | 0.010 | 0.015 |
| 32 | -0.049 | 0.023 | 0.161 | 0.024 | 0.036 | -0.010 | 0.004 | 0.011 |
