# T4/T6/T7 Holdout pool3 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_s2only_qwen_l256_t4_t6_t7_holdout\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_threshold_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.075 | 0.127 | 0.131 | 206.5 | 0.116 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.052 | 0.103 | 0.108 | 160.0 | 0.637 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.215 | 200.4 | 0.211 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.162 | 0.111 | 0.000 | 161.9 | 0.852 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.077 | 0.024 | 0.128 | 0.024 | -0.001 | -0.002 | 0.024 | 0.025 |
| 4 | -0.066 | 0.019 | 0.117 | 0.020 | 0.009 | 0.010 | 0.014 | 0.013 |
| 8 | -0.056 | 0.007 | 0.108 | 0.007 | 0.019 | 0.019 | 0.004 | 0.004 |
| 16 | -0.055 | 0.008 | 0.108 | 0.006 | 0.020 | 0.018 | 0.003 | 0.005 |
| 24 | -0.053 | 0.008 | 0.108 | 0.005 | 0.023 | 0.018 | 0.000 | 0.005 |
| 32 | -0.055 | 0.008 | 0.109 | 0.006 | 0.021 | 0.018 | 0.002 | 0.005 |
