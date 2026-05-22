# eco_thinker lm-eval tasks

These task YAMLs are thin, local overrides used by the pilot environments:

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

Load them through:

```python
from lm_eval.tasks import TaskManager

task_manager = TaskManager(include_path="eco_thinker/lm_eval_tasks")
```

The rule for this directory is simple:

- do not edit built-in `lm-eval` tasks
- keep prompt changes local and explicit
- keep answer extraction readable in YAML
- keep BBH and MATH-500 definitions thin enough to reuse the same runner logic across source and target environments
