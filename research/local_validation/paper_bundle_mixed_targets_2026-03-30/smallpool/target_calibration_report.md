# Mixed Targets smallpool Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.069 | 0.099 | 0.109 | 178.1 | 0.448 |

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
| 2 | -0.064 | 0.010 | 0.094 | 0.011 | 0.004 | 0.004 | 0.019 | 0.019 |
| 4 | -0.065 | 0.013 | 0.095 | 0.013 | 0.004 | 0.003 | 0.019 | 0.020 |
| 8 | -0.055 | 0.010 | 0.086 | 0.010 | 0.014 | 0.013 | 0.009 | 0.010 |
| 16 | -0.055 | 0.010 | 0.086 | 0.010 | 0.014 | 0.012 | 0.009 | 0.011 |
| 24 | -0.049 | 0.008 | 0.080 | 0.005 | 0.020 | 0.018 | 0.003 | 0.005 |
| 32 | -0.049 | 0.008 | 0.081 | 0.005 | 0.019 | 0.018 | 0.004 | 0.005 |
