# Top-Conference Review Report: Shift-Robust Test-Time Compute Paper

Date: 2026-05-18 21:49:09 +08:00

Scope: paper-level critique, not code implementation. This report evaluates the current manuscript as if it were submitted to a top ML/NLP venue, identifies rejection risks, and proposes an actionable revision plan.

## 0. Current Verdict

My current review score would be: **Weak Reject / Borderline**.

The project has a real idea: target-agnostic test-time-compute routing breaks under heterogeneous shift, and a very small amount of target-side evidence can be a stronger practical intervention than another universal router. The paper also has unusually good artifact discipline, many sanity checks, and now a clearer boundary around adapted external baselines.

However, in its current manuscript form the paper is still vulnerable to a top-conference rejection for three reasons:

1. **The central story is overloaded.** The paper tries to be a theory paper, a calibration method paper, a broad benchmark paper, a proxy-failure paper, and an external-baseline reproduction paper at once.
2. **Several claims look stronger than the evidence warrants.** The abstract and introduction foreground exact identities, 36 residual checks, 28/28 classifications, and broad-benchmark macro wins, but some of these are algebraic, directional, or label-budget dependent rather than independent empirical victories.
3. **The baseline and deployment boundary is still fragile.** BEST-Route-BO1 and Lewis-Lim-style confidence rows are useful adapted checks, but a skeptical reviewer will not accept them as full external reproductions. SASC/tiny calibration is labeled target calibration, not a solved label-free router.

Best revision target: reposition the paper as a **diagnostic study plus minimal target-calibration remedy**, not as a universal new routing algorithm.

## 1. Strengths Worth Preserving

- **Timely problem framing.** Test-time compute is usually evaluated under a single policy transfer abstraction; the paper targets a real failure mode: source-target and target-target heterogeneity.
- **Clear empirical phenomenon.** The mixed-target and holdout protocols show measurable penalties for a single target-agnostic choice.
- **Minimal intervention is compelling.** A tiny target-side selector between `always_b0` and `always_b1` is a good scientific control: if such a small rule beats source transfer, the shift issue is real.
- **Negative proxy result is valuable.** The disagreement and log-probability failures help prevent overclaiming label-free deployment.
- **Improved baseline transparency.** The appendix now explicitly marks BEST-Route-BO1 and Lewis-Lim-style confidence as adaptations/boundary checks rather than exact reproductions.
- **Good recordkeeping and verification.** Existing tests, appendix tables, and execution logs make the work much more auditable than a typical rushed paper.

## 2. Major Rejection Risks and Fixes

### Risk 1: The Paper Has Too Many Main Claims

Evidence:

- The abstract is a single very dense paragraph containing source composition, target taxonomy, mixture penalty, SASC, power analysis, proxy failures, broad benchmark, and 28/28 classification.
- The introduction lists many contributions, including source composition, exact mixture penalty, sequential calibration, proxy taxonomy, broad benchmark, and two-regime diagnosis.
- Search anchor: `paper/sections/0_abstract.tex:1`, `paper/sections/1_introduction.tex:17-27`.

Why reviewers will object:

Top-conference reviewers reward a crisp claim. Here, each contribution is individually plausible, but together they read like a long experiment log. This makes the core novelty harder to remember and easier to attack.

Fix:

Collapse the main paper to **three claims**:

1. **Phenomenon:** heterogeneous targets create a measurable mixture penalty for target-agnostic test-time-compute policies.
2. **Mechanism:** source composition and target type explain when transfer collapses or succeeds.
3. **Remedy:** a tiny labeled target calibration split recovers the right constant-budget choice better than source-only transfer under the tested shifts.

Move 28/28 classification, exact residual sweeps, R107 answer-confidence, and broad auxiliary baselines to supporting evidence rather than headline claims.

Concrete writing change:

- Abstract should be 180-220 words.
- Contributions should be 3 bullets, not 6-7.
- Replace "verified across 36 data points" as a headline with "the identity provides a diagnostic accounting of the observed penalty".

### Risk 2: The Mixture-Penalty Theory Can Look Tautological

Evidence:

- `paper/sections/3_problem_setup.tex:45-76` defines mixture penalty and then proves an exact expression over the disadvantaged target set.
- `paper/sections/3_problem_setup.tex:101` says the proposition is "an algebraic identity rather than an empirical regularity."
- `paper/sections/1_introduction.tex:23` highlights residual below `2e-17` across 36 data points.

Why reviewers will object:

If the result is an algebraic identity after defining the disadvantaged set by the oracle split, then checking residuals to machine precision does not establish empirical generality. A reviewer may say: "This is true by construction; why is it a contribution?"

Fix:

Reframe this as a **diagnostic decomposition**, not as a major theorem.

Use this structure:

- Lemma: once target types and gaps are defined, macro mixture penalty decomposes as disadvantaged mass times average gap.
- Empirical result: the decomposition reveals that observed penalties are driven by a small number of target types, not by uniform degradation.
- Practical use: estimate target-type composition from a small calibration set; use it to predict whether unified transfer is brittle.

Add one predictive validation if possible:

- Leave-one-target-out: estimate disadvantaged mass/gap from calibration targets and predict the held-out mixture penalty sign/rank.
- Or predeclare the target split before computing the penalty and show the decomposition still explains the held-out protocol.

### Risk 3: `source_collapse` Is Mathematically and Narratively Fragile

Evidence:

- `paper/sections/3_problem_setup.tex:107` states: for pool `Pi_2={pi_b0, pi_b1}`, the empirically optimal source policy is `pi_b0` whenever `q_S < 0.5`.
- `paper/sections/1_introduction.tex:21` says `q_S1=0.070` collapses, while `q_S2=0.434` preserves discriminative transfer for richer ERM routers.

Why reviewers will object:

The raw fraction `q_S = Pr[oracle=b1]` is not generally enough to determine the best constant source policy under utility. The decision should depend on the **average utility gap** `E[u(b1)-u(b0)]`, not just whether fewer than half of examples have oracle `b1`, unless the regret/loss for choosing the wrong budget is symmetric. Also, the paper simultaneously uses `q_S2=0.434<0.5` as a source that preserves useful signal, which is easy to read as contradicting the proposition.

Fix:

Replace the theorem with a utility-gap criterion:

```text
For the two constant policies, the source-optimal choice is b1 iff
E_S[u(x,b1)-u(x,b0)] > 0.
```

Then define a weighted capture rate only if needed:

```text
q_S^w = positive utility mass / total absolute utility mass.
```

Only recover the `0.5` threshold under an explicit symmetric-gap assumption. This turns the current fragile theorem into a correct and more general statement.

Narrative fix:

- Distinguish **constant-policy collapse** from **richer-router discriminative capacity**.
- Do not imply that `q<0.5` alone makes a source useless.
- If S2 is useful because it contains larger or more learnable positive gaps, say that directly.

### Risk 4: The Method Novelty May Be Perceived as Too Small

Evidence:

- Main method selects between `always_b0` and `always_b1` using a small labeled target calibration split.
- `paper/sections/4_results.tex` repeatedly frames it as tiny calibration and acknowledges same-budget target-labeled fixed-budget is nearly tied in the broad benchmark.
- Broad benchmark: target-only best fixed budget is nearly tied with tiny calibration.

Why reviewers will object:

A reviewer may ask: "Is the method just pick the better of two fixed budgets on 8 labeled target examples?" If yes, this is a strong diagnostic but a weak algorithmic contribution.

Fix:

Lean into the scientific contribution:

- Rename/position SASC as **Minimal Target Calibration** or **Structure-Aware Screening**, not a general routing algorithm.
- Make the baseline "same-k target-only best fixed budget" central and honest.
- Claim: "the surprising result is that such a small target-side measurement beats more elaborate source-only transfer under shift."

Optional experiment:

- Add a label-efficiency curve comparing `k=2,4,8,16` for SASC, same-k best fixed budget, and source transfer.
- Report probability of choosing the correct target type, not only utility.

### Risk 5: Label-Free Deployment Remains Unsolved

Evidence:

- `paper/sections/3_problem_setup.tex:135` says the threshold reduces calibration cost to zero once a validation estimate of `alpha(b0)` is available.
- `paper/sections/3_problem_setup.tex:166` says metric-aware variants are labeled upper-bound analyses.
- `paper/sections/4_results.tex:194-219` states proxy ablations are negative and label-free deployment is not solved.

Why reviewers will object:

The paper sometimes sounds like it offers deployable target adaptation, but the reliable variant uses labels or correctness-derived utility/regret. Even `alpha(b0)` estimation requires labeled validation unless the deployment system has external correctness feedback.

Fix:

Use a precise label-budget taxonomy:

- **Zero target labels:** source-only transfer and purely generation-side proxies.
- **Small target labels:** SASC/tiny calibration.
- **Target metric oracle / upper bound:** utility, regret, accuracy-derived variants.

In abstract and intro, avoid any phrasing that could be read as "label-free solved." Say:

```text
The reliable remedy is small labeled target calibration; fully label-free routing remains open.
```

### Risk 6: External Baselines Are Useful but Not Yet Submission-Proof

Evidence:

- `paper/sections/2_related_work.tex:11-14` clarifies BEST-Route-BO1 is budget-only and not a full reproduction.
- `paper/sections/A_appendix.tex` external baseline scope table says Lewis-Lim answer-confidence rows are boundary checks, not full reproductions.
- R107 answer-confidence mostly behaves like `always_b1`: selected `b1` for 253 examples, `b0` for 3, with 246/256 missing-confidence fallbacks.

Why reviewers will object:

External-method rows can backfire if they look like strawman reproductions. BEST-Route requires model routing, best-of-n sampling, and reward/proxy traces; Lewis-Lim confidence requires original instrumentation. The current artifacts do not support exact reproduction.

Fix:

Keep adapted baselines, but change their role:

- Main table: fixed budgets, source-trained internal routers, target-only same-k comparator, SASC.
- Appendix: BEST-Route-BO1 and Lewis-Lim-style confidence as **artifact-compatible adaptations**.
- Related work: explicitly state "we do not claim to beat full BEST-Route or full Lewis-Lim under their native artifacts."

Recommended external-baseline supplement:

1. Run answer-confidence on one clear `b0`-fallback target, not only T12/StrategyQA where `b1` is correct. This tests whether the confidence gate wrongly escalates in fallback regimes.
2. Add a "baseline capability matrix" with columns: source labels, target labels, uses hidden states, uses best-of-n traces, uses model choice, uses budget choice, official reproduction or adaptation.
3. Add an oracle upper-bound row clearly separated from real methods.

### Risk 7: Broad Benchmark Is Directional, But the Abstract Still Makes It Feel Like a Main Result

Evidence:

- `paper/sections/4_results.tex:226-247` says broad benchmark uses 32-example target splits and should be read as directional.
- Tiny calibration has best macro utility, but Short-CoT has slightly lower macro regret and confidence intervals overlap.
- `paper/sections/1_introduction.tex:27` and `paper/sections/0_abstract.tex:1` still foreground broad validation and 28/28 agreement.

Why reviewers will object:

Small `n=32` per case plus overlapping intervals cannot support a strong leaderboard or robust universal classification claim. The paper does acknowledge this, but the abstract/introduction still sound too assertive.

Fix:

Use broad benchmark only as **external sanity check**:

- "Directional support across modern models" rather than "validation".
- Do not cite best macro utility as a main win unless paired with regret caveat.
- Move detailed task-consistency claims to appendix or limitations.

If remote budget allows:

- Upgrade 2-3 strategically chosen broad cases to `n=256`: one clear fallback, one clear capture, one boundary case such as CommonsenseQA.
- Use these as paper-grade validations; keep the rest as broad directional sweep.

### Risk 8: Utility Scale and `lambda=0.001` Need Sensitivity

Evidence:

- `paper/sections/3_problem_setup.tex:12` fixes `lambda=0.001` in all reported experiments.
- Many target classifications depend on whether `Delta alpha <= lambda Delta c`.

Why reviewers will object:

Cost-quality tradeoffs are subjective. If target type flips under small changes to `lambda`, the taxonomy may be an artifact of one utility scale.

Fix:

Add a lambda sensitivity table:

- `lambda in {0, 0.0005, 0.001, 0.002, 0.005}`.
- Report target classifications, mixture penalty sign, and SASC-vs-unified gains.
- If some cases flip, present flip thresholds rather than hiding them.

This can likely be computed from existing per-budget accuracy/cost artifacts without expensive new generation.

### Risk 9: Scoring Conventions Are Hard to Follow

Evidence:

- The paper distinguishes exact-match and parser-based loose accuracy.
- T4 is strong under parser-based loose accuracy but weaker under exact scoring.
- `paper/sections/3_problem_setup.tex:139` and `paper/sections/4_results.tex` mix main-study, low-accuracy holdout, broad benchmark, and loose rebuild language.

Why reviewers will object:

Metric switching creates suspicion even when justified. A skeptical reviewer may ask whether the main taxonomy depends on a parser choice.

Fix:

Add a one-page "metric contract" table near the start of Results:

- Main protocol metric.
- Holdout metric.
- Loose parser rebuild purpose.
- Which claims depend on which metric.

Then keep headline claims on one scoring convention and treat the other as robustness.

### Risk 10: Related Work Positioning Is Still Too Thin

Evidence:

- `paper/sections/2_related_work.tex` is concise and mostly defensive.
- The paper names BEST-Route and confidence/early-stop work but does not deeply compare assumptions and artifact contracts.

Why reviewers will object:

Top venues expect clear positioning against routing, cascades, early exit, self-consistency, adaptive compute, and domain adaptation. If the method is simple, related work must explain why the simplicity is the point.

Fix:

Rewrite related work around contrasts:

- **Query-level routers:** optimize per-example routing under matched deployment; this paper studies cross-environment transfer failure.
- **Cascades/early exit:** reduce compute under confidence assumptions; this paper shows confidence-like proxies can fail under shift.
- **Best-of-n / reward routing:** require artifacts not present in fixed-budget traces; this paper isolates budget transfer.
- **Domain adaptation/calibration:** closest conceptual family; small target evidence beats source-only transfer.

## 3. What a Harsh Reviewer Might Say

Likely reviewer critique:

> The paper has many experiments, but the theoretical contribution is mostly definitional and the main method is a small labeled validation split selecting between two constant policies. The external baselines are adaptations rather than faithful reproductions. The broad benchmark is underpowered, and the abstract overstates 28/28 agreement despite several directional/diagnostic components.

Best rebuttal after revision:

> We do not claim a universal router or full reproduction of all external systems. Our contribution is to isolate and quantify a source-target structural failure mode in adaptive compute transfer, show that it appears across controlled and broad settings, and demonstrate that minimal target-side evidence can outperform target-agnostic transfer. We now present the theory as a diagnostic decomposition, explicitly separate label regimes, and report sensitivity to utility scale and scoring convention.

## 4. Priority Revision Plan

### P0: Must Fix Before Submission

1. Rewrite abstract and introduction around three claims only.
2. Replace or qualify the `q_S < 0.5` source-collapse theorem with a utility-gap criterion.
3. Reframe mixture-penalty exactness as diagnostic accounting, not main theorem novelty.
4. Add a single protocol inventory table and fix all mixed/holdout/T11/T12/T8 naming inconsistencies.
5. Add lambda sensitivity or flip-threshold analysis.
6. Add a label-budget taxonomy table and explicitly state disjoint calibration/test splits.
7. Downgrade broad benchmark wording from "validation" to "directional external support" unless more `n=256` cases are added.
8. Make external baseline scope impossible to misread: adaptation, not full reproduction.
9. Replace example-level or seed-only significance with hierarchical/cluster-robust uncertainty where claims depend on a small number of target environments.

### P1: Strongly Recommended

1. Run answer-confidence baseline on a fallback target to test whether it wrongly escalates to `b1`.
2. Add leave-one-target-out or predeclared-split mixture-penalty prediction.
3. Add a compact metric-contract table.
4. Add same-k target-only fixed-budget comparator to the main narrative, not only broad discussion.
5. Shorten proxy ablation discussion in the main text; move most detail to appendix.

### P2: Nice If Time Allows

1. Upgrade 2-3 broad benchmark cases to `n=256`.
2. Add reviewer-facing artifact checklist.
3. Add one figure showing source composition, target type, and selected budget in a single visual.
4. Add a "what this paper does not claim" paragraph near the end of the introduction.

## 5. Two-Week Execution Plan

Day 1-2:

- Rewrite abstract to one crisp paragraph.
- Reduce contributions to three.
- Add "does not claim" paragraph.
- Create baseline/label-budget taxonomy table.

Day 3-4:

- Fix source-collapse theorem.
- Reframe mixture-penalty proposition.
- Add metric-contract table.
- Add lambda sensitivity from existing artifacts if possible.

Day 5-7:

- Run or compute answer-confidence on at least one fallback target.
- Add leave-one-target-out mixture penalty or target-type prediction check.
- Decide whether broad benchmark gets additional `n=256` remote runs.

Day 8-10:

- Integrate revised experiments.
- Move excessive appendix-like material out of main Results.
- Audit every sentence containing "exact", "universal", "verified", "correct", "label-free", "dominates", "reproduction".

Day 11-14:

- Recompile paper.
- Run tests and artifact checks.
- Produce final response-to-reviewer style internal memo.
- Freeze main claims and submission checklist.

## 6. Recommended Claim Set After Revision

Safe main claim:

> Under heterogeneous source-target shift, target-agnostic adaptive-compute transfer pays a measurable mixture penalty. A small labeled target calibration split is often enough to identify whether a deployment environment should use the direct or short-CoT budget, while common label-free generation-side proxies fail for identifiable structural reasons.

Claims to avoid:

- "We solve label-free adaptive compute routing."
- "Tiny calibration dominates all baselines."
- "We fully reproduce BEST-Route or Lewis-Lim."
- "28/28 proves the taxonomy."
- "The exact residual validates the theorem empirically."

## 7. Operations and Command Log

This review did not run remote experiments and did not modify paper/code files. It created this report and launched read-only subagent reviews.

Commands run locally:

```powershell
Get-Content C:/Users/Administrator/.codex/skills/using-superpowers/SKILL.md
Get-Content C:/Users/Administrator/.codex/skills/brainstorming/SKILL.md
Get-Content paper/sections/0_abstract.tex
Get-Content paper/sections/1_introduction.tex
Get-Content paper/sections/2_related_work.tex
Get-Content paper/sections/5_conclusion.tex
rg -n "\section|\subsection|\paragraph|\begin\{table|\\caption|Protocol|BEST-Route|broad benchmark|T11|T12|mixture|calibration|proxy|low-accuracy|External and adapted|answer-confidence" paper/sections/3_problem_setup.tex paper/sections/4_results.tex paper/sections/A_appendix.tex
$l=Get-Content paper/sections/3_problem_setup.tex; $l[0..180]
$l=Get-Content paper/sections/4_results.tex; $l[0..110]
$l=Get-Content paper/sections/4_results.tex; $l[180..290]
rg -n "correct classifications|28/28|correctly|exact|dominates|solved|label-free|universal|state-of-the-art|official|oracle|upper bound|tiny calibration|broad benchmark|BEST-Route|Lewis|Lim|answer-confidence" paper/sections/0_abstract.tex paper/sections/1_introduction.tex paper/sections/2_related_work.tex paper/sections/3_problem_setup.tex paper/sections/4_results.tex paper/sections/5_conclusion.tex paper/sections/A_appendix.tex
$l=Get-Content paper/sections/A_appendix.tex; $l[640..890]
Get-ChildItem research | Sort-Object Name | Select-Object Name,Length,LastWriteTime
Get-Content research/复盘记录规范.md
Get-Content research/运行命令与实验记录.md -Tail 80
Get-Content research/项目已完成工作记录.md -Tail 80
Get-Content C:/Users/Administrator/.codex/skills/dispatching-parallel-agents/SKILL.md
Get-Content C:/Users/Administrator/.codex/skills/subagent-driven-development/SKILL.md
Get-Date -Format "yyyy-MM-dd HH:mm:ss K"
```

Subagents launched:

- `019e3b58-8caa-7ae1-b8fa-c98b688d531a` / Pauli: theory, theorem boundaries, internal consistency.
- `019e3b58-8d24-7583-9cad-a3970a755641` / Anscombe: experiments, baselines, statistics, fairness.
- `019e3b58-8d7a-7c00-9804-93c757fc4aad` / Banach: writing, story, related work, reviewer psychology.

Main completed work in this review:

- Inspected current abstract, introduction, related work, problem setup, results, conclusion, and appendix baseline additions.
- Identified top-conference rejection risks.
- Proposed a P0/P1/P2 revision plan.
- Created this auditable review report.

Pending:

- Integrate returned subagent comments if they add distinct findings.
- Convert P0 items into concrete paper edits and experiment jobs.

## 8. Subagent Review Integration

Date: 2026-05-18, after the initial report draft.

Three read-only subreviews returned. Their independent findings reinforce the main verdict and add several concrete P0 issues.

### 8.1 Theory Review: Pauli

Agent: `019e3b58-8caa-7ae1-b8fa-c98b688d531a`.

Distinct findings to absorb:

1. **Policy input is formally inconsistent.** `policy(x, env)` suggests the policy can observe environment identity, but the mixture-penalty argument assumes a target-agnostic policy cannot switch by environment. Fix by defining policy inputs explicitly: deployment policy sees `x` and source-trained parameters, not target identity unless in the target-wise oracle diagnostic.
2. **Three-budget oracle and two-policy taxonomy are mixed.** The paper starts with `{b0,b1,b2}` but most theory and calibration are over `{always_b0, always_b1}`. Fix by calling the taxonomy "pool-2-relative" unless extending it to all three budgets.
3. **Ceiling-bound wording is too strong.** A threshold around `0.904` cannot certify fallback cases whose `alpha(b0)` is around `0.852`. Fix by separating certified ceiling cases from empirically supported general-boundary cases.
4. **Sample-complexity proposition is empirical, not formal.** A bound should depend on the true calibration margin `|Delta_e|`; distance from ceiling can only be a proxy under extra assumptions.
5. **"Calibration cost zero" is misleading.** Estimating `alpha(b0)` still uses target labels or correctness feedback. Fix to "reduces b1/calibration evaluations" and certify only with a confidence bound such as `lower CI(alpha_b0) > alpha*`.

### 8.2 Experiment and Baseline Review: Anscombe

Agent: `019e3b58-8d24-7583-9cad-a3970a755641`.

Distinct findings to absorb:

1. **Main protocol inventory is inconsistent.** Results text uses both `T1+T2+T4+T5` and `T1+T2+T4+T5+T6` for the mixed protocol; other text calls the setup "T1--T8" while appendix inventory omits `T3` and treats `T8` as robustness. Fix with a single authoritative protocol table.
2. **Scoring convention changes alter effect size.** T4 has `Delta u=+0.118` under parsed/loose scoring but about `+0.014` under exact scoring; 4-target holdout mixture penalty is `0.0035` exact and `0.0260` loose. Fix by choosing one primary scorer and reporting the other as sensitivity with margins and intervals.
3. **Significance may be pseudo-replicated.** Example-level bootstrap and 50 seed runs do not replace environment-level independence when there are only 3-5 target environments. Fix with hierarchical bootstrap or cluster-robust resampling over environments and seeds.
4. **External baseline fidelity remains limited.** BEST-Route-BO1 and Lewis-Lim confidence should stay adapted diagnostic baselines unless official traces/implementations are used. Toy tests in `tests/test_external_baselines.py` verify mechanics, not reproduction fidelity.
5. **Calibration information access must be explicit.** SASC uses target labels/utility while most source baselines do not. Fix by comparing against same-label-budget methods in the main fairness comparison and isolating label-free proxies as a separate deployment-realistic setting.
6. **Ceiling/floor language has contradictions.** Statements implying all below-ceiling cases are `b1`-capture conflict with T8-like low-accuracy `b0`-fallback. Fix by calling the ceiling rule a one-sided sufficient condition.

### 8.3 Writing and Reviewer-Psychology Review: Banach

Agent: `019e3b58-8d7a-7c00-9804-93c757fc4aad`.

Distinct findings to absorb:

1. **The abstract is too long and too dense.** It reads like a compressed appendix. Fix by removing T11/T12, 36 residual checks, 28/28, and most proxy taxonomy details from the abstract.
2. **"Only T4 is b1-capture" conflicts with T11/T12 unless scoped.** Fix every occurrence to say "in the main protocol only T4; two independently scaled validation environments later confirm the b1-capture side."
3. **Method victory comparison is too narrow.** If SASC only beats the same two-policy target-agnostic pool while target-only best fixed budget nearly ties it, present it as a minimal diagnostic intervention rather than a new SOTA router.
4. **Related work risks strawman framing.** Add a closest-work table showing whether prior methods use target labels, per-query routing, hidden states, reward traces, model choice, budget choice, and cross-environment shift.
5. **Limitations arrive too late.** Add a scope statement near the end of the introduction: controlled three-budget setting, labeled calibration, and adapted baseline reproductions.

### 8.4 Updated Submission Gate

Before treating the manuscript as submission-ready, the next paper-editing pass should produce these concrete artifacts:

1. Protocol inventory table.
2. Metric-contract table.
3. Label-budget/baseline-fidelity table.
4. Corrected source-collapse theorem.
5. Rewritten abstract and three-bullet contribution list.
6. Hierarchical uncertainty analysis or downgraded significance language.
7. Lambda sensitivity / flip-threshold table.
8. Cleaned claim audit for the words `exact`, `verified`, `correct`, `universal`, `label-free`, `dominates`, and `reproduction`.
