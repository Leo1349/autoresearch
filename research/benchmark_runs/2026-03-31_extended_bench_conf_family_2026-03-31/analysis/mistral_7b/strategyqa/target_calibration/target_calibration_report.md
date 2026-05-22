# strategyqa / mistral_7b tiny calibration

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\benchmark_runs\2026-03-31_extended_bench_conf_family_2026-03-31\analysis\mistral_7b\strategyqa\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: | ---: |
| always_b1 | 0.353 | 0.139 | 0.531 | 177.9 | 0.531 |

## Full Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| ---: | ---: | ---: | ---: | ---: |
| 0.353 | 0.139 | 0.531 | 177.9 | 0.531 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BENCH::strategyqa::mistral_7b::structured | always_b1 | 0.353 | 0.139 | 0.531 | 177.9 | 0.531 |

## Calibration Sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Remaining Utility Gap to Oracle | Remaining Regret Gap to Oracle |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.251 | 0.185 | 0.242 | 0.205 | -0.103 | -0.103 | 0.103 | 0.103 |
| 4 | 0.304 | 0.145 | 0.194 | 0.160 | -0.050 | -0.055 | 0.050 | 0.055 |
| 8 | 0.369 | 0.051 | 0.132 | 0.037 | 0.016 | 0.008 | -0.016 | -0.008 |
| 16 | 0.385 | 0.076 | 0.128 | 0.049 | 0.032 | 0.011 | -0.032 | -0.011 |
