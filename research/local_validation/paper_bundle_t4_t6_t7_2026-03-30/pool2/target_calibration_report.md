# T4/T6/T7 Holdout pool2 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_s2only_qwen_l256_t4_t6_t7_holdout\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.076 | 0.128 | 0.131 | 207.6 | 0.106 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.052 | 0.104 | 0.108 | 160.3 | 0.636 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.162 | 0.111 | 0.000 | 161.9 | 0.852 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.077 | 0.024 | 0.128 | 0.024 | -0.000 | -0.001 | 0.024 | 0.024 |
| 4 | -0.066 | 0.019 | 0.117 | 0.020 | 0.010 | 0.011 | 0.013 | 0.013 |
| 8 | -0.056 | 0.007 | 0.108 | 0.007 | 0.020 | 0.020 | 0.004 | 0.004 |
| 16 | -0.055 | 0.008 | 0.108 | 0.006 | 0.021 | 0.019 | 0.003 | 0.004 |
| 24 | -0.053 | 0.008 | 0.108 | 0.005 | 0.024 | 0.019 | 0.000 | 0.004 |
| 32 | -0.054 | 0.008 | 0.109 | 0.006 | 0.022 | 0.019 | 0.002 | 0.005 |
