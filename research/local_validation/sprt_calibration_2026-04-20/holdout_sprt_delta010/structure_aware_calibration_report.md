# SPRT (delta=0.10, source-calibrated) - Holdout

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
| 8 | -0.080 | 0.129 | 0.017 | 0.001 | 0.387 | 0.027 |
| 16 | -0.079 | 0.129 | 0.018 | 0.001 | 0.408 | 0.024 |
| 32 | -0.078 | 0.129 | 0.020 | 0.001 | 0.445 | 0.036 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b1': 30, 'always_b0': 120}` | `{'b1_capture': 106, 'b0_fallback': 44}` | `{'max_k_reached': 28, 'sprt_accept_h0': 121, 'sprt_accept_h1': 1}` | `{8: 28, 2: 111, 3: 11}` |
| 16 | `{'always_b1': 28, 'always_b0': 122}` | `{'b1_capture': 106, 'b0_fallback': 44}` | `{'max_k_reached': 25, 'sprt_accept_h0': 124, 'sprt_accept_h1': 1}` | `{16: 25, 2: 111, 3: 11, 15: 3}` |
| 32 | `{'always_b1': 26, 'always_b0': 124}` | `{'b1_capture': 106, 'b0_fallback': 44}` | `{'max_k_reached': 19, 'sprt_accept_h0': 128, 'sprt_accept_h1': 3}` | `{32: 20, 2: 111, 3: 11, 15: 3, 22: 1, 23: 3, 25: 1}` |
