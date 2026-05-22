# Round 14 Qwen3 StrategyQA Full64 Calibration

- Input: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/analysis/qwen3_8b/strategyqa/source_target_predictions.jsonl`
- Mode: `tiny`
- Proxy: `utility`
- Policy pool: `always_b0`, `always_b1`
- Protocol: `leave-one-environment-out` source-aware prior + target calibration
- Seeds: `0, 1, 2, 3, 4, 5, 6, 7, 8, 9`

## Unified vs Oracle

| Method | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (always_b1) | 0.157 | 0.183 | 0.359 | 201.9 | 0.359 |
| Target-wise oracle split | 0.157 | 0.183 | 0.359 | 201.9 | 0.359 |

## Calibration Sweep

| k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 0.134 | 0.208 | -0.023 | -0.025 | 0.000 | 0.000 |
| 8 | 0.170 | 0.182 | 0.012 | 0.001 | 1.000 | 1.000 |
| 16 | 0.173 | 0.184 | 0.016 | -0.001 | 1.000 | 0.000 |
| 32 | 0.180 | 0.181 | 0.022 | 0.002 | 1.000 | 1.000 |

## Per-Environment Oracle Pool-2 Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::qwen3_8b::structured | always_b1 | 0.157 | 0.183 | 0.359 | 201.9 | 0.359 |

## Selection Behavior

| k | Selected Policy Counts | Predicted Target Type Counts | Stop Reason Counts | Used-k Counts |
| ---: | --- | --- | --- | --- |
| 4 | `{'always_b1': 9, 'always_b0': 1}` | `{'b1_capture': 10}` | `{'tiny': 10}` | `{4: 10}` |
| 8 | `{'always_b1': 10}` | `{'b1_capture': 10}` | `{'tiny': 10}` | `{8: 10}` |
| 16 | `{'always_b1': 10}` | `{'b1_capture': 10}` | `{'tiny': 10}` | `{16: 10}` |
| 32 | `{'always_b1': 10}` | `{'b1_capture': 10}` | `{'tiny': 10}` | `{32: 10}` |
