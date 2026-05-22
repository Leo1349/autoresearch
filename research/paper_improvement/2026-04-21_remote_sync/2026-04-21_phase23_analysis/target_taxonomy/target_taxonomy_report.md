# Target Taxonomy Report

- Pool2 margin threshold: `0.020`

## Counts by Pool2 Label

| Label | Count |
| --- | ---: |
| b0_fallback | 3 |
| control_b0_source | 1 |
| target_mixed | 1 |

## Environment Table

| Env | Role | Shift | Group | Family | Prompt | Domain | Pool2 Label | Best Budget | Gap b1-b0 | Oracle b0 | Oracle b1 | Mean Oracle Margin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| S2 | source | - | - | llama3_8b | Short-CoT | GSM8K | control_b0_source | b0 | -0.049 | 0.914 | 0.047 | 0.146 |
| T4 | target | model | positive_transfer | qwen25_7b | Direct | GSM8K | target_mixed | b1 | 0.014 | 0.809 | 0.109 | 0.201 |
| T6 | target | model_cross_family | cross_family_conservative | mistral_7b | Direct | GSM8K | b0_fallback | b0 | -0.055 | 0.957 | 0.016 | 0.090 |
| T7 | target | model_cross_family+prompt | cross_family_conservative | mistral_7b | Structured-CoT | GSM8K | b0_fallback | b0 | -0.024 | 0.848 | 0.070 | 0.161 |
| T8 | target | model | low_capacity_probe | qwen25_15b | Direct | GSM8K | b0_fallback | b0 | -0.057 | 0.941 | 0.020 | 0.110 |
