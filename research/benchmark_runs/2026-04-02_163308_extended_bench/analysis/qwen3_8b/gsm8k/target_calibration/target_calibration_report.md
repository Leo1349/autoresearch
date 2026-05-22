# gsm8k / qwen3_8b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\qwen3_8b\gsm8k\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 0.328 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.085 | 0.097 | 0.328 | 243.5 | 0.328 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::gsm8k::qwen3_8b::structured | always_b1 | 0.085 | 0.097 | 0.328 | 243.5 | 0.328 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.036 | 0.112 | 0.218 | 0.119 | -0.121 | -0.121 | 0.121 | 0.121 |
| 4 | -0.010 | 0.112 | 0.197 | 0.123 | -0.095 | -0.100 | 0.095 | 0.100 |
| 8 | 0.098 | 0.017 | 0.093 | 0.008 | 0.013 | 0.004 | -0.013 | -0.004 |
| 16 | 0.090 | 0.034 | 0.091 | 0.010 | 0.005 | 0.006 | -0.005 | -0.006 |
