# bbh4 / phi4_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\phi4_mini\bbh4\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.086 | 0.122 | 0.281 | 195.1 | 0.250 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.086 | 0.122 | 0.281 | 195.1 | 0.250 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::bbh4::phi4_mini::structured | always_b1 | 0.086 | 0.122 | 0.281 | 195.1 | 0.250 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.029 | 0.088 | 0.242 | 0.096 | -0.115 | -0.120 | 0.115 | 0.120 |
| 4 | 0.010 | 0.090 | 0.205 | 0.097 | -0.076 | -0.084 | 0.076 | 0.084 |
| 8 | 0.072 | 0.059 | 0.146 | 0.067 | -0.014 | -0.024 | 0.014 | 0.024 |
| 16 | 0.074 | 0.056 | 0.148 | 0.079 | -0.012 | -0.026 | 0.012 | 0.026 |
