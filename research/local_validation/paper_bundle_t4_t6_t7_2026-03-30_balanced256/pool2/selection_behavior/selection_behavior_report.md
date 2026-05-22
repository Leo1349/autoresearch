# T4/T6/T7 Holdout Balanced-256 pool2 Selection Behavior

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`
- Best unified policy: `always_b1`

## k = 2

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b0:0.54, always_b1:0.46 | -0.051 | 0.240 | 0.014 | 0.175 | 0.014 | 0.175 | -0.065 | -0.065 | 0.065 |
| T7 | always_b0:0.88, always_b1:0.12 | -0.169 | 0.104 | -0.203 | 0.139 | -0.163 | 0.099 | 0.034 | 0.034 | 0.005 |

## k = 4

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.64, always_b0:0.36 | -0.031 | 0.219 | 0.014 | 0.175 | 0.014 | 0.175 | -0.044 | -0.044 | 0.044 |
| T7 | always_b0:0.80, always_b1:0.20 | -0.172 | 0.108 | -0.203 | 0.139 | -0.163 | 0.099 | 0.030 | 0.030 | 0.009 |

## k = 8

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.92, always_b0:0.08 | 0.002 | 0.185 | 0.014 | 0.175 | 0.014 | 0.175 | -0.011 | -0.010 | 0.010 |
| T7 | always_b0:0.58, always_b1:0.42 | -0.182 | 0.118 | -0.203 | 0.139 | -0.163 | 0.099 | 0.021 | 0.021 | 0.019 |

## k = 16

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.90, always_b0:0.10 | -0.001 | 0.188 | 0.014 | 0.175 | 0.014 | 0.175 | -0.014 | -0.013 | 0.013 |
| T7 | always_b0:0.80, always_b1:0.20 | -0.173 | 0.110 | -0.203 | 0.139 | -0.163 | 0.099 | 0.030 | 0.029 | 0.011 |

## k = 24

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.88, always_b0:0.12 | -0.003 | 0.190 | 0.014 | 0.175 | 0.014 | 0.175 | -0.016 | -0.015 | 0.015 |
| T7 | always_b0:0.84, always_b1:0.16 | -0.173 | 0.109 | -0.203 | 0.139 | -0.163 | 0.099 | 0.030 | 0.030 | 0.009 |

## k = 32

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.94, always_b0:0.06 | 0.004 | 0.182 | 0.014 | 0.175 | 0.014 | 0.175 | -0.010 | -0.007 | 0.007 |
| T7 | always_b0:0.92, always_b1:0.08 | -0.168 | 0.105 | -0.203 | 0.139 | -0.163 | 0.099 | 0.035 | 0.034 | 0.006 |

