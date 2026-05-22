# Target Taxonomy and Calibration Formal Analysis

## Target Taxonomy

| Env | Shift Type | Prompt | Model | Oracle Pool2 Policy | Target Type | Utility@Oracle | Regret@Oracle | K=8 Selection | K=32 Selection |
| --- | --- | --- | --- | --- | --- | ---: | ---: | --- | --- |
| T1 | prompt | Structured-CoT | Meta-Llama-3-8B-Instruct | always_b0 | conservative-failure / prompt / b0-fallback | -0.140 | 0.075 | always_b0:0.90, always_b1:0.10 | always_b0:0.90, always_b1:0.10 |
| T2 | domain | Direct | Meta-Llama-3-8B-Instruct | always_b0 | conservative-failure / domain / b0-fallback | 0.096 | 0.019 | always_b0:0.90, always_b1:0.10 | always_b0:1.00 |
| T4 | model | Direct | Qwen2.5-7B-Instruct | always_b1 | positive-transfer / model-shift / b1-capture | 0.014 | 0.175 | always_b1:1.00 | always_b1:1.00 |
| T5 | model+prompt | Structured-CoT | Qwen2.5-7B-Instruct | always_b0 | conservative-failure / compositional / b0-fallback | -0.140 | 0.075 | always_b0:0.80, always_b1:0.20 | always_b0:1.00 |
| T6 | model_cross_family | Direct | Mistral-7B-Instruct-v0.3 | always_b0 | conservative-failure / cross-family / b0-fallback | -0.064 | 0.029 | always_b0:0.90, always_b1:0.10 | always_b0:0.90, always_b1:0.10 |
| T7 | model_cross_family+prompt | Structured-CoT | Mistral-7B-Instruct-v0.3 | always_b0 | conservative-failure / cross-family+prompt / b0-fallback | -0.162 | 0.111 | always_b0:0.60, always_b1:0.40 | always_b0:0.90, always_b1:0.10 |

## Calibration Pool Ablation

| Label | Policies | Unified | Utility | Regret | Oracle Utility | Oracle Regret | K=8 Utility | K=8 Regret | K=8 Utility Recovery | K=8 Regret Recovery | K=32 Utility | K=32 Regret | K=32 Utility Recovery | K=32 Regret Recovery |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| t4t6_fixedonly | always_b0, always_b1 | always_b1 | -0.053 | 0.129 | -0.025 | 0.102 | -0.029 | 0.105 | 0.863 | 0.884 | -0.031 | 0.106 | 0.790 | 0.862 |
| t4t6_pool2 | always_b0, always_b1 | always_b1 | -0.053 | 0.129 | -0.025 | 0.102 | -0.029 | 0.105 | 0.863 | 0.884 | -0.031 | 0.106 | 0.790 | 0.862 |
| t4t6_pool3 | always_b0, always_b1, delta_threshold_b0_b1 | delta_threshold_b0_b1 | -0.052 | 0.129 | -0.025 | 0.102 | -0.029 | 0.105 | 0.849 | 0.870 | -0.031 | 0.106 | 0.776 | 0.849 |
| t4t6_thresholdpool | always_b0, always_b1, delta_threshold_b0_b1 | delta_threshold_b0_b1 | -0.052 | 0.129 | -0.025 | 0.102 | -0.029 | 0.105 | 0.849 | 0.870 | -0.031 | 0.106 | 0.776 | 0.849 |
| t4t6_robustpool | always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1 | delta_threshold_b0_b1 | -0.052 | 0.129 | -0.025 | 0.102 | -0.038 | 0.114 | 0.515 | 0.536 | -0.034 | 0.109 | 0.656 | 0.730 |
| t4t6_smallpool | always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1 | delta_threshold_b0_b1 | -0.052 | 0.129 | -0.025 | 0.102 | -0.038 | 0.114 | 0.515 | 0.536 | -0.034 | 0.109 | 0.656 | 0.730 |
| mixed_fixedonly | always_b0, always_b1 | always_b0 | -0.069 | 0.099 | -0.046 | 0.076 | -0.054 | 0.085 | 0.633 | 0.580 | -0.047 | 0.078 | 0.958 | 0.877 |
| mixed_pool2 | always_b0, always_b1 | always_b0 | -0.069 | 0.099 | -0.046 | 0.076 | -0.054 | 0.085 | 0.633 | 0.580 | -0.047 | 0.078 | 0.958 | 0.877 |
| mixed_pool3 | always_b0, always_b1, delta_threshold_b0_b1 | always_b0 | -0.069 | 0.099 | -0.046 | 0.076 | -0.054 | 0.085 | 0.633 | 0.580 | -0.047 | 0.078 | 0.958 | 0.877 |
| mixed_thresholdpool | always_b0, always_b1, delta_threshold_b0_b1 | always_b0 | -0.069 | 0.099 | -0.046 | 0.076 | -0.054 | 0.085 | 0.633 | 0.580 | -0.047 | 0.078 | 0.958 | 0.877 |
| mixed_robustpool | always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1 | always_b0 | -0.069 | 0.099 | -0.046 | 0.076 | -0.054 | 0.085 | 0.633 | 0.580 | -0.047 | 0.078 | 0.958 | 0.877 |
| mixed_smallpool | always_b0, always_b1, delta_support_guard_b0_b1, delta_threshold_b0_b1, source_composition_two_stage_b0_b1 | source_composition_two_stage_b0_b1 | -0.069 | 0.099 | -0.046 | 0.076 | -0.055 | 0.086 | 0.600 | 0.547 | -0.049 | 0.081 | 0.847 | 0.766 |
| holdout_pool2_fullsweep | always_b0, always_b1 | always_b1 | -0.076 | 0.128 | -0.052 | 0.104 | -0.056 | 0.108 | 0.850 | 0.840 | -0.054 | 0.109 | 0.919 | 0.788 |
