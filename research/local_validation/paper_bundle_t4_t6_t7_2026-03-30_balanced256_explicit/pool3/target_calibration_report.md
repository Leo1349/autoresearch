# T4/T6/T7 Holdout Balanced-256 Explicit pool3 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_threshold_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta_threshold_b0_b1 | -0.096 | 0.128 | 0.118 | 214.4 | 0.112 |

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
| 2 | -0.080 | 0.023 | 0.129 | 0.024 | 0.016 | -0.001 | 0.027 | 0.027 |
| 4 | -0.073 | 0.023 | 0.122 | 0.023 | 0.023 | 0.006 | 0.021 | 0.021 |
| 8 | -0.061 | 0.014 | 0.110 | 0.014 | 0.035 | 0.018 | 0.009 | 0.009 |
| 16 | -0.060 | 0.015 | 0.109 | 0.016 | 0.036 | 0.019 | 0.007 | 0.008 |
| 24 | -0.059 | 0.015 | 0.109 | 0.017 | 0.037 | 0.019 | 0.006 | 0.008 |
| 32 | -0.056 | 0.012 | 0.107 | 0.014 | 0.040 | 0.021 | 0.004 | 0.006 |
