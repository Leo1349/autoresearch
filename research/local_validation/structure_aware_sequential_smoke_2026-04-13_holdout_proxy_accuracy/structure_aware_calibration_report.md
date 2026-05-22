# Structure-Aware Sequential Calibration Smoke (holdout accuracy proxy)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced\source_target_predictions.jsonl`
- Mode: `sequential`
- Proxy: `accuracy`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | -0.087 | 0.152 | 0.143 | 229.2 | 0.139 |
| Target-wise oracle split | -0.045 | 0.150 | 0.143 | 188.5 | 0.422 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.045 | 0.150 | 0.042 | 0.002 | 1.000 | 0.842 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | 0.014 | 0.175 | 0.215 | 201.2 | 0.207 |
| T7 | always_b0 | -0.163 | 0.099 | 0.000 | 163.2 | 0.852 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts |
| ---: | --- | --- |
| 8 | `{'always_b1': 2, 'always_b0': 2}` | `{'b1_capture': 4}` |
