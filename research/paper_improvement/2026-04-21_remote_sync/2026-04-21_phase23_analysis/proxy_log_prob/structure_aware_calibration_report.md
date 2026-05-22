# Paper Improvement Holdout Refresh (log_prob)

- Input: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/paper_improvement/2026-04-21_phase23_analysis/source_target_holdout/source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `log_prob`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b0) | -0.110 | 0.079 | 0.017 | 126.3 | 0.889 |
| Target-wise oracle split | -0.106 | 0.075 | 0.044 | 150.2 | 0.714 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.139 | 0.108 | -0.029 | -0.029 | 0.000 | 0.000 |
| 4 | -0.139 | 0.108 | -0.029 | -0.029 | 0.000 | 0.000 |
| 8 | -0.139 | 0.108 | -0.030 | -0.030 | 0.000 | 0.000 |
| 16 | -0.139 | 0.108 | -0.029 | -0.030 | 0.000 | 0.000 |
| 24 | -0.139 | 0.108 | -0.029 | -0.030 | 0.000 | 0.000 |
| 32 | -0.139 | 0.109 | -0.029 | -0.030 | 0.000 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | -0.091 | 0.128 | 0.117 | 208.0 | 0.109 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 |
| T8 | always_b0 | -0.108 | 0.038 | 0.004 | 111.4 | 0.941 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 2 | `{'always_b1': 188, 'always_b0': 12}` | `{'b1_capture': 158, 'b0_fallback': 42}` | `{'margin_threshold': 190, 'confidence_threshold': 3, 'max_k_reached': 7}` | `{2: 200}` |
| 4 | `{'always_b1': 190, 'always_b0': 10}` | `{'b1_capture': 155, 'b0_fallback': 45}` | `{'margin_threshold': 194, 'confidence_threshold': 3, 'max_k_reached': 3}` | `{2: 193, 4: 7}` |
| 8 | `{'always_b1': 191, 'always_b0': 9}` | `{'b1_capture': 155, 'b0_fallback': 45}` | `{'margin_threshold': 195, 'confidence_threshold': 3, 'max_k_reached': 2}` | `{2: 193, 8: 3, 4: 4}` |
| 16 | `{'always_b1': 191, 'always_b0': 9}` | `{'b1_capture': 155, 'b0_fallback': 45}` | `{'margin_threshold': 196, 'confidence_threshold': 3, 'max_k_reached': 1}` | `{2: 193, 12: 1, 16: 1, 4: 4, 8: 1}` |
| 24 | `{'always_b1': 191, 'always_b0': 9}` | `{'b1_capture': 155, 'b0_fallback': 45}` | `{'margin_threshold': 197, 'confidence_threshold': 3}` | `{2: 193, 12: 1, 22: 1, 4: 4, 8: 1}` |
| 32 | `{'always_b1': 191, 'always_b0': 9}` | `{'b1_capture': 155, 'b0_fallback': 45}` | `{'margin_threshold': 197, 'confidence_threshold': 3}` | `{2: 193, 12: 1, 22: 1, 4: 4, 8: 1}` |
