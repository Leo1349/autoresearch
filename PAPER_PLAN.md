# PAPER_PLAN

## Paper Identity

- Working title: `Source-Target Structure Matters for Shift-Robust Test-Time Compute`
- Target venue: `ICLR`
- Paper type: `Empirical diagnostic paper with a minimal adaptation method`
- Core thesis:
  `Shift-robust test-time compute is not mainly about finding a stronger unified router. It is governed by source-target structure, and tiny target-side calibration can recover much of the loss from target-agnostic transfer.`

## Non-Negotiable Writing Rules

- Every quantitative claim must be traceable to a file under `research/local_validation/`, `research/router_baselines/`, or `research/remote_runs/`.
- Do not compare `pool2` calibration against the strongest global learned router unless that comparison is explicitly qualified.
- Do not claim that `S2-only` uniformly dominates `S1+S2`; the balanced-256 evidence does not support that.
- Do not describe `T4` as a within-family shift. The paper-ready artifact is the Qwen target from `research/remote_runs/2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf`.
- Keep the paper on the final narrative:
  `shift-robust test-time compute`
  `source-target structure matters`
  `tiny calibration beats target-agnostic transfer`

## Claims-Evidence Matrix

| Claim | Evidence | Status | Section |
| --- | --- | --- | --- |
| Source composition determines whether transferable compute signal is preserved. | `research/local_validation/source_composition_formal_2026-03-30_balanced256/source_composition_report.md`; `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_report.md` | Supported, but with moderate effect size | Introduction, Results 4.1 |
| Target environments split into a stable `b1-capture` side and a conservative `b0-fallback` side. | `research/local_validation/target_taxonomy_calibration_formal_2026-03-30/target_taxonomy_calibration_report.md`; `research/local_validation/appendix_tables_2026-03-30_balanced256/appendix_tables.md` | Strongly supported | Introduction, Results 4.2 |
| Unified transfer policies pay a measurable mixture penalty on heterogeneous targets. | `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_report.md`; `research/local_validation/paper_bundle_t4_t6_t7_2026-03-30_balanced256/mixture_penalty/mixture_penalty_report.md`; `research/local_validation/paper_bundle_mixed_targets_2026-03-30/mixture_penalty/mixture_penalty_report.md` | Strongly supported | Introduction, Results 4.3 |
| Tiny target-side calibration over `{always_b0, always_b1}` recovers much of the unified-transfer loss. | `research/local_validation/target_taxonomy_calibration_formal_2026-03-30/target_taxonomy_calibration_report.md`; `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_report.md` | Strongly supported | Abstract, Results 4.4 |
| Calibration works by tracking target type rather than approximating a complex router. | `research/local_validation/appendix_tables_2026-03-30_balanced256/appendix_tables.md`; selection behavior tables in the `paper_bundle_*` directories | Strongly supported | Results 4.5, Appendix |

## Main Comparisons

### Protocol A: Mixed-target main protocol

- Train: `S1 + S2`
- Test: `T1 + T2 + T4 + T5 + T6`
- Balanced counts: `256` per environment
- Best unified policy:
  `delta_support_guard_b0_b1`
- Mixture penalty:
  utility gap `0.023`, regret gap `0.023`
- Tiny calibration baseline inside `pool2={always_b0, always_b1}`:
  best target-agnostic baseline is `always_b0`
- Key calibration result:
  `k=8` utility gain `+0.016`, regret reduction `+0.005`

### Protocol B: Holdout target protocol

- Train: `S2`
- Test: `T4 + T6 + T7`
- Balanced counts: `256` per environment
- Best unified policy:
  `delta_support_guard_b0_b1`
- Mixture penalty:
  utility gap `0.026`, regret gap `0.026`
- Tiny calibration baseline inside `pool2={always_b0, always_b1}`:
  best target-agnostic baseline is `always_b1`
- Key calibration result:
  `k=8` utility gain `+0.036`, regret reduction `+0.019`

## Section Plan

### 0. Abstract

- Problem:
  adaptive compute is usually framed as unified transfer; this breaks under heterogeneous shift.
- Approach:
  analyze source composition and target taxonomy, define mixture penalty, then test tiny target-side calibration.
- Hero numbers:
  holdout mixture penalty `0.026 / 0.026`
  holdout `k=8` calibration gain `+0.036 utility`, `+0.019 regret reduction`
- Tone:
  concise, evidence-first, no claims about universal routing wins.

### 1. Introduction

- Opening hook:
  reasoning effort is now a real deployment control, but robustness under shift is still under-specified.
- Gap:
  prior work emphasizes better unified controllers; our evidence shows structural heterogeneity is the core issue.
- Research questions:
  1. Which source environments contain transferable compute signal?
  2. How do targets differ in budget preference under shift?
  3. What is the cost of forcing one policy across heterogeneous targets?
  4. How much target-side evidence is needed to recover this loss?
- Contributions:
  source composition, target taxonomy, mixture penalty, tiny calibration.

### 2. Related Work

- Subtopics:
  1. adaptive test-time compute
  2. hidden-state probing and difficulty estimation
  3. cost-aware deployment and cascades
- Positioning:
  do not oversell novelty as “the first adaptive compute paper.”
  emphasize that our paper studies transfer failure structure, not a stronger general router.

### 3. Problem Setup

- Formalize:
  budgets, utility, regret, oracle budget
- Define:
  source/target protocols, source composition, target taxonomy, mixture penalty
- Tiny method:
  explicit selection equation for `pool2`
- Keep notation minimal and readable.

### 4. Results

- 4.1 Source composition matters
  use `fig_source_composition`
  key message: `S1-only` is weak; `S2` carries the positive signal; mixed source can help if it preserves that signal
- 4.2 Target taxonomy
  use `fig_target_taxonomy`
  key message: `T4` is the only stable `b1-capture` target; `T1/T2/T5/T6/T7` are conservative
- 4.3 Mixture penalty
  use `fig_mixture_penalty`
  key message: unified transfer pays a statistically significant structural cost
- 4.4 Tiny calibration
  use `fig_kshot_calibration_sweep`
  key message: `k≈8` is already enough for stable gains; `k≈24-32` is close to saturation
- 4.5 Why it works
  use `fig_selection_behavior`
  key message: calibration mostly identifies which side of the taxonomy the target belongs to

### 5. Conclusion

- Main lesson:
  shift-robust compute is a source-target structure problem.
- Practical takeaway:
  before designing a more complex router, measure target type and calibrate cheaply.
- Limitations:
  arithmetic-heavy tasks, controlled environment inventory, small budget menu.

### Appendix

- Environment inventory
- Bootstrap/significance tables
- Full calibration sweep
- Pool ablations
- Selection behavior tables
- Extended captions

## Figure Plan

| Figure | File | Purpose |
| --- | --- | --- |
| Fig. 1 | `figures/paper_2026-03-30_balanced256_v2/fig_source_composition.pdf` | Show that source choice affects whether transferable signal survives |
| Fig. 2 | `figures/paper_2026-03-30_balanced256_v2/fig_target_taxonomy.pdf` | Show target split into `b1-capture` vs `b0-fallback` |
| Fig. 3 | `figures/paper_2026-03-30_balanced256_v2/fig_mixture_penalty.pdf` | Quantify the structural cost of unified transfer |
| Fig. 4 | `figures/paper_2026-03-30_balanced256_v2/fig_kshot_calibration_sweep.pdf` | Show that tiny calibration works and saturates early |
| Fig. 5 | `figures/paper_2026-03-30_balanced256_v2/fig_selection_behavior.pdf` | Explain why calibration works |

## Appendix Table Plan

| Table | Source |
| --- | --- |
| Environment inventory | `research/local_validation/appendix_tables_2026-03-30_balanced256/appendix_tables.md` |
| Bootstrap significance | `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_report.md` |
| Calibration sweep | `research/local_validation/appendix_tables_2026-03-30_balanced256/appendix_tables.md` |
| Selection behavior | `research/local_validation/appendix_tables_2026-03-30_balanced256/appendix_tables.md` |

## Writing Priorities

1. Fix factual consistency before polishing prose.
2. Use exact comparison classes in every claim.
3. Prefer precise verbs over hype:
   `shows`, `indicates`, `suggests`, `recovers`, `pays a penalty`
4. Keep Results section argument-driven:
   claim -> evidence -> interpretation -> limitation.
