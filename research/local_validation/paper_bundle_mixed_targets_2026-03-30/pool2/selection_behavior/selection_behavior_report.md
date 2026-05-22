# Mixed Targets pool2 Selection Behavior

- Input: `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\research\router_baselines\2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware\source_target_predictions.jsonl`
- Candidate policies: `always_b0, always_b1`
- Best unified policy: `always_b0`

## k = 2

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.90, always_b1:0.10 | -0.147 | 0.081 | -0.140 | 0.075 | -0.140 | 0.075 | -0.006 | -0.006 | 0.006 |
| T2 | always_b0:1.00 | 0.097 | 0.020 | 0.096 | 0.019 | 0.096 | 0.019 | 0.000 | -0.000 | 0.000 |
| T4 | always_b0:0.60, always_b1:0.40 | -0.060 | 0.254 | -0.104 | 0.298 | 0.011 | 0.183 | 0.044 | 0.044 | 0.071 |
| T5 | always_b0:0.80, always_b1:0.20 | -0.153 | 0.087 | -0.140 | 0.075 | -0.140 | 0.075 | -0.013 | -0.012 | 0.012 |
| T6 | always_b0:1.00 | -0.054 | 0.027 | -0.055 | 0.026 | -0.055 | 0.026 | 0.001 | -0.000 | 0.000 |

## k = 4

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.90, always_b1:0.10 | -0.147 | 0.081 | -0.140 | 0.075 | -0.140 | 0.075 | -0.007 | -0.006 | 0.006 |
| T2 | always_b0:0.90, always_b1:0.10 | 0.088 | 0.028 | 0.096 | 0.019 | 0.096 | 0.019 | -0.008 | -0.009 | 0.009 |
| T4 | always_b0:0.50, always_b1:0.50 | -0.049 | 0.244 | -0.104 | 0.298 | 0.011 | 0.183 | 0.055 | 0.054 | 0.061 |
| T5 | always_b0:0.80, always_b1:0.20 | -0.154 | 0.087 | -0.140 | 0.075 | -0.140 | 0.075 | -0.013 | -0.013 | 0.013 |
| T6 | always_b0:0.90, always_b1:0.10 | -0.060 | 0.033 | -0.055 | 0.026 | -0.055 | 0.026 | -0.004 | -0.006 | 0.006 |

## k = 8

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.90, always_b1:0.10 | -0.147 | 0.082 | -0.140 | 0.075 | -0.140 | 0.075 | -0.007 | -0.007 | 0.007 |
| T2 | always_b0:0.90, always_b1:0.10 | 0.089 | 0.029 | 0.096 | 0.019 | 0.096 | 0.019 | -0.008 | -0.009 | 0.009 |
| T4 | always_b1:0.90, always_b0:0.10 | 0.001 | 0.194 | -0.104 | 0.298 | 0.011 | 0.183 | 0.105 | 0.103 | 0.012 |
| T5 | always_b0:0.80, always_b1:0.20 | -0.154 | 0.088 | -0.140 | 0.075 | -0.140 | 0.075 | -0.014 | -0.013 | 0.013 |
| T6 | always_b0:0.90, always_b1:0.10 | -0.059 | 0.033 | -0.055 | 0.026 | -0.055 | 0.026 | -0.004 | -0.007 | 0.007 |

## k = 16

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.90, always_b1:0.10 | -0.148 | 0.083 | -0.140 | 0.075 | -0.140 | 0.075 | -0.008 | -0.008 | 0.008 |
| T2 | always_b0:1.00 | 0.092 | 0.019 | 0.096 | 0.019 | 0.096 | 0.019 | -0.005 | 0.000 | -0.000 |
| T4 | always_b1:0.80, always_b0:0.20 | -0.011 | 0.211 | -0.104 | 0.298 | 0.011 | 0.183 | 0.093 | 0.087 | 0.028 |
| T5 | always_b0:0.80, always_b1:0.20 | -0.154 | 0.090 | -0.140 | 0.075 | -0.140 | 0.075 | -0.014 | -0.015 | 0.015 |
| T6 | always_b0:1.00 | -0.052 | 0.028 | -0.055 | 0.026 | -0.055 | 0.026 | 0.003 | -0.001 | 0.001 |

## k = 24

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.90, always_b1:0.10 | -0.149 | 0.081 | -0.140 | 0.075 | -0.140 | 0.075 | -0.009 | -0.007 | 0.007 |
| T2 | always_b0:1.00 | 0.093 | 0.018 | 0.096 | 0.019 | 0.096 | 0.019 | -0.003 | 0.002 | -0.002 |
| T4 | always_b1:1.00 | 0.013 | 0.186 | -0.104 | 0.298 | 0.011 | 0.183 | 0.117 | 0.112 | 0.003 |
| T5 | always_b0:0.90, always_b1:0.10 | -0.148 | 0.085 | -0.140 | 0.075 | -0.140 | 0.075 | -0.007 | -0.011 | 0.011 |
| T6 | always_b0:1.00 | -0.051 | 0.027 | -0.055 | 0.026 | -0.055 | 0.026 | 0.004 | -0.001 | 0.001 |

## k = 32

| Environment | Selected Policy Frequency | Cal Utility | Cal Regret | Unified Utility | Unified Regret | Oracle Utility | Oracle Regret | Utility Gain | Regret Reduction | Remaining Regret Gap |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T1 | always_b0:0.90, always_b1:0.10 | -0.150 | 0.084 | -0.140 | 0.075 | -0.140 | 0.075 | -0.009 | -0.009 | 0.009 |
| T2 | always_b0:1.00 | 0.085 | 0.018 | 0.096 | 0.019 | 0.096 | 0.019 | -0.011 | 0.001 | -0.001 |
| T4 | always_b1:1.00 | 0.015 | 0.185 | -0.104 | 0.298 | 0.011 | 0.183 | 0.120 | 0.113 | 0.002 |
| T5 | always_b0:1.00 | -0.139 | 0.079 | -0.140 | 0.075 | -0.140 | 0.075 | 0.001 | -0.004 | 0.004 |
| T6 | always_b0:1.00 | -0.045 | 0.026 | -0.055 | 0.026 | -0.055 | 0.026 | 0.010 | -0.000 | 0.000 |

