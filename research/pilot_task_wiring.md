# Pilot Task Wiring

This note records the thin `lm-eval` task definitions now wired in `eco_thinker/lm_eval_tasks/` and how they map to the current pilot environments.

## Wired Tasks

- `eco_gsm8k_direct`
- `eco_gsm8k_short_cot`
- `eco_gsm8k_structured_cot`
- `eco_bbh_boolean_expressions`
- `eco_bbh_object_counting`
- `eco_bbh_logical_deduction_three_objects`
- `eco_bbh_web_of_lies`
- `eco_bbh_dyck_languages`
- `eco_bbh_word_sorting`
- `eco_math500_direct`

## Default Environment Mapping

| Environment | Role | Wired task(s) | Dataset / subset coverage |
| --- | --- | --- | --- |
| `S1` | source | `eco_gsm8k_direct` | GSM8K direct-answer source |
| `S2` | source | `eco_gsm8k_short_cot` | GSM8K short-CoT source |
| `S3` | source | `eco_bbh_boolean_expressions`, `eco_bbh_object_counting` | BBH symbolic source pool |
| `S4` | source | `eco_bbh_logical_deduction_three_objects`, `eco_bbh_web_of_lies` | BBH logical source pool |
| `T1` | target | `eco_gsm8k_structured_cot` | GSM8K prompt shift |
| `T2` | target | `eco_math500_direct` | MATH-500 domain shift |
| `T3` | target | `eco_bbh_dyck_languages`, `eco_bbh_word_sorting` | held-out BBH unseen subset pool |
| `T4` | target | `eco_gsm8k_direct` | GSM8K model shift |
| `T5` | target | `eco_gsm8k_structured_cot` | GSM8K model + prompt compositional shift |

## Notes

- The BBH tasks are intentionally thin: they only bind the dataset subset, prompt skeleton, and answer extraction.
- The pilot runner can reuse the same task loading path for source and target environments; only the environment configuration changes.
- `research/dataset_manifest.json` should mirror the same GSM8K, BBH, and MATH-500 coverage as the pilot task set.
