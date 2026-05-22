# strategyqa / gemma3_4b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-03_205446_extended_bench\analysis\gemma3_4b\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.197 | 0.106 | 0.406 | 209.6 | 0.406 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::gemma3_4b::structured | always_b1 | 0.197 | 0.106 | 0.406 | 209.6 | 0.406 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.160 | 0.091 | 0.139 | 0.097 | -0.037 | -0.034 | 0.037 | 0.034 |
| 4 | 0.158 | 0.091 | 0.141 | 0.101 | -0.038 | -0.035 | 0.038 | 0.035 |
| 8 | 0.194 | 0.020 | 0.106 | 0.007 | -0.003 | 0.000 | 0.003 | -0.000 |
| 16 | 0.186 | 0.028 | 0.111 | 0.012 | -0.010 | -0.005 | 0.010 | 0.005 |
