# strategyqa / qwen3_8b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-27_105325_extended_bench\analysis\qwen3_8b\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.224 | 0.171 | 0.426 | 201.5 | 0.406 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::qwen3_8b::structured | always_b1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.406 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.161 | 0.124 | 0.233 | 0.125 | -0.063 | -0.063 | 0.063 | 0.063 |
| 4 | 0.193 | 0.093 | 0.202 | 0.094 | -0.031 | -0.032 | 0.031 | 0.032 |
| 8 | 0.224 | 0.006 | 0.171 | 0.003 | -0.000 | 0.000 | 0.000 | -0.000 |
| 16 | 0.227 | 0.007 | 0.170 | 0.003 | 0.003 | 0.000 | -0.003 | -0.000 |
