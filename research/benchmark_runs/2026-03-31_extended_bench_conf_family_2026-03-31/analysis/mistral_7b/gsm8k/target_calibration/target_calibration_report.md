# gsm8k / mistral_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\mistral_7b\gsm8k\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.160 | 0.138 | 0.000 | 160.3 | 0.781 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| -0.160 | 0.138 | 0.000 | 160.3 | 0.781 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::gsm8k::mistral_7b::structured | always_b0 | -0.160 | 0.138 | 0.000 | 160.3 | 0.781 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | -0.167 | 0.018 | 0.145 | 0.014 | -0.006 | -0.007 | 0.006 | 0.007 |
| 4 | -0.167 | 0.018 | 0.149 | 0.019 | -0.006 | -0.011 | 0.006 | 0.011 |
| 8 | -0.176 | 0.033 | 0.168 | 0.023 | -0.015 | -0.030 | 0.015 | 0.030 |
| 16 | -0.171 | 0.028 | 0.155 | 0.031 | -0.011 | -0.018 | 0.011 | 0.018 |
