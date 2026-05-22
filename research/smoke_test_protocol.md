# Smoke Test Protocol

**Project**: Shift-Aware Value-of-Compute Prediction for Robust Test-Time Compute Allocation  
**Date**: 2026-03-23  
**Scope**: smoke tests only; no full-scale training, no final paper experiments, no labeled dataset assumptions

## Purpose

The smoke stage is only to verify that the research stack is wired correctly:

- custom `lm-eval` tasks can be discovered
- environment definitions match the paper framing
- budget tiers `B0/B1/B2` are well-formed
- prompt variants produce distinct inputs
- answer parsing and record serialization work
- the tiny-model path can execute end to end on CPU or a low-resource machine

This stage does **not** claim meaningful scientific results.

## Scope

In scope:

- task loading through `TaskManager(include_path=...)`
- GSM8K-based pilot tasks in `eco_thinker/lm_eval_tasks/`
- the pilot environments `S1`, `S2`, `T1`, `T4`
- the budget ladder `B0`, `B1`, `B2`
- parser sanity for numeric answers
- per-sample JSONL logging

Out of scope:

- full benchmark sweeps
- router training
- OOD conclusions
- claim-level paper tables
- human annotation

## Environment

Required stack for smoke tests:

- Python runtime with `torch`, `transformers`, `datasets`, `accelerate`, and editable `lm_eval`
- local checkout of `third_party/lm-eval`
- local `eco_thinker/` package

Preferred execution mode for smoke:

- CPU-safe or tiny-model-only execution
- small limits such as `1-5` docs per task
- no dependence on GPU availability

Recommended tiny model:

- `sshleifer/tiny-gpt2` or another very small public causal LM

## Smoke Tasks

The smoke run should cover these task/prompt pairs:

- `R001-smoke`: `S1` / `eco_gsm8k_direct`
- `R002-smoke`: `T1` / `eco_gsm8k_structured_cot`
- `R003-smoke`: `T4` / `eco_gsm8k_direct`

For each run:

- load the task via `TaskManager(include_path=...)`
- render the prompt from the task definition
- run `B0`, `B1`, and `B2`
- parse the model output with `eco_thinker.parsers.numeric`
- write a JSONL record per sample

## Budget Ladder

Smoke tests should validate that the budget ladder is structurally distinct:

- `B0`: direct answer, greedy, low token budget
- `B1`: short CoT, greedy, medium token budget
- `B2`: short CoT, sampling, `N=4`, higher token budget

The smoke stage only checks that the tiers are selectable and that their records are distinct. It does not require strong accuracy.

## Pass / Fail Criteria

Pass if all of the following hold:

- custom tasks are discoverable and loadable
- the three smoke runs complete without runtime errors
- every run writes a valid JSONL output file
- prompt text differs across `S1`, `T1`, and `T4` as expected
- `B0/B1/B2` records are present for each smoke run
- parser outputs are stable enough to serialize
- the logging format contains environment, budget, prompt, prediction, parsed prediction, and cost

Fail if any of the following happen:

- task loading fails
- prompt rendering is malformed
- generation cannot run on the tiny model
- parser crashes or returns unusable outputs
- records are missing budget or environment metadata
- smoke outputs cannot be written or reloaded

## Results Table

| Run ID | Environment | Task | Model | Limit | Status | Notes |
|--------|-------------|------|-------|-------|--------|-------|
| R001-smoke | S1 | eco_gsm8k_direct | `sshleifer/tiny-gpt2` | 1 doc | PASS | 3 JSONL rows written; direct prompt path works |
| R002-smoke | T1 | eco_gsm8k_structured_cot | `sshleifer/tiny-gpt2` | 1 doc | PASS | 3 JSONL rows written; prompt-shift path works |
| R003-smoke | T4 | eco_gsm8k_direct | `sshleifer/tiny-gpt2` | 1 doc | PASS | 3 JSONL rows written; model-target metadata path works |

## Logging Requirements

Each smoke run should save:

- one JSONL file with per-sample records
- one short stdout summary
- the exact task name and environment name
- the chosen budget level for every record
- parsed prediction and correctness flag
- token counts or a comparable cost proxy

## Interpretation Rule

Smoke success only means the research stack is executable. It does not validate the paper hypothesis. Any scientific claim must wait until labeled data and full experiments are available.
