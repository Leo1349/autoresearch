# Source Composition Report

## Overall Settings

| Targets | Source | Best Unified Policy | Utility | Regret | Best Fixed | Gain vs Fixed | Regret Reduction vs Fixed |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: |
| T1+T2+T4+T5 | S1+S2 | source_composition_two_stage_b0_b1 | -0.070 | 0.114 | always_b0 | 0.002 | 0.002 |
| T1+T2+T4+T5 | S1-only | always_b0 | -0.072 | 0.117 | always_b0 | 0.000 | 0.000 |
| T1+T2+T4+T5 | S2-only | delta_support_guard_b0_b1 | -0.065 | 0.109 | always_b0 | 0.008 | 0.008 |
| T4 | S1+S2 | always_b1 | 0.014 | 0.175 | always_b1 | 0.000 | 0.000 |
| T4 | S1-only | always_b1 | 0.014 | 0.175 | always_b1 | 0.000 | 0.000 |
| T4 | S2-only | delta_threshold_b0_b1 | 0.014 | 0.174 | always_b1 | 0.001 | 0.001 |

## Target Set: `T1+T2+T4+T5`

| Source | Best Unified Policy | Utility | Regret | Delta vs S2-only Utility | Delta vs S2-only Regret |
| --- | --- | ---: | ---: | ---: | ---: |
| S1+S2 | source_composition_two_stage_b0_b1 | -0.070 | 0.114 | -0.005 | 0.005 |
| S1-only | always_b0 | -0.072 | 0.117 | -0.008 | 0.008 |
| S2-only | delta_support_guard_b0_b1 | -0.065 | 0.109 | 0.000 | 0.000 |

| Target | Source | Selected Policy | Selected Utility | Oracle Policy | Oracle Utility | Utility Gap to Env Oracle |
| --- | --- | --- | ---: | --- | ---: | ---: |
| T1 | S1+S2 | source_composition_two_stage_b0_b1 | -0.140 | always_b0 | -0.140 | 0.000 |
| T1 | S1-only | always_b0 | -0.140 | always_b0 | -0.140 | 0.000 |
| T1 | S2-only | delta_support_guard_b0_b1 | -0.146 | always_b0 | -0.140 | 0.006 |
| T2 | S1+S2 | source_composition_two_stage_b0_b1 | 0.095 | always_b0 | 0.096 | 0.002 |
| T2 | S1-only | always_b0 | 0.096 | always_b0 | 0.096 | 0.000 |
| T2 | S2-only | delta_support_guard_b0_b1 | 0.064 | always_b0 | 0.096 | 0.032 |
| T4 | S1+S2 | source_composition_two_stage_b0_b1 | -0.093 | always_b1 | 0.011 | 0.104 |
| T4 | S1-only | always_b0 | -0.104 | always_b1 | 0.011 | 0.115 |
| T4 | S2-only | delta_support_guard_b0_b1 | -0.031 | value_ridge_b0_b1_b2 | 0.014 | 0.045 |
| T5 | S1+S2 | source_composition_two_stage_b0_b1 | -0.140 | always_b0 | -0.140 | 0.000 |
| T5 | S1-only | always_b0 | -0.140 | always_b0 | -0.140 | 0.000 |
| T5 | S2-only | delta_support_guard_b0_b1 | -0.146 | always_b0 | -0.140 | 0.006 |

## Target Set: `T4`

| Source | Best Unified Policy | Utility | Regret | Delta vs S2-only Utility | Delta vs S2-only Regret |
| --- | --- | ---: | ---: | ---: | ---: |
| S1+S2 | always_b1 | 0.014 | 0.175 | -0.001 | 0.001 |
| S1-only | always_b1 | 0.014 | 0.175 | -0.001 | 0.001 |
| S2-only | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.000 | 0.000 |

| Target | Source | Selected Policy | Selected Utility | Oracle Policy | Oracle Utility | Utility Gap to Env Oracle |
| --- | --- | --- | ---: | --- | ---: | ---: |
| T4 | S1+S2 | always_b1 | 0.014 | always_b1 | 0.014 | 0.000 |
| T4 | S1-only | always_b1 | 0.014 | always_b1 | 0.014 | 0.000 |
| T4 | S2-only | delta_threshold_b0_b1 | 0.014 | delta_threshold_b0_b1 | 0.014 | 0.000 |
