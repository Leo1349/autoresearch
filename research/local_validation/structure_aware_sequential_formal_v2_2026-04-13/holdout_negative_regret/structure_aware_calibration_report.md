# Structure-Aware Sequential Calibration Formal v2 (holdout negative_regret proxy)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `negative_regret`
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
| 8 | -0.061 | 0.110 | 0.036 | 0.019 | 0.805 | 0.691 |
| 16 | -0.059 | 0.109 | 0.038 | 0.020 | 0.850 | 0.726 |
| 32 | -0.057 | 0.108 | 0.040 | 0.021 | 0.894 | 0.750 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b1': 68, 'always_b0': 82}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 138, 'max_k_reached': 11, 'confidence_threshold': 1}` | `{8: 150}` |
| 16 | `{'always_b1': 60, 'always_b0': 90}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 148, 'confidence_threshold': 1, 'max_k_reached': 1}` | `{8: 139, 12: 2, 16: 9}` |
| 32 | `{'always_b1': 59, 'always_b0': 91}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 149, 'confidence_threshold': 1}` | `{8: 139, 12: 2, 16: 8, 32: 1}` |
