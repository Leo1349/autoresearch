# Target Taxonomy Report

- Pool2 margin threshold: `0.020`

## Counts by Pool2 Label

| Label | Count |
| --- | ---: |
| b0_fallback | 4 |
| b1_capture | 1 |
| control_b0_source | 1 |
| positive_b1_source | 1 |
| target_mixed | 1 |

## Environment Table

| Env | Role | Shift | Group | Family | Prompt | Domain | Pool2 Label | Best Budget | Gap b1-b0 | Oracle b0 | Oracle b1 | Mean Oracle Margin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| S1 | source | - | - | llama3_8b | Direct | GSM8K | control_b0_source | b0 | -0.028 | 0.875 | 0.062 | 0.135 |
| S2 | source | - | - | llama3_8b | Short-CoT | GSM8K | positive_b1_source | b1 | 0.352 | 0.375 | 0.434 | 0.326 |
| T1 | target | prompt | prompt_failure | llama3_8b | Structured-CoT | GSM8K | b0_fallback | b0 | -0.057 | 0.891 | 0.047 | 0.160 |
| T2 | target | domain | domain_control | llama3_8b | Direct | MATH-500 | b0_fallback | b0 | -0.081 | 0.969 | 0.008 | 0.105 |
| T4 | target | model | positive_transfer | qwen25_7b | Direct | GSM8K | b1_capture | b1 | 0.118 | 0.602 | 0.207 | 0.271 |
| T5 | target | model+prompt | prompt_failure | qwen25_7b | Structured-CoT | GSM8K | b0_fallback | b0 | -0.057 | 0.891 | 0.047 | 0.160 |
| T6 | target | model_cross_family | cross_family_conservative | mistral_7b | Direct | GSM8K | b0_fallback | b0 | -0.055 | 0.957 | 0.016 | 0.090 |
| T7 | target | model_cross_family+prompt | cross_family_conservative | mistral_7b | Structured-CoT | GSM8K | target_mixed | b0 | -0.009 | 0.852 | 0.086 | 0.164 |
