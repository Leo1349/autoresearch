# TACIT Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn TACIT from a method idea into local evidence, optional remote validation, and paper-ready text/tables.

**Architecture:** TACIT will be implemented as an offline analysis stack first: read existing labeled multi-budget artifacts, extract counterfactual budget fingerprints, simulate active target anchors, evaluate risk-controlled routing, and only then decide whether remote generation is needed. The implementation should reuse current `source_target_predictions.jsonl`, `.labels.jsonl`, calibration summaries, and paper table patterns.

**Tech Stack:** Python standard library, existing `eco_thinker` modules, `pytest`, CSV/JSON/Markdown outputs under `research/local_validation/tacit_2026-05-19/`.

---

## 0. Executive Answer: What Work Is Needed?

To make the TACIT innovation real, the project needs six concrete work blocks:

1. **Artifact audit:** verify which existing files contain budget-level traces, answer/accuracy/utility fields, logprob fields, and complete `b0/b1/b2` coverage.
2. **Fingerprint extraction:** implement counterfactual budget features from existing artifacts.
3. **Target-type prediction:** test whether multi-feature fingerprints predict `Delta u` sign better than single proxies.
4. **Active anchor simulation:** replace random-k SASC with active-k selection and measure label efficiency at `k in {1,2,4,8}`.
5. **Risk-controlled routing:** implement lower-confidence-bound routing to reduce fallback over-escalation.
6. **Paper integration:** update method, theory, experiments, limitations, and main tables only if local evidence clears predefined go/no-go criteria.

No remote GPU should be used before Work Blocks 1-5 produce positive local signal.

## 1. Success Criteria

TACIT is worth integrating into the paper if all four criteria are met:

- **C1 fingerprint signal:** leave-one-environment target-type prediction with fingerprint features beats the best scalar proxy on sign accuracy or macro regret.
- **C2 active label efficiency:** active-k at `k <= 4` improves utility or regret over random-k SASC on at least one main protocol without hurting the other protocol by more than `0.005` utility.
- **C3 fallback safety:** risk-controlled routing reduces over-escalation on `b0_fallback` targets relative to random SASC or source-only routing.
- **C4 narrative clarity:** the method can be explained as target-structure inference, not as a generic larger router.

If C1 fails, TACIT should be written as a future direction only. If C1 passes but C2 fails, keep fingerprinting as a diagnostic add-on. If C1-C3 pass, integrate TACIT as the main method upgrade.

## 2. Files To Create Or Modify

Create:

- `eco_thinker/analysis/tacit_features.py`
  - Responsible for loading label/prediction artifacts and producing example-level and environment-level fingerprint records.
- `eco_thinker/analysis/tacit_active.py`
  - Responsible for active anchor selection, random-k baselines, and conservative routing decisions.
- `eco_thinker/scripts/run_tacit_offline.py`
  - CLI entry point that runs the complete local TACIT analysis and writes JSON/CSV/Markdown outputs.
- `tests/test_tacit_features.py`
  - Unit tests for grouping, feature extraction, fingerprint aggregation, and missing-budget handling.
- `tests/test_tacit_active.py`
  - Unit tests for active selection, confidence bounds, and routing decisions.
- `research/local_validation/tacit_2026-05-19/`
  - Generated local analysis outputs.

Modify only after local evidence is positive:

- `paper/sections/3_problem_setup.tex`
  - Add TACIT formulation and risk-controlled utility-gap decision rule.
- `paper/sections/4_results.tex`
  - Add TACIT local/remote table if C1-C3 pass.
- `paper/sections/A_appendix.tex`
  - Add implementation details, active-anchor ablations, and extra tables.
- `paper/sections/0_abstract.tex`, `paper/sections/1_introduction.tex`, `paper/sections/5_conclusion.tex`
  - Revise claims only after results are known.

Do not modify existing SASC code until TACIT has independent tests. TACIT should be additive first.

## 3. Primary Input Artifacts

Start with these local files because they already contain balanced or paper-grade artifacts:

- Mixed main protocol:
  - `research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl`
  - `research/local_validation/merged_labels_2026-03-30/*.labels.jsonl`
- Holdout protocol:
  - `research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl`
  - `research/local_validation/paper_bundle_t4_t6_t7_2026-03-30_balanced256/pool2/target_calibration_summary.json`
- Logprob/proxy artifacts:
  - `research/local_validation/logprob_holdout_smoke_2026-04-21_legacy_v2/`
  - `research/local_validation/2026-04-22_log_prob_analysis/per_env_summary.json`
- Broad benchmark optional stress cases:
  - `research/local_validation/2026-04-29_best_route_bo1/broad_latest_models_plus_gemma/cases/*/*/source_target_predictions.jsonl`

The first implementation must report how many examples have complete `b0/b1/b2` coverage before running any TACIT result.

## 4. Task 1: Artifact Inventory And Trace Availability

**Files:**

- Create: `eco_thinker/analysis/tacit_features.py`
- Create: `tests/test_tacit_features.py`
- Output: `research/local_validation/tacit_2026-05-19/artifact_inventory.json`
- Output: `research/local_validation/tacit_2026-05-19/artifact_inventory.md`

- [ ] **Step 1: Write tests for trace inventory**

Test behaviors:

- Rows with `utility_by_budget`, `cost_by_budget`, `accuracy_by_budget`, and `budget_order` are counted as complete budget traces.
- Rows missing `b1` are counted as incomplete.
- Inventory reports per-environment counts, complete coverage rate, and available optional fields such as `log_prob`, `target`, `parsed_target`, `oracle_budget`.

Run:

```powershell
python -m pytest tests/test_tacit_features.py -q
```

Expected before implementation:

```text
FAILED tests/test_tacit_features.py
```

- [ ] **Step 2: Implement inventory helpers**

Implement in `eco_thinker/analysis/tacit_features.py`:

- `load_jsonl(path: str | Path) -> list[dict]`
- `has_budget_trace(row: dict, budgets: tuple[str, ...] = ("b0", "b1")) -> bool`
- `inventory_label_rows(rows: Iterable[dict], budgets: tuple[str, ...]) -> dict`
- `inventory_prediction_rows(rows: Iterable[dict]) -> dict`

The inventory must never infer missing budgets. It should mark them explicitly.

- [ ] **Step 3: Verify tests pass**

Run:

```powershell
python -m pytest tests/test_tacit_features.py -q
```

Expected:

```text
all tests in tests/test_tacit_features.py pass
```

- [ ] **Step 4: Add CLI inventory mode**

Create `eco_thinker/scripts/run_tacit_offline.py` with arguments:

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --predictions research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl `
  --label-glob "research\local_validation\merged_labels_2026-03-30\*.labels.jsonl" `
  --output-dir research\local_validation\tacit_2026-05-19 `
  --mode inventory
```

Expected outputs:

- `artifact_inventory.json`
- `artifact_inventory.md`

## 5. Task 2: Counterfactual Budget Fingerprint Extraction

**Files:**

- Modify: `eco_thinker/analysis/tacit_features.py`
- Modify: `tests/test_tacit_features.py`
- Modify: `eco_thinker/scripts/run_tacit_offline.py`
- Output: `example_fingerprints.jsonl`
- Output: `environment_fingerprints.csv`

- [ ] **Step 1: Add example-level feature tests**

Required example-level features:

- `delta_u_10 = utility(b1) - utility(b0)`
- `delta_u_21 = utility(b2) - utility(b1)` when `b2` exists
- `delta_acc_10`
- `delta_cost_10`
- `lambda_flip_10 = delta_acc_10 / delta_cost_10` when `delta_cost_10 > 0`
- `oracle_budget`
- `oracle_margin`
- `b1_beats_b0`
- `b2_beats_b1`
- `accuracy_floor = max(acc(b0), acc(b1)) <= 0.05`
- `budget_curve_shape` in `{capture, fallback, overthinking, boundary}`

Run:

```powershell
python -m pytest tests/test_tacit_features.py::test_example_fingerprint_utility_gaps -q
```

Expected before implementation: fail because feature extractor does not exist.

- [ ] **Step 2: Implement example fingerprint extraction**

Implement:

- `example_fingerprint(row: dict, lambda_value: float = 0.001) -> dict`
- `iter_example_fingerprints(label_rows: Iterable[dict], lambda_value: float) -> list[dict]`

Rules:

- Use label rows as primary source because they contain `utility_by_budget`.
- Preserve `example_id`, `environment`, `task`, `model`, `target`, `parsed_target`.
- If optional logprob fields are absent, set their feature values to `None`.
- Do not drop incomplete rows silently; count and report them.

- [ ] **Step 3: Add environment aggregation tests**

Required environment-level fields:

- `n_examples`
- `complete_budget_coverage_rate`
- `mean_delta_u_10`
- `mean_delta_acc_10`
- `mean_delta_cost_10`
- `fraction_b1_beats_b0`
- `fraction_accuracy_floor`
- `oracle_b0_rate`, `oracle_b1_rate`, `oracle_b2_rate`
- `mean_oracle_margin`
- `target_type_at_lambda`

- [ ] **Step 4: Implement environment fingerprint aggregation**

Implement:

- `environment_fingerprint(example_features: Iterable[dict]) -> list[dict]`
- `write_csv(rows: list[dict], path: Path) -> None`

- [ ] **Step 5: Run extraction on mixed and holdout inputs**

Commands:

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --predictions research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl `
  --label-glob "research\local_validation\merged_labels_2026-03-30\*.labels.jsonl" `
  --output-dir research\local_validation\tacit_2026-05-19\mixed_main `
  --mode fingerprints
```

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --predictions research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl `
  --label-glob "research\local_validation\logprob_holdout_smoke_2026-04-21_legacy_v2\labels\*.labels.jsonl" `
  --output-dir research\local_validation\tacit_2026-05-19\holdout `
  --mode fingerprints
```

Expected outputs:

- `example_fingerprints.jsonl`
- `environment_fingerprints.csv`
- `fingerprint_report.md`

## 6. Task 3: Target-Type Prediction From Fingerprints

**Files:**

- Create: `eco_thinker/analysis/tacit_active.py`
- Create: `tests/test_tacit_active.py`
- Modify: `eco_thinker/scripts/run_tacit_offline.py`
- Output: `target_type_prediction.csv`
- Output: `target_type_prediction.md`

- [ ] **Step 1: Write tests for simple predictors**

Predictors to implement:

- `scalar_delta_cost_proxy`
- `scalar_oracle_b0_rate_proxy`
- `scalar_accuracy_floor_proxy`
- `fingerprint_nearest_centroid`
- `fingerprint_logistic_leave_one_out` if `scikit-learn` is available; otherwise skip and report unavailable.

Tests must cover:

- positive `mean_delta_u_10` maps to `b1_capture`;
- negative `mean_delta_u_10` maps to `b0_fallback`;
- leave-one-environment evaluation never trains on the held-out environment.

- [ ] **Step 2: Implement leave-one-environment evaluation**

Implement:

- `label_environment_type(row: dict) -> str`
- `nearest_centroid_predict(train_rows: list[dict], test_row: dict, features: list[str]) -> str`
- `evaluate_leave_one_environment(rows: list[dict], predictors: list[str]) -> list[dict]`

Core features:

- `mean_delta_acc_10`
- `mean_delta_cost_10`
- `fraction_b1_beats_b0`
- `fraction_accuracy_floor`
- `oracle_b0_rate`
- `mean_oracle_margin`

- [ ] **Step 3: Run prediction report**

Command:

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --fingerprints research\local_validation\tacit_2026-05-19\mixed_main\environment_fingerprints.csv `
  --output-dir research\local_validation\tacit_2026-05-19\mixed_main `
  --mode predict-target-type
```

Expected output:

- table comparing scalar proxies vs fingerprint predictor;
- sign accuracy;
- macro regret proxy if utilities are available.

Go/no-go:

- If fingerprint predictor does not beat scalar proxies in any protocol, do not claim TACIT as a method yet.

## 7. Task 4: Active Anchor Simulation

**Files:**

- Modify: `eco_thinker/analysis/tacit_active.py`
- Modify: `tests/test_tacit_active.py`
- Modify: `eco_thinker/scripts/run_tacit_offline.py`
- Output: `active_anchor_results.csv`
- Output: `active_anchor_report.md`

- [ ] **Step 1: Write tests for anchor selectors**

Selectors:

- `random_k(seed)`
- `highest_abs_disagreement_gap`
- `largest_oracle_margin_uncertainty`
- `cluster_representative_k`
- `expected_regret_reduction_k`

Because existing label rows may not contain raw answer transitions, the first implementation should use utility/accuracy/cost curves as the offline oracle simulation. If raw answers are available in future artifacts, add answer-transition selectors later.

- [ ] **Step 2: Implement active selection simulation**

Implement:

- `select_random_k(rows, k, seed)`
- `select_margin_boundary_k(rows, k)`
- `select_cluster_representative_k(rows, k, feature_names)`
- `estimate_gap_from_anchors(anchor_rows) -> float`
- `simulate_anchor_policy(rows, selected_ids, low_policy="always_b0", mid_policy="always_b1") -> dict`

Evaluation metrics:

- mean utility;
- mean regret;
- sign accuracy;
- over-escalation rate on fallback targets;
- under-escalation rate on capture targets.

- [ ] **Step 3: Run active-k sweep**

Commands:

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --label-glob "research\local_validation\merged_labels_2026-03-30\*.labels.jsonl" `
  --output-dir research\local_validation\tacit_2026-05-19\mixed_main `
  --mode active-anchors `
  --k-values 1,2,4,8 `
  --seeds 0,1,2,3,4,5,6,7,8,9
```

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --label-glob "research\local_validation\logprob_holdout_smoke_2026-04-21_legacy_v2\labels\*.labels.jsonl" `
  --output-dir research\local_validation\tacit_2026-05-19\holdout `
  --mode active-anchors `
  --k-values 1,2,4,8 `
  --seeds 0,1,2,3,4,5,6,7,8,9
```

Go/no-go:

- Need active-k to improve at `k <= 4` or clearly reduce fallback over-escalation.

## 8. Task 5: Risk-Controlled Routing

**Files:**

- Modify: `eco_thinker/analysis/tacit_active.py`
- Modify: `tests/test_tacit_active.py`
- Modify: `eco_thinker/scripts/run_tacit_offline.py`
- Output: `risk_control_results.csv`
- Output: `risk_control_report.md`

- [ ] **Step 1: Write confidence-bound tests**

Required behavior:

- If anchor mean gap is positive but lower bound is negative, route to `b0`.
- If lower bound is positive, route to `b1`.
- If upper bound is non-positive, route to `b0`.
- Bound calculation must be deterministic for fixed anchor rows.

- [ ] **Step 2: Implement conservative gap bounds**

Implement:

- `mean_gap(anchor_rows) -> float`
- `standard_error_gap(anchor_rows) -> float`
- `normal_lcb(mean, se, z=1.64) -> float`
- `normal_ucb(mean, se, z=1.64) -> float`
- `risk_controlled_decision(anchor_rows, z=1.64) -> str`

Decision rule:

```text
choose always_b1 iff LCB(Delta u) > 0
choose always_b0 iff UCB(Delta u) <= 0
choose always_b0 as conservative default for boundary cases
```

- [ ] **Step 3: Evaluate fallback safety**

Compare:

- source-only best unified;
- random SASC;
- active TACIT;
- active TACIT + LCB.

Report:

- utility;
- regret;
- fallback over-escalation rate;
- capture recall;
- boundary abstention/conservative rate.

## 9. Task 6: Local Analysis Bundle And Paper-Ready Tables

**Files:**

- Modify: `eco_thinker/scripts/run_tacit_offline.py`
- Create outputs under: `research/local_validation/tacit_2026-05-19/`

- [ ] **Step 1: Add all-mode runner**

Command:

```powershell
python -m eco_thinker.scripts.run_tacit_offline `
  --preset main `
  --output-dir research\local_validation\tacit_2026-05-19
```

Expected outputs:

- `artifact_inventory.md`
- `mixed_main/fingerprint_report.md`
- `holdout/fingerprint_report.md`
- `mixed_main/target_type_prediction.md`
- `holdout/target_type_prediction.md`
- `mixed_main/active_anchor_report.md`
- `holdout/active_anchor_report.md`
- `mixed_main/risk_control_report.md`
- `holdout/risk_control_report.md`
- `tacit_summary.md`

- [ ] **Step 2: Run verification**

Commands:

```powershell
python -m pytest tests/test_tacit_features.py tests/test_tacit_active.py -q
python -m py_compile eco_thinker\analysis\tacit_features.py eco_thinker\analysis\tacit_active.py eco_thinker\scripts\run_tacit_offline.py
```

Expected:

```text
all TACIT tests pass
py_compile exits 0
```

- [ ] **Step 3: Decide local result status**

Write one of these labels into `tacit_summary.md`:

- `TACIT-positive`: C1-C3 pass; integrate as method.
- `TACIT-diagnostic-only`: C1 passes, C2/C3 weak; use as appendix diagnostic.
- `TACIT-negative`: C1 fails; keep as future work or limitation.

## 10. Task 7: Optional Remote Validation

Do this only if `tacit_summary.md` is `TACIT-positive` or `TACIT-diagnostic-only`.

**Remote target:** use AGENTS remote server:

```text
ssh -p 35435 root@connect.cqa1.seetacloud.com
remote_code_dir=/root/autodl-tmp/Auto-claude-code-research-in-sleep
```

**Required work:**

- Sync code and only necessary scripts/artifacts.
- Run smoke tests first.
- Run 2-3 validation cases only:
  - one `b1_capture`: T4 or T11/T12;
  - one `b0_fallback`: T6 or T8;
  - one boundary: T7 or a broad benchmark boundary case.
- Pull back only generated results, not caches/checkpoints.
- Close remote after completion.

Commands should be written to `research/运行命令与实验记录.md` before execution, then updated with actual exit status after execution.

Remote success criterion:

- TACIT active anchors choose different examples than random calibration, and the chosen examples improve target-type sign confidence or fallback safety.

## 11. Task 8: Paper Integration

Do this only if local or remote evidence is positive enough.

**Files:**

- Modify: `paper/sections/0_abstract.tex`
- Modify: `paper/sections/1_introduction.tex`
- Modify: `paper/sections/3_problem_setup.tex`
- Modify: `paper/sections/4_results.tex`
- Modify: `paper/sections/5_conclusion.tex`
- Modify: `paper/sections/A_appendix.tex`

- [ ] **Step 1: Update method framing**

Replace the method identity:

```text
Structure-Aware Tiny Calibration
```

with:

```text
Target-Adaptive Counterfactual Inference for Test-Time Compute
```

Only do this if TACIT is positive. If TACIT is diagnostic-only, keep SASC as main method and add TACIT as appendix analysis.

- [ ] **Step 2: Add method equations**

Add:

- target fingerprint `F_e`;
- posterior `p(z_e | F_e, A_k)`;
- utility gap `Delta_e = U_e(b1)-U_e(b0)`;
- conservative decision `choose b1 iff LCB_eta(Delta_e) > 0`.

- [ ] **Step 3: Add main result table**

Required rows:

- Source-only best unified;
- Target-only best fixed budget;
- Random-k SASC;
- TACIT active-k;
- TACIT active-k + LCB.

Required columns:

- utility;
- regret;
- fallback over-escalation;
- capture recall;
- label budget `k`.

- [ ] **Step 4: Add limitations**

State clearly:

- TACIT still uses a small number of target labels.
- Fingerprint posterior is evaluated on limited environments.
- If raw answer transitions are absent, first version uses utility traces as offline simulation.

## 12. Task 9: Final Verification And Claim Audit

Run:

```powershell
python -m pytest tests/test_tacit_features.py tests/test_tacit_active.py tests/test_objective_improvements.py tests/test_external_baselines.py -q
python -m py_compile eco_thinker\analysis\tacit_features.py eco_thinker\analysis\tacit_active.py eco_thinker\scripts\run_tacit_offline.py
rg -n "universal|dominates|solves label-free|full reproduction|guaranteed|SOTA|proves" paper\sections
```

Expected:

- tests pass;
- compile passes;
- claim audit has no uncaveated overclaims.

If TeX toolchain is still broken locally, compile on remote or record that PDF build remains blocked. Do not claim PDF build success without a successful build log.

## 13. Recommended Execution Order

Minimum local path:

1. Task 1: Artifact inventory.
2. Task 2: Fingerprint extraction.
3. Task 3: Target-type prediction.
4. Task 4: Active anchor simulation.
5. Task 5: Risk-controlled routing.
6. Task 6: Local summary and go/no-go.

Only after that:

7. Task 7: Remote validation.
8. Task 8: Paper integration.
9. Task 9: Final verification.

## 14. Estimated Timeline

- Local Task 1-2: half day.
- Local Task 3-5: one to two days.
- Local Task 6: half day.
- Remote Task 7: one remote session if artifacts are synced and smoke tests pass.
- Paper Task 8-9: one day after positive results.

Fastest credible path: **2-3 focused days for local evidence**, then decide whether remote validation is worth opening.

## 15. Current Status

- [x] TACIT concept proposed in `research/INNOVATIVE_METHOD_PROPOSAL_2026-05-19.md`.
- [x] This execution plan written in `research/TACIT_EXECUTION_PLAN_2026-05-19.md`.
- [x] TACIT code implementation completed for offline analysis.
- [x] TACIT local analysis run under `research/local_validation/tacit_2026-05-19/`.
- [x] TACIT execution result recorded in `research/TACIT_EXECUTION_RESULTS_2026-05-19.md`.
- [x] TACIT remote validation skipped because local go/no-go criteria were not met.
- [x] TACIT paper integration skipped because the current local result is `TACIT-negative`.

## 15.1 Execution Update: 2026-05-19

Implemented:

- `eco_thinker/analysis/tacit_features.py`
- `eco_thinker/analysis/tacit_active.py`
- `eco_thinker/scripts/run_tacit_offline.py`
- `tests/test_tacit_features.py`
- `tests/test_tacit_active.py`

Generated:

- `research/local_validation/tacit_2026-05-19/tacit_summary.md`
- `research/local_validation/tacit_2026-05-19/mixed_main/`
- `research/local_validation/tacit_2026-05-19/holdout/`

Result:

- Overall status: `TACIT-negative`.
- Fingerprint signal: failed.
- Active anchor signal: failed.
- Risk-control signal: failed under the utility/regret criteria.

Decision:

- Do not run remote validation in this pass.
- Do not integrate TACIT as the paper's main method.
- Keep TACIT as a future-work direction unless stronger unlabeled answer-transition features or more positive target environments are added.

## 16. Operations Log

Commands used to prepare this plan:

```powershell
Get-Content C:\Users\Administrator\.codex\skills\using-superpowers\SKILL.md
Get-Content C:\Users\Administrator\.codex\skills\writing-plans\SKILL.md
Get-Content -Encoding UTF8 research\INNOVATIVE_METHOD_PROPOSAL_2026-05-19.md
Get-ChildItem eco_thinker\analysis,eco_thinker\scripts,tests -File | Select-Object DirectoryName,Name | Sort-Object DirectoryName,Name
rg --files research\router_baselines research\local_validation research\remote_runs | rg "source_target_predictions\.jsonl|summary\.json|calibration|logprob|proxy|broad|balanced|objective"
Get-Content research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl -TotalCount 3
Get-Content eco_thinker\scripts\run_structure_aware_calibration.py -TotalCount 180
Get-Content eco_thinker\analysis\objective_improvements.py -TotalCount 220
Get-Content research\local_validation\merged_labels_2026-03-30\t1_qwen25_7b_l256.labels.jsonl -TotalCount 2
Get-Content research\local_validation\logprob_holdout_smoke_2026-04-21_legacy_v2\labels\t4.labels.jsonl -TotalCount 2
Get-Content research\local_validation\2026-04-22_log_prob_analysis\per_env_summary.json -TotalCount 80
```
