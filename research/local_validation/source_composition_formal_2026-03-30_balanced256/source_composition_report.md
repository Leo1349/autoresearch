# Source Composition Report

## Overall Settings

| Targets | Source | Best Unified Policy | Utility | Regret | Best Fixed | Gain vs Fixed | Regret Reduction vs Fixed |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: |
| T1+T2+T4+T5 | S1+S2 | delta_support_guard_b0_b1 | -0.071 | 0.102 | always_b0 | 0.013 | 0.013 |
| T1+T2+T4+T5 | S1-only | always_b0 | -0.084 | 0.115 | always_b0 | 0.000 | 0.000 |
| T1+T2+T4+T5 | S2-only | delta_support_guard_b0_b1 | -0.079 | 0.110 | always_b0 | 0.005 | 0.005 |
| T4 | S1+S2 | always_b1 | 0.014 | 0.175 | always_b1 | 0.000 | 0.000 |
| T4 | S1-only | always_b1 | 0.014 | 0.175 | always_b1 | 0.000 | 0.000 |
| T4 | S2-only | delta_threshold_b0_b1 | 0.014 | 0.174 | always_b1 | 0.001 | 0.001 |

## Target Set: `T1+T2+T4+T5`

| Source | Best Unified Policy | Utility | Regret | Delta vs S2-only Utility | Delta vs S2-only Regret |
| --- | --- | ---: | ---: | ---: | ---: |
| S1+S2 | delta_support_guard_b0_b1 | -0.071 | 0.102 | 0.008 | -0.008 |
| S1-only | always_b0 | -0.084 | 0.115 | -0.005 | 0.005 |
| S2-only | delta_support_guard_b0_b1 | -0.079 | 0.110 | 0.000 | 0.000 |

| Target | Source | Selected Policy | Selected Utility | Oracle Policy | Oracle Utility | Utility Gap to Env Oracle |
| --- | --- | --- | ---: | --- | ---: | ---: |
| T1 | S1+S2 | delta_support_guard_b0_b1 | -0.145 | always_b0 | -0.145 | 0.000 |
| T1 | S1-only | always_b0 | -0.145 | always_b0 | -0.145 | 0.000 |
| T1 | S2-only | delta_support_guard_b0_b1 | -0.160 | always_b0 | -0.145 | 0.015 |
| T2 | S1+S2 | delta_support_guard_b0_b1 | 0.023 | always_b0 | 0.060 | 0.037 |
| T2 | S1-only | always_b0 | 0.060 | always_b0 | 0.060 | 0.000 |
| T2 | S2-only | delta_support_guard_b0_b1 | 0.031 | always_b0 | 0.060 | 0.029 |
| T4 | S1+S2 | delta_support_guard_b0_b1 | -0.017 | always_b1 | 0.014 | 0.031 |
| T4 | S1-only | always_b0 | -0.105 | always_b1 | 0.014 | 0.118 |
| T4 | S2-only | delta_support_guard_b0_b1 | -0.026 | delta_threshold_b0_b1 | 0.014 | 0.040 |
| T5 | S1+S2 | delta_support_guard_b0_b1 | -0.145 | always_b0 | -0.145 | 0.000 |
| T5 | S1-only | always_b0 | -0.145 | always_b0 | -0.145 | 0.000 |
| T5 | S2-only | delta_support_guard_b0_b1 | -0.160 | always_b0 | -0.145 | 0.015 |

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
