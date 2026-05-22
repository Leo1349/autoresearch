# bbh4 / qwen3_8b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\qwen3_8b\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.253 | 0.127 | 0.484 | 231.8 | 0.438 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.253 | 0.127 | 0.484 | 231.8 | 0.438 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::qwen3_8b::structured | always_b1 | 0.253 | 0.127 | 0.484 | 231.8 | 0.438 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.047 | 0.167 | 0.339 | 0.172 | -0.206 | -0.212 | 0.206 | 0.212 |
| 4 | 0.190 | 0.137 | 0.199 | 0.142 | -0.063 | -0.072 | 0.063 | 0.072 |
| 8 | 0.267 | 0.023 | 0.124 | 0.012 | 0.015 | 0.003 | -0.015 | -0.003 |
| 16 | 0.276 | 0.033 | 0.126 | 0.018 | 0.023 | 0.001 | -0.023 | -0.001 |
