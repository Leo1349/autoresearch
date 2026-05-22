# eco_thinker

`eco_thinker/` is the experiment skeleton for the shift-aware value-of-compute project.

## Module responsibilities

- `budgets/`: budget tiers, budget plans, and budget-selection interfaces.
- `features/`: prefill-time feature extraction and feature container types.
- `labels/`: label construction for utility, regret, and reliability targets.
- `models/`: lightweight model adapters and generation/result wrappers.
- `policies/`: routing policies that choose among budget tiers or fallbacks.
- `analysis/`: metric helpers, summaries, and result post-processing.
- `tasks/`: environment registry and `lm-eval` integration helpers.
- `parsers/`: answer extraction and normalization helpers.
- `lm_eval_tasks/`: thin custom YAML task definitions loaded via `TaskManager(include_path=...)`.
- `scripts/`: small runnable entry points for smoke tests and local checks.
- `configs/`: example YAML configs for experiments and runs.

This folder intentionally stays independent from `third_party/` for now. It only defines the
internal interfaces that later experiment code will implement and connect.

## Current implementation policy

- Budget execution follows a "prefill forward + generate" split for Hugging Face models.
- `lm-eval` is reused for task definitions, answer extraction, and prompt variants.
- Custom task overrides live in `eco_thinker/lm_eval_tasks/` instead of editing built-ins.
- Heavy dependencies are imported lazily so the package can still load before the full ML stack is installed.

## Stack check

Run the following commands before starting experiments:

```powershell
python -m eco_thinker.scripts.check_stack
python -m eco_thinker.scripts.inspect_tasks
python -m eco_thinker.scripts.run_smoke
python -m eco_thinker.scripts.prepare_datasets --manifest-path research\dataset_manifest.json --cache-dir .\data\dataset_cache
```

If `check_stack` reports missing packages, install:

- a GPU-compatible `torch`
- `transformers`
- `datasets`
- `accelerate`
- editable `lm-eval` from `third_party/lm-eval`
