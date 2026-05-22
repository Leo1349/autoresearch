# Mixed Targets Mixture Penalty Report

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware\source_target_predictions.jsonl`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| source_composition_two_stage_b0_b1 | -0.069 | 0.099 | 0.109 | 178.1 | 0.448 | 0.442 |

## Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| ---: | ---: | ---: | ---: | ---: | ---: |
| -0.046 | 0.076 | 0.102 | 147.3 | 0.783 | 0.000 |

## Mixture Penalty

| Utility Gap | Regret Gap | Accuracy Gap | Cost Gap |
| ---: | ---: | ---: | ---: |
| 0.023 | 0.023 | -0.008 | -30.8 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 |
| T2 | always_b0 | 0.096 | 0.019 | 0.219 | 122.5 | 0.969 |
| T4 | always_b1 | 0.011 | 0.183 | 0.211 | 200.1 | 0.203 |
| T5 | always_b0 | -0.140 | 0.075 | 0.008 | 148.1 | 0.891 |
| T6 | always_b0 | -0.055 | 0.026 | 0.062 | 117.8 | 0.961 |
