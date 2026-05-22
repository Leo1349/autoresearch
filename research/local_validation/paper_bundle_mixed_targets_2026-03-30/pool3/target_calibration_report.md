# Mixed Targets pool3 Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_threshold_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.069 | 0.099 | 0.061 | 129.7 | 0.861 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.046 | 0.076 | 0.102 | 147.3 | 0.783 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 |
| T2 | always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 |
| T4 | always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 |
| T5 | always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 |
| T6 | always_b0 | -0.055 | 0.026 | 0.062 | 117.8 | 0.961 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.063 | 0.010 | 0.094 | 0.011 | 0.005 | 0.005 | 0.018 | 0.018 |
| 4 | -0.064 | 0.013 | 0.095 | 0.014 | 0.005 | 0.004 | 0.018 | 0.019 |
| 8 | -0.054 | 0.009 | 0.085 | 0.009 | 0.015 | 0.013 | 0.008 | 0.010 |
| 16 | -0.055 | 0.013 | 0.086 | 0.015 | 0.014 | 0.013 | 0.009 | 0.010 |
| 24 | -0.048 | 0.010 | 0.080 | 0.005 | 0.020 | 0.019 | 0.003 | 0.004 |
| 32 | -0.047 | 0.010 | 0.078 | 0.004 | 0.022 | 0.020 | 0.001 | 0.003 |
