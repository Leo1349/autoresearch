# Structure-Aware Sequential Calibration Proxy v2 Remote (mixed catastrophic_underthinking)

- Input: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `catastrophic_underthinking`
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
| 8 | -0.097 | 0.126 | -0.018 | -0.029 | 0.000 | 0.000 |
| 16 | -0.096 | 0.126 | -0.017 | -0.029 | 0.000 | 0.000 |
| 32 | -0.094 | 0.126 | -0.014 | -0.029 | 0.000 | 0.000 |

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
| 8 | `{'always_b1': 250}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'max_k_reached': 170, 'margin_threshold': 80}` | `{8: 250}` |
| 16 | `{'always_b1': 250}` | `{'b1_capture': 225, 'b0_fallback': 25}` | `{'max_k_reached': 141, 'margin_threshold': 109}` | `{16: 157, 8: 80, 12: 13}` |
| 32 | `{'always_b1': 250}` | `{'b1_capture': 215, 'b0_fallback': 35}` | `{'margin_threshold': 156, 'max_k_reached': 94}` | `{28: 12, 32: 100, 8: 80, 16: 16, 24: 12, 12: 13, 20: 17}` |
