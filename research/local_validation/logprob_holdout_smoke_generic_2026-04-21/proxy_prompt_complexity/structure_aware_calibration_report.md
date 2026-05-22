# Log-Prob Holdout Refresh (prompt_complexity)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\local_validation\logprob_holdout_smoke_generic_2026-04-21\source_target_holdout\source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `prompt_complexity`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | -0.076 | 0.128 | 0.131 | 207.6 | 0.106 |
| Target-wise oracle split | -0.052 | 0.104 | 0.108 | 160.3 | 0.636 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.100 | 0.151 | -0.023 | -0.024 | 0.000 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.162 | 0.111 | 0.000 | 161.9 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 2 | `{'always_b0': 6}` | `{'b1_capture': 4, 'b0_fallback': 2}` | `{'margin_threshold': 4, 'max_k_reached': 2}` | `{2: 6}` |
