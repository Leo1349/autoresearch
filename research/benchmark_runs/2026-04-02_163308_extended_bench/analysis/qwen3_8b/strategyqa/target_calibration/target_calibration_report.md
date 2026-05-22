# strategyqa / qwen3_8b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-04-02_163308_extended_bench\analysis\qwen3_8b\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.157 | 0.159 | 0.359 | 201.9 | 0.359 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.157 | 0.159 | 0.359 | 201.9 | 0.359 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::qwen3_8b::structured | always_b1 | 0.157 | 0.159 | 0.359 | 201.9 | 0.359 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.075 | 0.119 | 0.239 | 0.123 | -0.082 | -0.081 | 0.082 | 0.081 |
| 4 | 0.134 | 0.081 | 0.186 | 0.086 | -0.023 | -0.027 | 0.023 | 0.027 |
| 8 | 0.170 | 0.011 | 0.159 | 0.012 | 0.012 | 0.000 | -0.012 | -0.000 |
| 16 | 0.173 | 0.023 | 0.157 | 0.017 | 0.016 | 0.002 | -0.016 | -0.002 |
