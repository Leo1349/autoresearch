# Structure-Aware Sequential Calibration Proxy v2 Remote (mixed budget_agreement)

- Input: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `budget_agreement`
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
| 8 | -0.085 | 0.115 | -0.006 | -0.017 | 0.000 | 0.000 |
| 16 | -0.087 | 0.117 | -0.007 | -0.019 | 0.000 | 0.000 |
| 32 | -0.086 | 0.119 | -0.007 | -0.021 | 0.000 | 0.000 |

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
| 8 | `{'always_b0': 247, 'always_b1': 3}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'margin_threshold': 248, 'max_k_reached': 2}` | `{8: 250}` |
| 16 | `{'always_b0': 249, 'always_b1': 1}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'margin_threshold': 250}` | `{8: 248, 12: 2}` |
| 32 | `{'always_b0': 249, 'always_b1': 1}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'margin_threshold': 250}` | `{8: 248, 12: 2}` |
