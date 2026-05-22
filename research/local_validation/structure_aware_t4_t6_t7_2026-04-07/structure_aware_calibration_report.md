# Structure-Aware Tiny Calibration (T4/T6/T7 holdout)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_s2only_qwen_l256_t4_t6_t7_holdout\source_target_predictions.jsonl`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + tiny target calibration
- Seeds: `0, 1, 2`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | -0.076 | 0.128 | 0.131 | 207.6 | 0.106 |
| Target-wise oracle split | -0.052 | 0.104 | 0.108 | 160.3 | 0.636 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.053 | 0.106 | 0.023 | 0.022 | 0.972 | 0.922 |
| 32 | -0.058 | 0.111 | 0.018 | 0.016 | 0.766 | 0.690 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.162 | 0.111 | 0.000 | 161.9 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts |
| ---: | --- | --- |
| 8 | `{'always_b1': 5, 'always_b0': 4}` | `{'b1_capture': 6, 'b0_fallback': 3}` |
| 32 | `{'always_b1': 4, 'always_b0': 5}` | `{'b1_capture': 6, 'b0_fallback': 3}` |
