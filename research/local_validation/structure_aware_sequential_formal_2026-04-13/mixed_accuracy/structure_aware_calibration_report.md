# Structure-Aware Sequential Calibration Formal (mixed accuracy proxy)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `accuracy`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b0) | -0.080 | 0.098 | 0.052 | 131.2 | 0.861 |
| Target-wise oracle split | -0.054 | 0.082 | 0.099 | 152.9 | 0.724 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.097 | 0.126 | -0.017 | -0.028 | 0.000 | 0.000 |
| 16 | -0.095 | 0.126 | -0.016 | -0.028 | 0.000 | 0.000 |
| 32 | -0.093 | 0.126 | -0.014 | -0.028 | 0.000 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0 | -0.149 | 0.072 | 0.000 | 149.1 | 0.891 |
| T2 | always_b0 | 0.024 | 0.020 | 0.156 | 132.7 | 0.961 |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T5 | always_b0 | -0.149 | 0.072 | 0.000 | 149.1 | 0.891 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b1': 247, 'always_b0': 3}` | `{'b1_capture': 231, 'b0_fallback': 19}` | `{'margin_threshold': 248, 'max_k_reached': 2}` | `{2: 236, 8: 4, 6: 4, 4: 6}` |
| 16 | `{'always_b1': 247, 'always_b0': 3}` | `{'b1_capture': 231, 'b0_fallback': 19}` | `{'margin_threshold': 249, 'max_k_reached': 1}` | `{2: 236, 14: 1, 6: 4, 4: 6, 8: 2, 16: 1}` |
| 32 | `{'always_b1': 247, 'always_b0': 3}` | `{'b1_capture': 231, 'b0_fallback': 19}` | `{'margin_threshold': 249, 'max_k_reached': 1}` | `{2: 236, 14: 1, 6: 4, 4: 6, 8: 2, 32: 1}` |
