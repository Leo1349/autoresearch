# CATC Implementation Plan

Date: 2026-05-20

Status: completed for local offline phase-1.

Design source: `research/CATC_STRONG_CONTRIBUTION_DESIGN_2026-05-20.md`

## 1. Objective

Implement the first offline version of Certified Adaptive Target Calibration (CATC):

- sequentially select a target-side compute policy from a fixed candidate pool;
- support Hoeffding, empirical Bernstein, and paired-gap empirical Bernstein certificates;
- replay on existing `source_target_predictions.jsonl` artifacts;
- record commands, outputs, limitations, and paper implications in markdown.

The immediate scope is offline replay over complete fixed-policy rows. The main paper-facing pool is:

```text
{always_b0, always_b1}
```

Secondary pool:

```text
{always_b0, always_b1, always_b2}
```

## 2. Files To Add

```text
tests/test_catc.py
eco_thinker/analysis/catc.py
eco_thinker/scripts/run_catc_offline.py
research/CATC_OFFLINE_RESULTS_2026-05-20.md
```

## 3. Files To Update

```text
research/CATC_IMPLEMENTATION_PLAN_2026-05-20.md
research/运行命令与实验记录.md
research/项目已完成工作记录.md
```

Only CATC-related code and records should be touched. Existing unrelated user/research edits must be preserved.

## 4. Public API

`eco_thinker.analysis.catc` will expose:

```python
CatcConfig
hoeffding_radius(range_width, t, log_term)
empirical_bernstein_radius(values, range_width, log_term)
catc_select_policy(rows, config, seed=0)
simulate_catc(rows, config, seeds)
aggregate_results(rows)
summary_markdown(rows, title)
```

`eco_thinker.scripts.run_catc_offline` will expose:

```python
build_policy_rows_from_predictions(prediction_rows, policy_pool="fixed2")
available_policy_pools()
build_comparison_rows(results, protocol)
```

## 5. Test-Driven Checklist

- [x] Add tests before production implementation.
- [x] Verify the new tests fail because CATC is not implemented yet.
- [x] Implement confidence radii and policy selection.
- [x] Implement simulation and aggregation.
- [x] Implement offline runner and policy-row reconstruction.
- [x] Run focused CATC tests.
- [x] Run relevant regression tests around PAC-Delta/TACIT helpers.
- [x] Run offline replay on mixed-main and holdout artifacts.
- [x] Record outputs and Go/No-Go interpretation.

## 6. Initial Test Cases

1. Hoeffding radius decreases as `t` increases.
2. Empirical Bernstein is tighter on low-variance samples than high-variance samples.
3. Fixed2/fixed3 prediction rows are reconstructed into `utility_by_policy` matrices.
4. Incomplete fixed-policy examples are rejected.
5. Paired-gap CATC stops early on a large-margin target.
6. CATC reaches `k_max` and reports a residual certificate on boundary targets.
7. Simulation records evaluation metrics, selected policy, stop reason, certificate, and sign/safety metrics.
8. Comparison rows aggregate by method, confidence mode, policy pool, and `k_max`.

## 7. Planned Commands

Focused TDD failure:

```powershell
python -m pytest tests/test_catc.py -q
```

Focused verification:

```powershell
python -m pytest tests/test_catc.py -q
```

Regression verification:

```powershell
python -m pytest tests/test_catc.py tests/test_pac_delta.py tests/test_tacit_features.py tests/test_tacit_active.py tests/test_objective_improvements.py -q
```

Mixed-main replay:

```powershell
python -m eco_thinker.scripts.run_catc_offline research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl --output-dir research/local_validation/catc_2026-05-20/mixed_main --policy-pool fixed2 --k-min 2 --k-max 16 --seeds 0,1,2,3,4 --confidence-modes hoeffding,empirical_bernstein,paired_eb
```

Holdout replay:

```powershell
python -m eco_thinker.scripts.run_catc_offline research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl --output-dir research/local_validation/catc_2026-05-20/holdout --policy-pool fixed2 --k-min 2 --k-max 16 --seeds 0,1,2,3,4 --confidence-modes hoeffding,empirical_bernstein,paired_eb
```

Fixed3 replay, if complete rows are available:

```powershell
python -m eco_thinker.scripts.run_catc_offline research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl --output-dir research/local_validation/catc_2026-05-20/mixed_main_fixed3 --policy-pool fixed3 --k-min 2 --k-max 16 --seeds 0,1,2,3,4 --confidence-modes hoeffding,empirical_bernstein,paired_eb
```

Final diff/format checks:

```powershell
git diff --check -- tests/test_catc.py eco_thinker/analysis/catc.py eco_thinker/scripts/run_catc_offline.py research/CATC_IMPLEMENTATION_PLAN_2026-05-20.md research/CATC_OFFLINE_RESULTS_2026-05-20.md
git status --short -- tests/test_catc.py eco_thinker/analysis/catc.py eco_thinker/scripts/run_catc_offline.py research/CATC_IMPLEMENTATION_PLAN_2026-05-20.md research/CATC_OFFLINE_RESULTS_2026-05-20.md
```

## 8. Paper-Level Acceptance Criteria

Promote CATC to the main method only if the offline replay supports at least one of:

- paired-gap or empirical Bernstein CATC matches fixed-k SASC utility while using fewer labels on average;
- CATC improves safety on fallback targets;
- CATC provides non-vacuous certificates on large-margin targets;
- residual certificates are interpretable enough to justify a certified appendix/theory contribution.

If none hold, CATC remains a principled theory/appendix contribution and SASC remains the empirical main method.

## 9. Execution Log

- 2026-05-20: Created this implementation plan from the CATC design document.
- 2026-05-20: Added TDD tests in `tests/test_catc.py`.
- 2026-05-20: Confirmed initial red test failed with `ModuleNotFoundError: No module named 'eco_thinker.analysis.catc'`.
- 2026-05-20: Implemented `eco_thinker/analysis/catc.py`.
- 2026-05-20: Implemented `eco_thinker/scripts/run_catc_offline.py`.
- 2026-05-20: Added certificate coverage aggregation and summary output.
- 2026-05-20: Ran focused tests: `python -m pytest tests/test_catc.py -q`, final result `7 passed`.
- 2026-05-20: Ran regression tests: `python -m pytest tests/test_catc.py tests/test_pac_delta.py tests/test_tacit_features.py tests/test_tacit_active.py tests/test_objective_improvements.py -q`, result `28 passed`.
- 2026-05-20: Ran local offline replay for mixed-main, holdout, extended, mixed fixed3, k64 sensitivity, and 15 broad benchmark cases.
- 2026-05-20: Wrote results and Go/No-Go decision to `research/CATC_OFFLINE_RESULTS_2026-05-20.md`.
- 2026-05-20: Main conclusion: CATC is implemented and certificate coverage is valid in replay, but current finite-sample bounds are too conservative for early stopping; keep as theory/appendix unless tighter certificates are added.
