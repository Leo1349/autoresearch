# Log-Prob Holdout Legacy Smoke (prompt_complexity)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\local_validation\logprob_holdout_smoke_2026-04-21_legacy\source_target_holdout\source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `prompt_complexity`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | -0.080 | 0.121 | 0.128 | 207.7 | 0.116 |
| Target-wise oracle split | -0.053 | 0.094 | 0.108 | 160.4 | 0.609 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.104 | 0.146 | -0.024 | -0.025 | 0.000 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T6 | always_b0 | -0.064 | 0.029 | 0.055 | 118.6 | 0.957 |
| T7 | always_b0 | -0.163 | 0.061 | 0.000 | 162.6 | 0.719 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b0': 4, 'always_b1': 2}` | `{'b1_capture': 4, 'b0_fallback': 2}` | `{'margin_threshold': 6}` | `{2: 4, 4: 2}` |
