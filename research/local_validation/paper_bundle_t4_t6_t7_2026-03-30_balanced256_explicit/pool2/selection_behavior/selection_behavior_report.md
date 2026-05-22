# T4/T6/T7 Holdout Balanced-256 Explicit pool2 Selection Behavior

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`
- Best unified policy: `always_b1`

## k = 2

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b0:0.54, always_b1:0.46 | -0.051 | 0.240 | 0.014 | 0.175 | 0.014 | 0.175 | -0.065 | -0.065 | 0.065 |
| T6 | always_b0:1.00 | -0.064 | 0.029 | -0.119 | 0.084 | -0.064 | 0.029 | 0.055 | 0.055 | 0.000 |
| T7 | always_b0:0.88, always_b1:0.12 | -0.169 | 0.105 | -0.203 | 0.139 | -0.163 | 0.099 | 0.034 | 0.034 | 0.006 |

## k = 4

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.64, always_b0:0.36 | -0.031 | 0.219 | 0.014 | 0.175 | 0.014 | 0.175 | -0.044 | -0.044 | 0.044 |
| T6 | always_b0:0.96, always_b1:0.04 | -0.066 | 0.031 | -0.119 | 0.084 | -0.064 | 0.029 | 0.053 | 0.053 | 0.002 |
| T7 | always_b0:0.74, always_b1:0.26 | -0.175 | 0.111 | -0.203 | 0.139 | -0.163 | 0.099 | 0.028 | 0.028 | 0.011 |

## k = 8

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.92, always_b0:0.08 | 0.002 | 0.185 | 0.014 | 0.175 | 0.014 | 0.175 | -0.011 | -0.010 | 0.010 |
| T6 | always_b0:0.94, always_b1:0.06 | -0.068 | 0.032 | -0.119 | 0.084 | -0.064 | 0.029 | 0.051 | 0.051 | 0.004 |
| T7 | always_b0:0.62, always_b1:0.38 | -0.181 | 0.116 | -0.203 | 0.139 | -0.163 | 0.099 | 0.022 | 0.023 | 0.017 |

## k = 16

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.90, always_b0:0.10 | -0.001 | 0.188 | 0.014 | 0.175 | 0.014 | 0.175 | -0.014 | -0.013 | 0.013 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.065 | 0.030 | -0.119 | 0.084 | -0.064 | 0.029 | 0.054 | 0.054 | 0.002 |
| T7 | always_b0:0.82, always_b1:0.18 | -0.173 | 0.109 | -0.203 | 0.139 | -0.163 | 0.099 | 0.030 | 0.030 | 0.010 |

## k = 24

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.88, always_b0:0.12 | -0.003 | 0.190 | 0.014 | 0.175 | 0.014 | 0.175 | -0.016 | -0.015 | 0.015 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.065 | 0.030 | -0.119 | 0.084 | -0.064 | 0.029 | 0.054 | 0.053 | 0.002 |
| T7 | always_b0:0.90, always_b1:0.10 | -0.169 | 0.105 | -0.203 | 0.139 | -0.163 | 0.099 | 0.034 | 0.034 | 0.006 |

## k = 32

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | always_b1:0.94, always_b0:0.06 | 0.004 | 0.182 | 0.014 | 0.175 | 0.014 | 0.175 | -0.010 | -0.007 | 0.007 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.065 | 0.031 | -0.119 | 0.084 | -0.064 | 0.029 | 0.054 | 0.053 | 0.002 |
| T7 | always_b0:0.88, always_b1:0.12 | -0.170 | 0.105 | -0.203 | 0.139 | -0.163 | 0.099 | 0.033 | 0.034 | 0.006 |

