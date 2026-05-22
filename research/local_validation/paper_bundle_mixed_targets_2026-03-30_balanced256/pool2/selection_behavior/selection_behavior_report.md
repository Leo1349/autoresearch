# Mixed Targets Balanced-256 pool2 Selection Behavior

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`
- Best unified policy: `always_b0`

## k = 2

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.92, always_b1:0.08 | -0.154 | 0.077 | -0.149 | 0.072 | -0.149 | 0.072 | -0.005 | -0.005 | 0.005 |
| T2 | always_b0:1.00 | 0.024 | 0.020 | 0.024 | 0.020 | 0.024 | 0.020 | 0.001 | 0.000 | -0.000 |
| T4 | always_b0:0.70, always_b1:0.30 | -0.070 | 0.259 | -0.105 | 0.294 | 0.014 | 0.175 | 0.035 | 0.034 | 0.084 |
| T5 | always_b0:0.88, always_b1:0.12 | -0.157 | 0.080 | -0.149 | 0.072 | -0.149 | 0.072 | -0.008 | -0.008 | 0.008 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.065 | 0.030 | -0.064 | 0.029 | -0.064 | 0.029 | -0.001 | -0.001 | 0.001 |

## k = 4

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.88, always_b1:0.12 | -0.157 | 0.080 | -0.149 | 0.072 | -0.149 | 0.072 | -0.008 | -0.008 | 0.008 |
| T2 | always_b0:1.00 | 0.024 | 0.020 | 0.024 | 0.020 | 0.024 | 0.020 | 0.000 | 0.000 | -0.000 |
| T4 | always_b1:0.58, always_b0:0.42 | -0.037 | 0.227 | -0.105 | 0.294 | 0.014 | 0.175 | 0.068 | 0.067 | 0.051 |
| T5 | always_b0:0.78, always_b1:0.22 | -0.163 | 0.086 | -0.149 | 0.072 | -0.149 | 0.072 | -0.014 | -0.014 | 0.014 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.065 | 0.030 | -0.064 | 0.029 | -0.064 | 0.029 | -0.001 | -0.001 | 0.001 |

## k = 8

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.72, always_b1:0.28 | -0.167 | 0.090 | -0.149 | 0.072 | -0.149 | 0.072 | -0.018 | -0.018 | 0.018 |
| T2 | always_b0:1.00 | 0.023 | 0.020 | 0.024 | 0.020 | 0.024 | 0.020 | -0.001 | -0.000 | 0.000 |
| T4 | always_b1:0.90, always_b0:0.10 | 0.002 | 0.188 | -0.105 | 0.294 | 0.014 | 0.175 | 0.106 | 0.106 | 0.012 |
| T5 | always_b0:0.64, always_b1:0.36 | -0.172 | 0.094 | -0.149 | 0.072 | -0.149 | 0.072 | -0.023 | -0.022 | 0.022 |
| T6 | always_b0:0.94, always_b1:0.06 | -0.067 | 0.033 | -0.064 | 0.029 | -0.064 | 0.029 | -0.003 | -0.004 | 0.004 |

## k = 16

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.92, always_b1:0.08 | -0.155 | 0.078 | -0.149 | 0.072 | -0.149 | 0.072 | -0.006 | -0.006 | 0.006 |
| T2 | always_b0:1.00 | 0.023 | 0.020 | 0.024 | 0.020 | 0.024 | 0.020 | -0.001 | -0.000 | 0.000 |
| T4 | always_b1:0.90, always_b0:0.10 | 0.002 | 0.188 | -0.105 | 0.294 | 0.014 | 0.175 | 0.107 | 0.106 | 0.013 |
| T5 | always_b0:0.90, always_b1:0.10 | -0.156 | 0.079 | -0.149 | 0.072 | -0.149 | 0.072 | -0.007 | -0.007 | 0.007 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.066 | 0.030 | -0.064 | 0.029 | -0.064 | 0.029 | -0.002 | -0.001 | 0.001 |

## k = 24

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.94, always_b1:0.06 | -0.154 | 0.077 | -0.149 | 0.072 | -0.149 | 0.072 | -0.005 | -0.005 | 0.005 |
| T2 | always_b0:1.00 | 0.024 | 0.020 | 0.024 | 0.020 | 0.024 | 0.020 | 0.001 | 0.000 | -0.000 |
| T4 | always_b1:0.88, always_b0:0.12 | -0.001 | 0.190 | -0.105 | 0.294 | 0.014 | 0.175 | 0.104 | 0.103 | 0.015 |
| T5 | always_b0:0.96, always_b1:0.04 | -0.152 | 0.074 | -0.149 | 0.072 | -0.149 | 0.072 | -0.003 | -0.002 | 0.002 |
| T6 | always_b0:0.98, always_b1:0.02 | -0.065 | 0.030 | -0.064 | 0.029 | -0.064 | 0.029 | -0.001 | -0.001 | 0.001 |

## k = 32

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.96, always_b1:0.04 | -0.152 | 0.076 | -0.149 | 0.072 | -0.149 | 0.072 | -0.003 | -0.004 | 0.004 |
| T2 | always_b0:1.00 | 0.024 | 0.020 | 0.024 | 0.020 | 0.024 | 0.020 | 0.001 | 0.000 | -0.000 |
| T4 | always_b1:0.98, always_b0:0.02 | 0.012 | 0.177 | -0.105 | 0.294 | 0.014 | 0.175 | 0.117 | 0.116 | 0.002 |
| T5 | always_b0:0.98, always_b1:0.02 | -0.151 | 0.073 | -0.149 | 0.072 | -0.149 | 0.072 | -0.002 | -0.001 | 0.001 |
| T6 | always_b0:1.00 | -0.064 | 0.029 | -0.064 | 0.029 | -0.064 | 0.029 | -0.000 | -0.000 | 0.000 |

