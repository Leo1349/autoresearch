# Experiment Plan

**Problem**: Budget decisions learned for adaptive reasoning may fail under distribution shift, causing high-regret under-thinking or over-thinking.
**Method Thesis**: Use prefill-time features to jointly predict `value-of-compute` and `budget-decision risk`, then apply a conservative fallback on high-risk samples.
**Date**: 2026-03-23

## Claim Map

| Claim | Why It Matters | Minimum Convincing Evidence | Linked Blocks |
|-------|-----------------|-----------------------------|---------------|
| C1: utility target > difficulty target | 证明论文不是换皮 difficulty paper | value router consistently beats difficulty router on regret / Pareto | B1, B2 |
| C2: adaptive policy degrades under shift | 支撑整篇文章的问题动机 | value-only router has clear OOD regret increase | B1, B3 |
| C3: shift-aware + risk-aware policy reduces high-regret errors | 支撑方法的核心贡献 | full model reduces OOD regret and catastrophic under-thinking with limited extra cost | B3, B4 |

## Paper Storyline

- Main paper must prove:
  - budget reliability under shift is a real problem
  - utility prediction is a better budget target than difficulty
  - shift-aware + risk-aware policy lowers OOD regret
- Appendix can support:
  - extra seeds
  - additional BBH subsets
  - extra parser details
  - more risk label variants
- Experiments intentionally cut:
  - giant benchmark sweep
  - larger controller architectures
  - long reasoning-trace critics

## Experiment Blocks

### Block 1: Pipeline Sanity and Budget Ladder Validation

- Claim tested:
  - `B0/B1/B2` are well-defined and produce meaningful utility differences
- Why this block exists:
  - Without stable budgets, the rest of the project has no valid supervision
- Dataset / split / task:
  - GSM8K pilot subset
  - 50-100 samples per environment
- Compared systems:
  - B0 / B1 / B2 only
- Metrics:
  - parser success rate
  - average cost per budget
  - average accuracy per budget
  - utility distribution
- Setup details:
  - `Llama-3-8B-Instruct`
  - `Direct`, `Short-CoT`, `Structured-CoT`
  - `B2 = N4, temperature 0.7`
- Success criterion:
  - costs are monotonic
  - parser is stable
  - at least a nontrivial fraction of samples have budget-dependent utility differences
- Failure interpretation:
  - budget ladder or parser design must be revised
- Table / figure target:
  - internal sanity table, not main paper
- Priority:
  - MUST-RUN

### Block 2: Utility Target vs Difficulty Target

- Claim tested:
  - utility is the correct budget supervision target
- Why this block exists:
  - directly defends the novelty boundary against difficulty-based nearest neighbors
- Dataset / split / task:
  - source environments on GSM8K and BBH pilot/full subsets
- Compared systems:
  - Always-B0
  - Always-B1
  - Always-B2
  - Difficulty Router
  - Value Router
- Metrics:
  - average regret
  - normalized cost
  - Accuracy-Cost Pareto
- Setup details:
  - same backbone
  - same feature set
  - only supervision target differs
- Success criterion:
  - Value Router outperforms Difficulty Router on regret and Pareto
- Failure interpretation:
  - utility definition or feature design is weak
- Table / figure target:
  - Main Table 1
  - Figure 3 left panel
- Priority:
  - MUST-RUN

### Block 3: OOD Failure of Ordinary Adaptive Policies

- Claim tested:
  - in-distribution budget policies do not stay reliable under shift
- Why this block exists:
  - supports the paper's core problem statement
- Dataset / split / task:
  - source: GSM8K + BBH source environments
  - target: structured prompt shift, MATH-500, Qwen2.5 model shift
- Compared systems:
  - Difficulty Router
  - Value Router
  - fixed B0/B1/B2
- Metrics:
  - OOD regret
  - worst-group regret
  - OOD Pareto
- Setup details:
  - train on source only
  - evaluate unchanged policy on target
- Success criterion:
  - Value Router shows clear regret increase from ID to OOD
- Failure interpretation:
  - shift design may be too weak
- Table / figure target:
  - Main Table 1
  - Figure 3 right panel
- Priority:
  - MUST-RUN

### Block 4: Shift-Aware and Risk-Aware Full Policy

- Claim tested:
  - group-robust training and risk-aware fallback reduce OOD regret
- Why this block exists:
  - this is the main method block
- Dataset / split / task:
  - same source/target setup as Block 3
- Compared systems:
  - Value Router
  - Value + Group Robust
  - Value + Risk
  - Full: Value + Group Robust + Risk + Fallback
- Metrics:
  - OOD regret
  - worst-group regret
  - catastrophic under-thinking rate
  - budget calibration ECE
  - extra cost overhead
- Setup details:
  - same backbone and features
  - only objective/policy changes
- Success criterion:
  - Full method reduces OOD regret and catastrophic under-thinking with modest cost increase
- Failure interpretation:
  - risk target is not well-defined or fallback is too conservative
- Table / figure target:
  - Main Table 2
  - Figure 4
- Priority:
  - MUST-RUN

### Block 5: Failure Analysis and Simplicity Defense

- Claim tested:
  - the method's value comes from problem-aligned policy design, not from extra complexity
- Why this block exists:
  - defend elegance and understand remaining limitations
- Dataset / split / task:
  - selected OOD environments
- Compared systems:
  - Full model
  - no-risk
  - difficulty baseline
- Metrics:
  - qualitative error taxonomy
  - per-type regret
  - per-type under-thinking rate
- Setup details:
  - manually inspect 8-12 representative cases
- Success criterion:
  - failure modes are interpretable and align with the proposed risk mechanism
- Failure interpretation:
  - risk head may collapse to generic difficulty
- Table / figure target:
  - Figure 5 or appendix qualitative figure
- Priority:
  - MUST-RUN

## Run Order and Milestones

| Milestone | Goal | Runs | Decision Gate | Cost | Risk |
|-----------|------|------|---------------|------|------|
| M0 | pipeline sanity | B0/B1/B2 pilot on S1/S2/T1/T4 | parser stable, budgets meaningful | low | parser failure |
| M1 | fixed baselines | Always-B0/B1/B2 full pilot | utility labels stable | low-medium | B2 variance too large |
| M2 | supervision test | Difficulty Router vs Value Router | value beats difficulty on source | low | utility target weak |
| M3 | OOD diagnosis | evaluate value policy on target envs | visible OOD regret exists | medium | shift too weak |
| M4 | full method | train/eval group+risk+fallback | OOD regret drops | medium | risk label bad |
| M5 | polish | seeds, ablations, failure cases | main paper tables covered | medium | schedule creep |

## Compute and Data Budget

- Total estimated GPU-hours:
  - pilot: `20-50`
  - minimum paper loop: `160-370`
- Data preparation needs:
  - GSM8K
  - BBH subset
  - MATH-500
  - parser normalization
- Human evaluation needs:
  - no formal human eval required
  - manual inspection for failure cases only
- Biggest bottleneck:
  - budget labeling cost for `B2`

## Risks and Mitigations

- Risk:
  - `B2` labels too noisy
- Mitigation:
  - reduce `N`, repeat on subset, downweight near-tie samples

- Risk:
  - risk head becomes another difficulty predictor
- Mitigation:
  - test multiple risk label constructions and analyze correlation with difficulty

- Risk:
  - OOD gap too small
- Mitigation:
  - strengthen prompt/model shift before scaling up

- Risk:
  - parser contaminates utility labels
- Mitigation:
  - unit tests + manual audit on pilot subset

## Final Checklist

- [ ] Main paper tables are covered
- [ ] Novelty is isolated
- [ ] Simplicity is defended
- [ ] Shift-aware contribution is justified
- [ ] Nice-to-have runs are separated from must-run runs
