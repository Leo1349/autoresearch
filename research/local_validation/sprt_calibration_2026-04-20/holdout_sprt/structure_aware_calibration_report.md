# SPRT Calibration - Holdout (S2->T4+T6+T7)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`
- Mode: `sprt`
- Proxy: `utility`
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
| 8 | -0.082 | 0.130 | 0.016 | -0.001 | 0.356 | 0.000 |
| 16 | -0.082 | 0.131 | 0.016 | -0.002 | 0.353 | 0.000 |
| 32 | -0.080 | 0.131 | 0.018 | -0.001 | 0.395 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b1': 33, 'always_b0': 117}` | `{'b1_capture': 106, 'b0_fallback': 44}` | `{'max_k_reached': 30, 'sprt_accept_h0': 119, 'sprt_accept_h1': 1}` | `{8: 30, 2: 99, 4: 4, 5: 7, 6: 7, 3: 2, 7: 1}` |
| 16 | `{'always_b1': 30, 'always_b0': 120}` | `{'b1_capture': 106, 'b0_fallback': 44}` | `{'max_k_reached': 29, 'sprt_accept_h0': 120, 'sprt_accept_h1': 1}` | `{16: 29, 2: 99, 4: 4, 11: 1, 5: 7, 6: 7, 3: 2, 7: 1}` |
| 32 | `{'always_b1': 27, 'always_b0': 123}` | `{'b1_capture': 106, 'b0_fallback': 44}` | `{'max_k_reached': 28, 'sprt_accept_h0': 121, 'sprt_accept_h1': 1}` | `{32: 28, 2: 99, 4: 4, 11: 1, 5: 7, 6: 7, 3: 2, 7: 1, 22: 1}` |
