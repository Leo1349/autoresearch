# Appendix Tables

## A1. Environment Inventory

| Env | Groups | Oracle b0 | Oracle b1 | Oracle b2 | u(b0) | u(b1) | u(b2) | Δu(b1-b0) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S1 | 256 | 0.891 | 0.070 | 0.039 | 0.167 | 0.152 | -0.191 | -0.015 |
| S2 | 256 | 0.375 | 0.434 | 0.191 | -0.127 | 0.225 | -0.013 | 0.352 |
| T1 | 256 | 0.891 | 0.043 | 0.066 | -0.145 | -0.202 | -0.547 | -0.057 |
| T2 | 256 | 0.965 | 0.004 | 0.031 | 0.060 | -0.025 | -0.395 | -0.085 |
| T4 | 256 | 0.602 | 0.207 | 0.191 | -0.105 | 0.014 | -0.241 | 0.118 |
| T5 | 256 | 0.891 | 0.043 | 0.066 | -0.145 | -0.202 | -0.547 | -0.057 |
| T6 | 256 | 0.957 | 0.016 | 0.027 | -0.064 | -0.119 | -0.508 | -0.055 |
| T7 | 256 | 0.852 | 0.070 | 0.078 | -0.163 | -0.187 | -0.513 | -0.024 |

## A2. Source Composition

| Targets | Source | Best Policy | Utility | Regret | Gain vs Fixed | Regret Reduction vs Fixed |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| T1+T2+T4+T5 | S1+S2 | delta_support_guard_b0_b1 | -0.071 | 0.102 | 0.013 | 0.013 |
| T1+T2+T4+T5 | S1-only | always_b0 | -0.084 | 0.115 | 0.000 | 0.000 |
| T1+T2+T4+T5 | S2-only | delta_support_guard_b0_b1 | -0.079 | 0.110 | 0.005 | 0.005 |
| T4 | S1+S2 | always_b1 | 0.014 | 0.175 | 0.000 | 0.000 |
| T4 | S1-only | always_b1 | 0.014 | 0.175 | 0.000 | 0.000 |
| T4 | S2-only | delta_threshold_b0_b1 | 0.014 | 0.174 | 0.001 | 0.001 |

## A3. Bootstrap / Significance

| Section | Setting | Metric | Mean | 95% CI | p-value |
| --- | --- | --- | ---: | --- | ---: |
| mixture_penalty | holdout | utility_gap | 0.026 | [0.012, 0.040] | 0.0003 |
| mixture_penalty | holdout | regret_gap | 0.026 | [0.012, 0.040] | 0.0002 |
| mixture_penalty | mixed | utility_gap | 0.023 | [0.013, 0.033] | 0.0000 |
| mixture_penalty | mixed | regret_gap | 0.023 | [0.013, 0.032] | 0.0000 |
| calibration | holdout_pool2 | k=2_utility_gain | 0.018 | [0.011, 0.024] | 0.0000 |
| calibration | holdout_pool2 | k=2_regret_reduction | 0.001 | [-0.006, 0.008] | 0.7697 |
| calibration | holdout_pool2 | k=4_utility_gain | 0.024 | [0.018, 0.030] | 0.0000 |
| calibration | holdout_pool2 | k=4_regret_reduction | 0.007 | [0.001, 0.014] | 0.0300 |
| calibration | holdout_pool2 | k=8_utility_gain | 0.036 | [0.032, 0.040] | 0.0000 |
| calibration | holdout_pool2 | k=8_regret_reduction | 0.019 | [0.015, 0.023] | 0.0000 |
| calibration | holdout_pool2 | k=16_utility_gain | 0.038 | [0.034, 0.042] | 0.0000 |
| calibration | holdout_pool2 | k=16_regret_reduction | 0.021 | [0.015, 0.025] | 0.0000 |
| calibration | holdout_pool2 | k=24_utility_gain | 0.039 | [0.034, 0.043] | 0.0000 |
| calibration | holdout_pool2 | k=24_regret_reduction | 0.020 | [0.015, 0.025] | 0.0000 |
| calibration | holdout_pool2 | k=32_utility_gain | 0.042 | [0.038, 0.045] | 0.0000 |
| calibration | holdout_pool2 | k=32_regret_reduction | 0.023 | [0.019, 0.027] | 0.0000 |
| calibration | mixed_pool2 | k=2_utility_gain | 0.000 | [-0.004, 0.005] | 0.9287 |
| calibration | mixed_pool2 | k=2_regret_reduction | -0.010 | [-0.015, -0.006] | 0.0001 |
| calibration | mixed_pool2 | k=4_utility_gain | 0.008 | [0.004, 0.013] | 0.0012 |
| calibration | mixed_pool2 | k=4_regret_reduction | -0.002 | [-0.007, 0.002] | 0.3430 |
| calibration | mixed_pool2 | k=8_utility_gain | 0.016 | [0.012, 0.020] | 0.0000 |
| calibration | mixed_pool2 | k=8_regret_reduction | 0.005 | [0.002, 0.009] | 0.0052 |
| calibration | mixed_pool2 | k=16_utility_gain | 0.021 | [0.018, 0.024] | 0.0000 |
| calibration | mixed_pool2 | k=16_regret_reduction | 0.009 | [0.006, 0.013] | 0.0000 |
| calibration | mixed_pool2 | k=24_utility_gain | 0.022 | [0.019, 0.025] | 0.0000 |
| calibration | mixed_pool2 | k=24_regret_reduction | 0.009 | [0.005, 0.012] | 0.0001 |
| calibration | mixed_pool2 | k=32_utility_gain | 0.027 | [0.025, 0.029] | 0.0000 |
| calibration | mixed_pool2 | k=32_regret_reduction | 0.013 | [0.011, 0.014] | 0.0000 |

## A4. Calibration Seed Sweep

| Setting | K | Utility (mean±std) | Regret (mean±std) | Utility Gain | Regret Reduction |
| --- | ---: | --- | --- | ---: | ---: |
| holdout_pool2 | 2 | -0.080 ± 0.023 | 0.129 ± 0.024 | 0.018 | 0.001 |
| holdout_pool2 | 4 | -0.073 ± 0.023 | 0.122 ± 0.023 | 0.024 | 0.007 |
| holdout_pool2 | 8 | -0.061 ± 0.014 | 0.110 ± 0.014 | 0.036 | 0.019 |
| holdout_pool2 | 16 | -0.059 ± 0.015 | 0.109 ± 0.016 | 0.038 | 0.021 |
| holdout_pool2 | 24 | -0.059 ± 0.015 | 0.109 ± 0.017 | 0.039 | 0.020 |
| holdout_pool2 | 32 | -0.055 ± 0.013 | 0.106 ± 0.014 | 0.042 | 0.023 |
| mixed_pool2 | 2 | -0.079 ± 0.016 | 0.108 ± 0.017 | 0.000 | -0.010 |
| mixed_pool2 | 4 | -0.071 ± 0.016 | 0.100 ± 0.017 | 0.008 | -0.002 |
| mixed_pool2 | 8 | -0.063 ± 0.013 | 0.092 ± 0.013 | 0.016 | 0.005 |
| mixed_pool2 | 16 | -0.058 ± 0.012 | 0.088 ± 0.012 | 0.021 | 0.009 |
| mixed_pool2 | 24 | -0.057 ± 0.013 | 0.089 ± 0.014 | 0.022 | 0.009 |
| mixed_pool2 | 32 | -0.052 ± 0.007 | 0.085 ± 0.007 | 0.027 | 0.013 |

## A5. Selection Behavior at K=8/32

| Setting | K | Env | freq(b0) | freq(b1) | Gain vs Unified | Regret Reduction | Oracle | Unified |
| --- | ---: | --- | ---: | ---: | ---: | ---: | --- | --- |
| holdout_pool2 | 8 | T4 | 0.080 | 0.920 | -0.011 | -0.010 | always_b1 | always_b1 |
| holdout_pool2 | 8 | T6 | 0.940 | 0.060 | 0.051 | 0.051 | always_b0 | always_b1 |
| holdout_pool2 | 8 | T7 | 0.620 | 0.380 | 0.022 | 0.023 | always_b0 | always_b1 |
| holdout_pool2 | 32 | T4 | 0.060 | 0.940 | -0.010 | -0.007 | always_b1 | always_b1 |
| holdout_pool2 | 32 | T6 | 0.980 | 0.020 | 0.054 | 0.053 | always_b0 | always_b1 |
| holdout_pool2 | 32 | T7 | 0.880 | 0.120 | 0.033 | 0.034 | always_b0 | always_b1 |
| mixed_pool2 | 8 | T1 | 0.720 | 0.280 | -0.018 | -0.018 | always_b0 | always_b0 |
| mixed_pool2 | 8 | T2 | 1.000 | 0.000 | -0.001 | -0.000 | always_b0 | always_b0 |
| mixed_pool2 | 8 | T4 | 0.100 | 0.900 | 0.106 | 0.106 | always_b1 | always_b0 |
| mixed_pool2 | 8 | T5 | 0.640 | 0.360 | -0.023 | -0.022 | always_b0 | always_b0 |
| mixed_pool2 | 8 | T6 | 0.940 | 0.060 | -0.003 | -0.004 | always_b0 | always_b0 |
| mixed_pool2 | 32 | T1 | 0.960 | 0.040 | -0.003 | -0.004 | always_b0 | always_b0 |
| mixed_pool2 | 32 | T2 | 1.000 | 0.000 | 0.001 | 0.000 | always_b0 | always_b0 |
| mixed_pool2 | 32 | T4 | 0.020 | 0.980 | 0.117 | 0.116 | always_b1 | always_b0 |
| mixed_pool2 | 32 | T5 | 0.980 | 0.020 | -0.002 | -0.001 | always_b0 | always_b0 |
| mixed_pool2 | 32 | T6 | 1.000 | 0.000 | -0.000 | -0.000 | always_b0 | always_b0 |
