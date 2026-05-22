# Baseline (S2 -> T4+T6+T7+T8)

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\paper_improvement\2026-04-21_remote_sync\2026-04-21_phase23_analysis\source_target_holdout\source_target_predictions.jsonl`

## Best Unified Policy

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| always_b0 | -0.110 | 0.079 | 0.017 | 126.3 | 0.889 | 0.000 |

## Target-Wise Oracle Split

| Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Fallback |
| ---: | ---: | ---: | ---: | ---: | ---: |
| -0.106 | 0.075 | 0.045 | 150.5 | 0.711 | 0.000 |

## Mixture Penalty

| Utility Gap | Regret Gap | Accuracy Gap | Cost Gap |
| ---: | ---: | ---: | ---: |
| 0.004 | 0.004 | 0.028 | 24.2 |

## Per-Environment Best Policies

| Environment | Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1 | -0.091 | 0.128 | 0.117 | 208.0 | 0.109 |
| T6 | delta_ridge_b0_b1 | -0.062 | 0.026 | 0.059 | 120.1 | 0.945 |
| T7 | always_b0 | -0.163 | 0.107 | 0.000 | 162.6 | 0.848 |
| T8 | always_b0 | -0.108 | 0.038 | 0.004 | 111.4 | 0.941 |
