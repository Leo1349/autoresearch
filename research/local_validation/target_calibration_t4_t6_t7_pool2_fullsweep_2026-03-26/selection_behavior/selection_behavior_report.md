# T4/T6/T7 Pool2 Full-Sweep Selection Behavior

- Input: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_t7_holdout/source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`
- Best unified policy: `always_b1`

## k = 4

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.80, always_b0:0.20 | -0.013 | 0.200 | 0.014 | 0.175 | 0.014 | 0.175 | -0.026 | -0.025 | 0.025 |
| T6 | always_b0:0.90, always_b1:0.10 | -0.070 | 0.035 | -0.119 | 0.084 | -0.064 | 0.029 | 0.049 | 0.049 | 0.006 |
| T7 | always_b0:0.70, always_b1:0.30 | -0.166 | 0.115 | -0.171 | 0.120 | -0.162 | 0.111 | 0.005 | 0.005 | 0.004 |

## k = 8

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:1.00 | 0.013 | 0.175 | 0.014 | 0.175 | 0.014 | 0.175 | -0.001 | -0.000 | 0.000 |
| T6 | always_b0:0.90, always_b1:0.10 | -0.070 | 0.035 | -0.119 | 0.084 | -0.064 | 0.029 | 0.049 | 0.049 | 0.006 |
| T7 | always_b0:0.60, always_b1:0.40 | -0.168 | 0.118 | -0.171 | 0.120 | -0.162 | 0.111 | 0.003 | 0.002 | 0.007 |

## k = 16

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:1.00 | 0.013 | 0.176 | 0.014 | 0.175 | 0.014 | 0.175 | -0.001 | -0.000 | 0.000 |
| T6 | always_b0:0.90, always_b1:0.10 | -0.070 | 0.035 | -0.119 | 0.084 | -0.064 | 0.029 | 0.049 | 0.049 | 0.006 |
| T7 | always_b0:0.70, always_b1:0.30 | -0.168 | 0.121 | -0.171 | 0.120 | -0.162 | 0.111 | 0.003 | -0.001 | 0.010 |

## k = 32

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:1.00 | 0.008 | 0.176 | 0.014 | 0.175 | 0.014 | 0.175 | -0.005 | -0.001 | 0.001 |
| T6 | always_b0:0.90, always_b1:0.10 | -0.070 | 0.035 | -0.119 | 0.084 | -0.064 | 0.029 | 0.049 | 0.048 | 0.007 |
| T7 | always_b0:0.90, always_b1:0.10 | -0.164 | 0.123 | -0.171 | 0.120 | -0.162 | 0.111 | 0.007 | -0.003 | 0.012 |

