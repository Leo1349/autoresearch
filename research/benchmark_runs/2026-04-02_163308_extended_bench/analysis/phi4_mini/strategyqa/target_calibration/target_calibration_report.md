# strategyqa / phi4_mini tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\phi4_mini\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.051 | 0.264 | 0.203 | 151.8 | 0.203 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::phi4_mini::structured | always_b1 | 0.051 | 0.264 | 0.203 | 151.8 | 0.203 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.047 | 0.072 | 0.365 | 0.080 | -0.098 | -0.100 | 0.098 | 0.100 |
| 4 | -0.015 | 0.074 | 0.338 | 0.081 | -0.066 | -0.074 | 0.066 | 0.074 |
| 8 | -0.002 | 0.070 | 0.326 | 0.078 | -0.053 | -0.062 | 0.053 | 0.062 |
| 16 | 0.069 | 0.027 | 0.264 | 0.020 | 0.018 | 0.001 | -0.018 | -0.001 |
