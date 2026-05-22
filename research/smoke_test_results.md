# Smoke Test Results

**Date**: 2026-03-23  
**Execution mode**: tiny-model smoke only  
**Runner**: `python -m eco_thinker.scripts.run_smoke`  
**Model used for local smoke**: `sshleifer/tiny-gpt2`  
**Local hardware reality**:

- `torch.cuda.is_available() = False`
- `nvidia-smi` reports `GT 1030 2GB`
- this machine is suitable for smoke tests and toolchain validation, not for local 7B/8B main experiments

## What Was Verified

This round verified:

- editable `lm-eval` install works together with `eco_thinker/lm_eval_tasks`
- custom tasks `eco_gsm8k_direct`, `eco_gsm8k_short_cot`, and `eco_gsm8k_structured_cot` are loadable
- the smoke runner can render prompts, execute `B0/B1/B2`, parse answers, compute utility/regret, and write JSONL
- result records carry `environment`, `budget`, `task`, `paper_target_model`, and `execution_mode=smoke`

This round did **not** verify:

- any meaningful accuracy result
- any true OOD conclusion
- any real 7B/8B model shift behavior
- any paper claim beyond "the stack is executable"

## Run Summary

| Run ID | Environment | Task | JSONL | Records | Avg Regret | Avg Cost | Accuracy | Main Observation |
|--------|-------------|------|-------|---------|------------|----------|----------|------------------|
| R001-smoke | S1 | `eco_gsm8k_direct` | `research/smoke/R001-smoke.jsonl` | 3 | 0.192 | 312.0 | 0.000 | direct prompt path works |
| R002-smoke | T1 | `eco_gsm8k_structured_cot` | `research/smoke/R002-smoke.jsonl` | 3 | 0.192 | 349.0 | 0.000 | structured prompt increases prompt-side cost |
| R003-smoke | T4 | `eco_gsm8k_direct` | `research/smoke/R003-smoke.jsonl` | 3 | 0.192 | 312.0 | 0.000 | smoke metadata captures paper target model shift |

## Interpreting The Numbers

- `accuracy = 0.000` is expected and not a failure signal here; the tiny CPU model is only a toolchain probe
- `B2` is visibly more expensive than `B0/B1`, so the budget ladder is operational
- `T1` has higher prompt-token cost than `S1`, which confirms the prompt-shift path is actually changing the rendered input
- `T4` reuses the same tiny smoke model locally, so it only validates logging and control flow for model-target metadata; it is **not** a real model-shift result

## Immediate Conclusions

1. The research stack is now executable end to end for smoke tests.
2. The custom task YAML strategy is viable.
3. The next real blocker is not code plumbing but access to a usable remote GPU or a stronger local machine.
4. Before any scientific pilot, the next engineering step should be a remote-ready runner for the intended 7B/8B backbones.

## Next Step

The next concrete step should be:

1. keep the current smoke runner as a permanent sanity check
2. add a remote or stronger-machine execution path for `S1/T1/T4`
3. rerun `R001-R003` with the intended backbone family before interpreting any shift behavior
