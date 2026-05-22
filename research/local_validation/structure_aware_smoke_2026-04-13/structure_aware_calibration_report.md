# Structure-Aware Tiny Calibration Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_113931_extended_bench\analysis\qwen25_7b\strategyqa\source_target_predictions.jsonl`
- Mode: `tiny`
- Proxy: `utility`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 |
| Target-wise oracle split | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | -0.061 | 0.195 | -0.049 | -0.053 | 0.000 | 0.000 |
| 8 | -0.063 | 0.192 | -0.052 | -0.051 | 0.000 | 0.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::qwen25_7b::structured | always_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts |
| ---: | --- | --- |
| 4 | `{'always_b0': 1, 'always_b1': 1}` | `{'b1_capture': 2}` |
| 8 | `{'always_b0': 1, 'always_b1': 1}` | `{'b1_capture': 2}` |
