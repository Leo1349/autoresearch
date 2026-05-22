# Structure-Aware Sequential Calibration Prompt-Complexity Proxy (holdout)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `prompt_complexity_agreement`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | -0.097 | 0.130 | 0.118 | 215.9 | 0.098 |
| Target-wise oracle split | -0.053 | 0.101 | 0.108 | 160.6 | 0.636 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.107 | 0.155 | -0.009 | -0.026 | 0.000 | 0.000 |
| 16 | -0.106 | 0.156 | -0.009 | -0.026 | 0.000 | 0.000 |
| 32 | -0.105 | 0.156 | -0.008 | -0.027 | 0.000 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b0': 112, 'always_b1': 38}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 136, 'max_k_reached': 14}` | `{8: 150}` |
| 16 | `{'always_b0': 106, 'always_b1': 44}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 147, 'max_k_reached': 3}` | `{8: 136, 16: 5, 12: 9}` |
| 32 | `{'always_b0': 103, 'always_b1': 47}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 150}` | `{8: 136, 16: 2, 12: 9, 20: 3}` |
