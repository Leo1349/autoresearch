# PAC-Delta Offline Phase-1 Implementation Plan

Date: 2026-05-20

> **For agentic workers:** REQUIRED SUB-SKILL: use TDD for implementation and keep this plan updated with checkbox status. All commands, code edits, test outcomes, and completed items must also be recorded in `research/运行命令与实验记录.md` and `research/项目已完成工作记录.md`.

## Goal

Implement a local offline phase-1 for the PAC-Delta idea:

```text
Estimate Delta = E_target[U(b1)-U(b0)]
using a cheap proxy m(x) as an audited control variate.
```

The phase-1 goal is not to claim final paper success. It is to determine whether proxy-assisted target calibration gives a measurable signal over target-only SASC-style anchors on existing artifacts.

## Design Decision

PAC-Delta will be implemented in two layers:

1. `eco_thinker/analysis/pac_delta.py`
   - Pure analysis logic.
   - Takes rows with true paired utility gaps and proxy values.
   - Computes target-only anchor estimates.
   - Computes proxy-assisted estimates:

```text
delta_hat = mean_pool m(x) + mean_anchor [D(x)-m(x)]
```

   - Runs a self-audit gate:

```text
use proxy only if Var_anchor(D-m) < threshold * Var_anchor(D)
```

   - Produces conservative CI-based budget decisions.

2. `eco_thinker/scripts/run_pac_delta_offline.py`
   - CLI wrapper for existing artifacts.
   - Loads `source_target_predictions.jsonl`.
   - Reconstructs b0/b1 label rows from fixed-policy predictions.
   - Builds cheap proxy candidates:
     - `cost_only`: `-lambda * (cost_b1-cost_b0)`
     - `prompt_tokens_only`: `-lambda * (prompt_tokens_b1-prompt_tokens_b0)` when fixed-policy rows contain prompt tokens
   - Runs per-environment k-anchor simulations.
   - Writes JSON/CSV/Markdown outputs under `research/local_validation/pac_delta_2026-05-20`.

## Go / No-Go Criteria

Promote PAC-Delta only if offline results show at least one of the following:

- Smaller CI width than target-only anchors on at least two protocols.
- Better sign accuracy at `k=2` or `k=4`.
- No utility/regret regression on fallback-heavy targets such as T6/T7.
- Audit gate rejects harmful proxies instead of trusting them.

If these fail, keep PAC-Delta as an appendix negative result about proxy-assisted calibration limits.

## Implementation Tasks

### Task 1: Core PAC-Delta Estimator

**Files**

- Create: `eco_thinker/analysis/pac_delta.py`
- Create: `tests/test_pac_delta.py`

- [x] Step 1: Write failing tests for control-variate formula, self-audit fallback, CI decision, and simulation records.
- [x] Step 2: Run `python -m pytest tests/test_pac_delta.py -q` and verify the tests fail because the module does not exist.
- [x] Step 3: Implement minimal estimator functions and dataclasses.
- [x] Step 4: Re-run `python -m pytest tests/test_pac_delta.py -q` and verify the tests pass.

### Task 2: Offline Runner

**Files**

- Create: `eco_thinker/scripts/run_pac_delta_offline.py`
- Modify: `tests/test_pac_delta.py`

- [x] Step 1: Add tests for reconstructing cost-only and prompt-token proxies from fixed-policy prediction rows.
- [x] Step 2: Run the targeted tests and verify they fail for missing runner helpers.
- [x] Step 3: Implement the runner and helper functions.
- [x] Step 4: Run `python -m pytest tests/test_pac_delta.py -q`.

### Task 3: Local Smoke Run

**Files**

- Output directory: `research/local_validation/pac_delta_2026-05-20`

- [x] Step 1: Run PAC-Delta on the mixed-main artifact:

```powershell
python -m eco_thinker.scripts.run_pac_delta_offline `
  research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl `
  --output-dir research/local_validation/pac_delta_2026-05-20/mixed_main `
  --k-values 2,4,8,16 `
  --seeds 0,1,2,3,4
```

- [x] Step 2: Run PAC-Delta on the holdout artifact:

```powershell
python -m eco_thinker.scripts.run_pac_delta_offline `
  research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl `
  --output-dir research/local_validation/pac_delta_2026-05-20/holdout `
  --k-values 2,4,8,16 `
  --seeds 0,1,2,3,4
```

- [x] Step 3: Read summary markdown and classify the signal as positive, mixed, or negative.

### Task 4: Documentation

**Files**

- Modify: `research/运行命令与实验记录.md`
- Modify: `research/项目已完成工作记录.md`
- Optional create: `research/PAC_DELTA_OFFLINE_RESULTS_2026-05-20.md`

- [x] Step 1: Record all commands, code edits, tests, and outputs.
- [x] Step 2: Record whether PAC-Delta should be promoted, kept as appendix, or revised.
- [x] Step 3: Verify diffs and whitespace with `git diff --check`.

## Current Status

- [x] Literature novelty review completed in `research/PAC_DELTA_NOVELTY_REVIEW_2026-05-20.md`.
- [x] Offline phase-1 plan created.
- [x] Core estimator implemented.
- [x] Runner implemented.
- [x] Smoke runs completed.
- [x] Results summarized for paper decision.
