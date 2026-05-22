# strategyqa / qwen25_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_113931_extended_bench\analysis\qwen25_7b\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.012 | 0.142 | 0.188 | 199.0 | 0.188 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::qwen25_7b::structured | always_b1 | -0.012 | 0.142 | 0.188 | 199.0 | 0.188 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.072 | 0.041 | 0.202 | 0.048 | -0.061 | -0.060 | 0.061 | 0.060 |
| 4 | -0.046 | 0.040 | 0.174 | 0.046 | -0.035 | -0.032 | 0.035 | 0.032 |
| 8 | -0.032 | 0.038 | 0.162 | 0.045 | -0.021 | -0.020 | 0.021 | 0.020 |
| 16 | -0.025 | 0.032 | 0.147 | 0.042 | -0.014 | -0.005 | 0.014 | 0.005 |
