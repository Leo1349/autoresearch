# SPRT Calibration - Mixed Target

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`
- Mode: `sprt`
- Proxy: `utility`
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
| 8 | -0.080 | 0.109 | -0.001 | -0.011 | 0.000 | 0.000 |
| 16 | -0.080 | 0.110 | -0.000 | -0.012 | 0.000 | 0.000 |
| 32 | -0.078 | 0.111 | 0.001 | -0.013 | 0.045 | 0.000 |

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
| 8 | `{'always_b0': 221, 'always_b1': 29}` | `{'b1_capture': 229, 'b0_fallback': 21}` | `{'sprt_accept_h0': 224, 'max_k_reached': 24, 'sprt_accept_h1': 2}` | `{2: 199, 8: 24, 5: 10, 7: 3, 3: 5, 4: 2, 6: 7}` |
| 16 | `{'always_b0': 232, 'always_b1': 18}` | `{'b1_capture': 229, 'b0_fallback': 21}` | `{'sprt_accept_h0': 224, 'max_k_reached': 24, 'sprt_accept_h1': 2}` | `{2: 199, 16: 24, 5: 10, 7: 3, 3: 5, 4: 2, 6: 7}` |
| 32 | `{'always_b0': 230, 'always_b1': 20}` | `{'b1_capture': 229, 'b0_fallback': 21}` | `{'sprt_accept_h0': 224, 'max_k_reached': 24, 'sprt_accept_h1': 2}` | `{2: 199, 32: 24, 5: 10, 7: 3, 3: 5, 4: 2, 6: 7}` |
