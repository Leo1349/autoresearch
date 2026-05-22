# gsm8k / gemma3_4b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-03_205446_extended_bench\analysis\gemma3_4b\gsm8k\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.140 | 0.102 | 0.109 | 249.4 | 0.109 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::gsm8k::gemma3_4b::structured | always_b1 | -0.140 | 0.102 | 0.109 | 249.4 | 0.109 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.153 | 0.000 | 0.116 | 0.005 | -0.013 | -0.015 | 0.013 | 0.015 |
| 4 | -0.152 | 0.002 | 0.116 | 0.009 | -0.012 | -0.014 | 0.012 | 0.014 |
| 8 | -0.144 | 0.004 | 0.109 | 0.012 | -0.004 | -0.007 | 0.004 | 0.007 |
| 16 | -0.152 | 0.008 | 0.114 | 0.014 | -0.012 | -0.012 | 0.012 | 0.012 |
