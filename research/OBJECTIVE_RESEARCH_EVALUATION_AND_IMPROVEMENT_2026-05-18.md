# Objective Research Evaluation And Improvement Plan

Date: 2026-05-18 22:46:01 +08:00

Scope: objective scientific evaluation after the P0 local manuscript revision. This document asks what can still be improved as a research project, not only what makes the paper easier to review.

## 1. Executive Assessment

Overall assessment: **promising but not yet fully mature**.

The work has a real scientific center: adaptive test-time compute should not be studied only as a single transferable routing problem, because source composition and target heterogeneity can change which budget is optimal. The strongest contribution is the empirical diagnosis that tiny target-side evidence can beat target-agnostic transfer under controlled shift. This is a meaningful and timely observation.

The current weakness is that the evidence is still narrower than the ambition. The method is intentionally simple, the theory is mostly diagnostic accounting, the broad benchmark is directional, and external baselines are artifact-compatible adaptations rather than native reproductions. A strong version of this work should therefore present itself as a **careful empirical/mechanistic study with a minimal calibration remedy**, not as a new universal routing algorithm.

Best target identity for the paper:

> A shift-robust test-time-compute diagnostic paper: heterogeneous targets create a measurable cost for target-agnostic transfer, and small labeled target calibration is a surprisingly strong and honest baseline.

## 2. Scientific Strengths

### 2.1 The Problem Is Real

The project addresses a real deployment problem. Test-time compute is increasingly exposed as a controllable resource, but the field often evaluates policies under relatively homogeneous settings. Studying whether routing transfers across prompt, model, and domain shifts is scientifically valuable.

### 2.2 The Minimal Remedy Is A Good Scientific Control

SASC/tiny calibration is simple, but that simplicity is a strength if framed correctly. If selecting between `always_b0` and `always_b1` with a few target labels beats source-only transfer, then the conclusion is not "we invented a complex router"; it is "the source-only transfer abstraction is missing essential target structure."

### 2.3 The Negative Proxy Results Are Useful

The disagreement and log-probability failures are not just failed baselines. They identify why common generation-side signals can be misleading under shift. This is valuable because it prevents the paper from pretending that label-free deployment is solved.

### 2.4 The Project Has Good Research Hygiene

The project has unusually strong recordkeeping: remote runs, logs, test files, baseline scope tables, review reports, and execution plans. This matters because the paper is evidence-heavy; without auditability, the many protocols would look suspicious.

## 3. Core Limitations

### 3.1 The Evidence Is Still Environment-Light

The main controlled protocols rely on a small number of source and target environments. This is acceptable for a diagnostic study, but weak for claims about generality. The broad benchmark expands coverage, but each case has only 32 target examples, so it cannot carry strong leaderboard or taxonomy claims.

Improvement:

- Treat main protocols as causal/diagnostic evidence.
- Treat broad benchmark as directional stress test.
- Add a few paper-grade `n=256` replications for carefully selected broad cases.

Priority cases:

1. A clear `b0`-fallback broad case, such as MATH-500.
2. A clear `b1`-capture case already suggested by broad results.
3. A boundary case such as CommonsenseQA where model capability changes the decision.

### 3.2 Statistical Inference Needs Environment-Level Treatment

Within-environment bootstrap and many calibration seeds help estimate example-level and seed-level variability, but they do not replace environment-level uncertainty. With 3-5 target environments, a reviewer can reasonably worry about pseudo-replication.

Improvement:

- Add hierarchical bootstrap over environment and example.
- Add leave-one-target-out analysis.
- Report environment-level effect consistency, not only aggregate utility.
- Avoid `p<0.001` style language unless the test resamples the correct unit.

Minimum acceptable addition:

```text
For each protocol, report whether the sign of the mixture penalty and SASC gain survives leave-one-target-out deletion.
```

### 3.3 The Utility Weight `lambda` Is A Major Sensitivity Axis

The taxonomy depends on `Delta alpha <= lambda Delta c`. A single fixed `lambda=0.001` is not enough to convince readers that the phenomenon is robust rather than a cost-scaling artifact.

Improvement:

- Report flip thresholds for each target:

```text
lambda_flip = Delta alpha / Delta c
```

- Add a table for `lambda in {0, 0.0005, 0.001, 0.002, 0.005}`.
- Show which conclusions are stable and which are policy choices.

Best framing:

> The taxonomy is not universal across all cost preferences; it is a cost-sensitive deployment diagnosis. We therefore report the lambda intervals over which each target type is stable.

### 3.4 The Method Is Simple Enough That Fairness Comparators Must Be Central

Because SASC is essentially a small target-labeled selector over a tiny policy pool, the paper must foreground same-label-budget comparators. Otherwise readers may think the method wins because it has target labels and baselines do not.

Improvement:

- Put `Target-Only Best Fixed Budget` in the main table, not only broad benchmark discussion.
- Report SASC versus:
  - same-k best fixed budget over `{b0,b1}`;
  - same-k best fixed budget over `{b0,b1,b2}`;
  - source-only zero-shot routers;
  - oracle split as upper bound.

Interpretation:

- If SASC mostly ties same-k best fixed budget, that is not fatal.
- It means the scientific message is: **small target measurement beats source transfer**.

### 3.5 External Baselines Are Still Boundary Checks

BEST-Route-BO1 and Lewis-Lim-style confidence are useful, but they are not native reproductions. The paper now states this more honestly, but the research project would be stronger with one of two choices:

Option A: native reproduction path.

- Use official implementation and required traces if feasible.
- Re-run under that method's native artifact contract.

Option B: strict diagnostic path.

- Remove external-baseline competitive framing.
- Present them only as artifact-compatible sanity checks.
- Make internal fairness comparators the main comparison.

Current recommendation: choose Option B unless native traces can be obtained quickly.

### 3.6 The Theory Is Descriptive, Not Predictive Yet

The mixture-penalty decomposition is useful but algebraic. The source-collapse proposition is now more correct, but still mostly diagnostic. To become a stronger theory contribution, the paper needs a prediction that is not true by definition.

Improvement:

- Predeclare target type from a small calibration subset, then predict mixture penalty sign/magnitude on held-out target examples.
- Estimate source transferability from source-side utility gap and show it predicts source ranking.
- Create a simple generative model of environment mixtures and derive when target calibration beats source transfer.

Minimum acceptable addition:

```text
Leave-one-environment-out: estimate the disadvantaged-side gap distribution from all but one target, then predict whether adding the held-out target increases or decreases mixture penalty.
```

### 3.7 Prompt-Format Artifacts Need A Sanity Check

The broad benchmark has severe structured-prompt shift where `alpha(b0)` can be near zero. This is useful as a stress test, but it may be read as an artifact of the prompt wrapper.

Improvement:

- Add a small prompt-sensitivity check on 2-3 broad cases.
- Compare the structured target prompt against a milder target prompt.
- Report whether the target type persists.

If prompt sensitivity cannot be run:

- Explicitly state that the broad benchmark is a severe prompt-shift stress test and does not estimate average deployment performance.

## 4. Highest-Value Next Experiments

### Experiment 1: Lambda Flip-Threshold Table

Goal: show which target types are stable under cost preference changes.

Inputs needed:

- Existing per-environment `alpha(b0)`, `alpha(b1)`, `cost(b0)`, `cost(b1)`.

Outputs:

- `lambda_flip` per environment.
- target type under multiple lambda values.
- note which claims rely on `lambda=0.001`.

Why it matters:

This directly addresses a core validity concern and should be cheap because it uses existing artifacts.

### Experiment 2: Hierarchical / Leave-One-Environment Robustness

Goal: avoid pseudo-replication.

Outputs:

- mixture penalty sign under leave-one-target-out;
- SASC gain sign under leave-one-target-out;
- hierarchical bootstrap intervals if enough environments are available.

Why it matters:

This changes the statistical posture from "many examples" to "replicated environments."

### Experiment 3: Same-Label-Budget Comparator In Main Protocols

Goal: make fairness undeniable.

Outputs:

- SASC versus same-k `{b0,b1}` best fixed selector.
- SASC versus same-k `{b0,b1,b2}` best fixed selector.
- calibration/test split explicitly documented.

Why it matters:

This converts a likely criticism into a strength: a tiny target measurement is a powerful baseline.

### Experiment 4: Answer-Confidence On A Fallback Target

Goal: test whether confidence-style gates over-escalate when `b0` is truly preferred.

Candidate target:

- A high-confidence `b0`-fallback environment such as `T6` or a MATH-500 broad case.

Why it matters:

Current answer-confidence checks are mostly on StrategyQA/T12 where `b1` is correct. A fallback target is the harder and more informative test.

### Experiment 5: Prompt Sensitivity For Broad Benchmark

Goal: determine whether floor-regime findings are robust to prompt wrapper severity.

Minimal version:

- Choose MATH-500, CommonsenseQA, and one `b1`-capture task.
- Re-run `b0` and `b1` under a milder structured prompt.
- Report whether target type changes.

Why it matters:

This protects the broad benchmark from being dismissed as a prompt artifact.

## 5. Writing Improvements Still Worth Doing

### 5.1 Make One Central Figure

Current evidence is distributed across many tables. Add one figure with three panels:

1. Source composition: which sources preserve `b1` signal.
2. Target type: `Delta u(b1-b0)` by target.
3. Mixture penalty: unified versus split versus tiny calibration.

Purpose:

Make the whole paper legible in 30 seconds.

### 5.2 Put The Fairness Comparator In The Main Story

Do not hide the same-k target-only baseline. It is a friend, not an enemy. The message should be:

> The right baseline under shift is not a bigger source router; it is a small amount of target evidence.

### 5.3 Reduce Appendix Dependence

The appendix is rich but heavy. The main paper should stand without asking readers to chase T8/T11/T12/R107/subset residuals.

Keep main:

- protocol inventory;
- metric contract;
- main mixture penalty;
- SASC versus fair comparators;
- proxy negative result summary.

Move or compress:

- all subset residuals;
- long baseline mechanics;
- detailed power derivations;
- full broad case tables.

### 5.4 Use More Cautious Scientific Language

Prefer:

- "consistent with";
- "diagnostic accounting";
- "directional stress test";
- "same-label-budget comparator";
- "artifact-compatible adaptation";
- "utility-boundary accounting."

Avoid:

- "proves the taxonomy";
- "correct classifications";
- "dominates";
- "full reproduction";
- "label-free solution";
- "validated across all cases."

## 6. Objective Submission Readiness

Current state after P0 local revision:

- Idea quality: **strong**
- Experimental breadth: **moderate**
- Statistical rigor: **needs improvement**
- Theoretical novelty: **modest unless reframed**
- Baseline fidelity: **adequate if framed as diagnostic, weak if framed as SOTA**
- Writing clarity: **improved, still table-heavy**
- Reproducibility: **good records, but current local TeX toolchain is broken**

If submitted now after fixing compilation:

- Likely outcome: **borderline / weak reject to weak accept depending on reviewer taste**
- Main acceptance path: reviewers value the diagnostic framing and honesty.
- Main rejection path: reviewers see a simple labeled selector, small environment count, and adapted baselines.

After lambda sensitivity + hierarchical robustness + fair comparator table:

- Likely outcome: **solid borderline / weak accept**

After adding fallback answer-confidence + 2-3 broad `n=256` replications or prompt sensitivity:

- Likely outcome: **credible top-conference submission**

## 7. Recommended Next Work Order

### Immediate, local, no GPU

1. Fix local TeX build environment or compile on remote.
2. Add lambda flip-threshold table.
3. Add leave-one-target-out robustness table.
4. Move same-label-budget comparator into the main results narrative.
5. Run one more claim audit after these edits.

### Remote, moderate cost

1. Answer-confidence on one fallback target.
2. Prompt sensitivity on 2-3 broad cases.
3. Optional broad `n=256` scale-up for one fallback and one boundary case.

### Paper polish

1. One central summary figure.
2. One paragraph explicitly stating the paper's scientific identity.
3. Shorter appendix road map.
4. Final artifact checklist.

## 8. Do Not Spend Time On

- Adding many more weak adapted baselines without native artifacts.
- Adding more algebraic residual checks.
- Expanding the appendix with additional tables that do not change the main claim.
- Trying to sell SASC as a sophisticated new router.
- Claiming fully label-free deployment.

## 9. Bottom Line

This is a worthwhile research direction. Its strongest version is not "we beat everyone with a new router"; it is:

> Under shift, the target structure itself is the missing variable. Once that structure is measured, even a tiny labeled calibration step can outperform target-agnostic transfer, while common label-free proxies fail for understandable reasons.

To make the work scientifically convincing, the next improvements should focus on **robustness of the diagnosis**, **fairness of the target-label comparison**, and **cost-sensitivity of the utility boundary**. More experiments are useful only if they sharpen those three points.

## 10. Execution Update: 2026-05-18 23:10 +08:00

Completed local, no-GPU improvements from this plan:

1. Lambda flip-threshold analysis implemented and run.
   - Code: `eco_thinker/analysis/objective_improvements.py`
   - CLI: `eco_thinker/scripts/analyze_objective_improvements.py`
   - Tests: `tests/test_objective_improvements.py`
   - Outputs: `research/local_validation/objective_improvements_2026-05-18/`

2. Leave-one-target-environment robustness implemented and run.
   - Pool2 and all-policy variants are reported for the holdout and mixed protocols.
   - Key result: mixture penalty remains positive when both taxonomy sides remain, but becomes zero when the only main-protocol `b1`-capture target (`T4`) is removed.

3. Paper updated.
   - Added `tab:lambda_sensitivity_main`.
   - Added leave-one-environment robustness paragraph.
   - Corrected the dangerous `accuracy` vs `oracle-b0-rate` conflation in the appendix inventory.
   - Reframed the ceiling result as a sufficient future screening criterion, not the evidence behind all current fallback classifications.
   - Clarified same-label-budget comparator treatment in the SASC section.

4. Verification status.
   - `python -m pytest tests/test_objective_improvements.py tests/test_external_baselines.py`: passed, 7 tests.
   - `python -m py_compile eco_thinker\analysis\objective_improvements.py eco_thinker\scripts\analyze_objective_improvements.py`: passed.
   - `git diff --check` on changed code/paper files: passed, with only line-ending warnings.
   - `pdflatex -interaction=nonstopmode -halt-on-error main.tex` from `paper/`: failed with exit code 1 and no console output; `paper/main.log` remained at `2026-05-18 22:43:37`, consistent with the already-recorded local TeX toolchain failure.

Remaining next work:

- Native or broader answer-confidence baseline on a clear `b0`-fallback target.
- Prompt-sensitivity or `n=256` broad scale-up for selected broad cases.
- A stronger environment-level statistical treatment beyond leave-one deletion, if more environments become available.

## 11. Operations Log

Commands used for this evaluation:

```powershell
Get-Content research/PAPER_TOPCONF_REVIEW_2026-05-18.md
Get-Content research/PAPER_REVISION_EXECUTION_PLAN_2026-05-18.md
rg -n "Deferred|Limitations|Scope|directional|unresolved|hierarchical|lambda|label-free|same-label|protocol|metric|baseline|stress test|future" paper/sections/0_abstract.tex paper/sections/1_introduction.tex paper/sections/2_related_work.tex paper/sections/3_problem_setup.tex paper/sections/4_results.tex paper/sections/5_conclusion.tex paper/sections/A_appendix.tex research/PAPER_TOPCONF_REVIEW_2026-05-18.md research/PAPER_REVISION_EXECUTION_PLAN_2026-05-18.md
Get-Date -Format "yyyy-MM-dd HH:mm:ss K"
```

Additional execution commands for the local improvement pass:

```powershell
python -m pytest tests/test_objective_improvements.py
python -m eco_thinker.scripts.analyze_objective_improvements --output-dir research\local_validation\objective_improvements_2026-05-18
Get-Content research\local_validation\objective_improvements_2026-05-18\analysis_report.md
python -m pytest tests/test_objective_improvements.py tests/test_external_baselines.py
rg -n "28/28|23/23|correct classifications|dominates|full reproduction|label-free deployment is solved|calibration cost.*zero|q_S < 0\.5|target-agnostic policy.*env|statistically significant|p<0\.001|universal winner|verified across|matches the data perfectly|alpha\(b_0\)=0\.375|alpha\(b_0\)=0\.602" paper\sections
git diff --check -- eco_thinker\analysis\objective_improvements.py eco_thinker\scripts\analyze_objective_improvements.py tests\test_objective_improvements.py paper\sections\3_problem_setup.tex paper\sections\4_results.tex paper\sections\A_appendix.tex
python -m py_compile eco_thinker\analysis\objective_improvements.py eco_thinker\scripts\analyze_objective_improvements.py
pdflatex -interaction=nonstopmode -halt-on-error main.tex
Get-Item paper\main.log -ErrorAction SilentlyContinue | Select-Object FullName,Length,LastWriteTime
git status --short -- eco_thinker\analysis\objective_improvements.py eco_thinker\scripts\analyze_objective_improvements.py tests\test_objective_improvements.py paper\sections\3_problem_setup.tex paper\sections\4_results.tex paper\sections\A_appendix.tex research\local_validation\objective_improvements_2026-05-18
git diff --stat -- eco_thinker\analysis\objective_improvements.py eco_thinker\scripts\analyze_objective_improvements.py tests\test_objective_improvements.py paper\sections\3_problem_setup.tex paper\sections\4_results.tex paper\sections\A_appendix.tex research\local_validation\objective_improvements_2026-05-18
```
