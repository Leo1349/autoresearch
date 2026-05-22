# Paper P0 Revision Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Convert the top-conference review findings into concrete manuscript revisions that reduce rejection risk before any new remote experiment.

**Architecture:** The revision is split into local manuscript fixes and deferred experiment/statistics jobs. Local fixes tighten the paper boundary, add protocol/metric/label-budget contracts, correct fragile theoretical claims, and downgrade over-strong wording. Deferred jobs are explicitly recorded so future remote work can be launched without ambiguity.

**Tech Stack:** LaTeX manuscript under `paper/sections/*.tex`, project records under `research/*.md`, PowerShell for local inspection, `pdflatex`/Tectonic or available TeX toolchain for verification.

---

## File Map

- Modify: `paper/sections/0_abstract.tex`
  - Shorten the abstract and remove overloaded headline claims.
- Modify: `paper/sections/1_introduction.tex`
  - Reduce contributions to three bullets, add scope statement, clarify T4 versus T11/T12.
- Modify: `paper/sections/2_related_work.tex`
  - Add a closest-work/baseline-fidelity table and avoid strawman positioning.
- Modify: `paper/sections/3_problem_setup.tex`
  - Add protocol inventory table, fix policy-input formalism, reframe mixture penalty as diagnostic identity, correct source-collapse proposition, clarify ceiling/floor regimes and label cost.
- Modify: `paper/sections/4_results.tex`
  - Add metric-contract table, fix protocol naming, downgrade significance and broad benchmark leaderboard language, clarify fairness comparisons.
- Modify: `paper/sections/5_conclusion.tex`
  - Align conclusion with the narrower claim set.
- Modify: `research/运行命令与实验记录.md`
  - Record commands, modifications, verification, and status.
- Modify: `research/项目已完成工作记录.md`
  - Record the stage-level completion summary.
- Create: `research/PAPER_REVISION_EXECUTION_PLAN_2026-05-18.md`
  - This plan and its execution status.

## Non-Goals For This Local Pass

- Do not claim full BEST-Route or Lewis-Lim reproduction.
- Do not run new remote GPU jobs in this pass.
- Do not add new result numbers unless they already appear in the current manuscript or artifacts.
- Do not assert hierarchical-bootstrap or lambda-sweep results until fresh commands produce them.

## Task 1: Create The Plan And Record The Scope

**Files:**
- Create: `research/PAPER_REVISION_EXECUTION_PLAN_2026-05-18.md`
- Modify: `research/运行命令与实验记录.md`
- Modify: `research/项目已完成工作记录.md`

- [x] **Step 1: Inspect the current manuscript and review report**

Run:

```powershell
rg -n "mixed|T1\+T2|T1--T8|T8|T11|T12|protocol|Protocol|scoring|parsed|exact|loose|source collapse|q_S|policy\(|lambda=|alpha\^\*|28/28|23/23|correct classifications|label-free|calibration cost|zero|BEST-Route|Lewis-Lim|full reproduction|Target-Only Best Fixed" paper/sections/0_abstract.tex paper/sections/1_introduction.tex paper/sections/2_related_work.tex paper/sections/3_problem_setup.tex paper/sections/4_results.tex paper/sections/5_conclusion.tex paper/sections/A_appendix.tex
Get-Content paper/sections/0_abstract.tex
Get-Content paper/sections/1_introduction.tex
Get-Content paper/sections/2_related_work.tex
Get-Content paper/sections/3_problem_setup.tex
Get-Content paper/sections/4_results.tex
Get-Content paper/sections/5_conclusion.tex
```

Expected: identify all P0 claim-risk locations before editing.

- [x] **Step 2: Save this execution plan**

Use `apply_patch` to create this file.

Expected: `research/PAPER_REVISION_EXECUTION_PLAN_2026-05-18.md` exists and contains executable tasks.

## Task 2: Add Boundary Contracts

**Files:**
- Modify: `paper/sections/3_problem_setup.tex`
- Modify: `paper/sections/4_results.tex`
- Modify: `paper/sections/2_related_work.tex`

- [x] **Step 1: Add protocol inventory table to setup**

Insert after the source/target environment paragraph in `3_problem_setup.tex`:

```latex
\begin{table}[t]
\centering
\small
\caption{Protocol inventory used in the paper. The first two rows are the main paper-grade source-target protocols. The source-composition subset, low-accuracy robustness set, Extended mixture-penalty set, and broad benchmark are supporting analyses with distinct scopes.}
\label{tab:protocol_inventory}
\begin{tabular}{p{0.18\linewidth} p{0.22\linewidth} p{0.24\linewidth} p{0.12\linewidth} p{0.18\linewidth}}
\toprule
Protocol & Source side & Target/evaluation side & Size & Role \\
\midrule
Mixed main & \texttt{S1+S2} & \texttt{T1+T2+T4+T5+T6} & 256/env & Main mixture and calibration protocol \\
Holdout main & \texttt{S2} & \texttt{T4+T6+T7} & 256/env & Main held-out source-target protocol \\
Source-composition diagnostic & \texttt{S1}, \texttt{S2}, \texttt{S1+S2} & \texttt{T1+T2+T4+T5} & 256/env & Source ranking figure only \\
Low-accuracy robustness & \texttt{S2} artifacts plus \texttt{T4/T6/T7/T8} & five low-accuracy environments analyzed jointly & 256/env & Floor-regime, scoring, and proxy robustness \\
Extended mixture set & \texttt{S2} & \texttt{T4+T6+T7+T11+T12} & 256/env & Appendix diagnostic identity and symmetric branch check \\
Broad benchmark & direct/short-CoT source split per case & one structured target per dataset-model case & 32/case & Directional external stress test \\
\bottomrule
\end{tabular}
\end{table}
```

Expected: protocol names are unique and later text can reference `\Cref{tab:protocol_inventory}`.

- [x] **Step 2: Add metric-contract table to results**

Insert after the accuracy scoring paragraph in `4_results.tex`:

```latex
\begin{table}[t]
\centering
\small
\caption{Metric contract for the paper. Main claims use the scoring convention attached to their primary artifacts; alternate scoring is used only as robustness.}
\label{tab:metric_contract}
\begin{tabular}{p{0.22\linewidth} p{0.24\linewidth} p{0.42\linewidth}}
\toprule
Analysis & Primary scorer & Claim supported \\
\midrule
Main mixed and holdout protocols & parsed-answer artifact scorer & source composition, target taxonomy, mixture penalty, and SASC gains \\
Low-accuracy robustness set & exact match & floor-regime and log-probability stress test \\
Low-accuracy loose rebuild & parser-based loose numeric scorer & sign/scoring robustness only; not compared by magnitude to exact match \\
Broad benchmark & benchmark artifact scorer & directional stress test across datasets and model families \\
\bottomrule
\end{tabular}
\end{table}
```

Expected: readers can see why exact/loose values differ without suspecting metric switching.

- [x] **Step 3: Add baseline-fidelity and label-budget table to related work**

Insert before `Scope of our baseline comparisons` or replace that paragraph with a table:

```latex
\begin{table}[t]
\centering
\small
\caption{Information access and reproduction scope for the main comparison families. ``Adapted'' means the method is implemented under this paper's fixed-budget artifacts rather than under the original method's full native traces.}
\label{tab:baseline_fidelity}
\begin{tabular}{p{0.24\linewidth} c c c p{0.28\linewidth}}
\toprule
Method family & Target labels & Source trained & Native reproduction & Scope \\
\midrule
Fixed budgets & no & no & exact & constant-budget controls \\
Unified value / difficulty / early-stop & no & yes & internal & target-agnostic transfer baselines \\
BEST-Route-BO1 & no & yes & adapted & budget-only match-reference router, no model or best-of-\(n\) axis \\
SASC / tiny calibration & yes, \(k=8\) & no & internal & small target-labeled two-policy selector \\
Target-only best fixed budget & yes, \(k=8\) & no & internal & same-label-budget fairness comparator over fixed budgets \\
Lewis-Lim-style confidence & no target labels & yes & adapted diagnostic & appendix boundary check, not full confidence-CoT reproduction \\
\bottomrule
\end{tabular}
\end{table}
```

Expected: the fairness boundary is visible before the Results section.

## Task 3: Correct Fragile Theory And Claim Boundaries

**Files:**
- Modify: `paper/sections/3_problem_setup.tex`
- Modify: `paper/sections/4_results.tex`
- Modify: `paper/sections/5_conclusion.tex`

- [x] **Step 1: Fix policy-input formalism**

Change the policy definition so a unified policy does not implicitly observe target identity. Replace the regret sentence/formula with:

```latex
Given a deployment policy $\policy$ that selects a budget from the input and any source-trained parameters, but not the held-out target identity unless explicitly stated, we define per-example regret as
\begin{equation}
\regret(x,\env;\policy)=\max_{\budget\in\cset}\utility(x,\env,\budget)-\utility(x,\env,\policy(x)).
\end{equation}
```

Expected: the mixture-penalty definition is no longer undermined by `policy(x, env)`.

- [x] **Step 2: Reframe mixture penalty as diagnostic identity**

Replace language such as `verified across protocols`, `establishing the proposition`, and `exact validation` with:

```text
This identity is useful as diagnostic accounting: it attributes the observed penalty to the mass and gap of the disadvantaged target side. The empirical claim is not that the residual of the identity is surprising, but that the decomposition exposes which target types drive the penalty.
```

Expected: theory no longer sounds like an empirical theorem validated by machine precision.

- [x] **Step 3: Replace source-collapse proposition**

Replace `q_S < 0.5` theorem with:

```latex
\begin{proposition}[Source signal collapse in the two-policy pool]
\label{prop:source_collapse}
For a source distribution \(S\) and the two constant policies \(\Pi_2=\{\pi_{b_0},\pi_{b_1}\}\), define
\[
\Delta_S = \E_{x\sim S}\left[\utility(x,S,\pi_{b_1})-\utility(x,S,\pi_{b_0})\right].
\]
The source-optimal constant policy in \(\Pi_2\) is \(\pi_{b_1}\) iff \(\Delta_S>0\), and \(\pi_{b_0}\) iff \(\Delta_S<0\). A raw \(b_1\)-oracle rate \(q_S\) implies this decision only under symmetric wrong-budget gaps; otherwise it is a diagnostic summary rather than a sufficient condition.
\end{proposition}
```

Expected: no false threshold theorem remains.

- [x] **Step 4: Clarify ceiling/floor and label cost**

Replace `This threshold matches the data perfectly` and `calibration cost ... to zero` language with:

```text
The ceiling threshold is one-sided. It certifies only high-accuracy fallback cases whose estimated lower confidence bound exceeds \(\alpha^*\). Below the threshold, the result is inconclusive: a target may be \(b_1\)-capture or low-accuracy \(b_0\)-fallback, so one must estimate \(\Delta\alpha\) or run labeled calibration. The screening step can reduce extra \(b_1\) and calibration evaluations, but it still requires labeled validation or trustworthy deployment feedback to estimate \(\alpha(b_0)\).
```

Expected: no label-free or zero-cost overclaim.

- [x] **Step 5: Fix sample-complexity proposition**

Change the proposition title/body to depend on true margin `|Delta_e|`; mention ceiling distance only as empirical proxy.

Expected: the proposition is formal where it claims to be formal.

## Task 4: Rewrite Abstract, Introduction, And Conclusion Around Three Claims

**Files:**
- Modify: `paper/sections/0_abstract.tex`
- Modify: `paper/sections/1_introduction.tex`
- Modify: `paper/sections/5_conclusion.tex`

- [x] **Step 1: Rewrite abstract to 180-230 words**

Required content:

- mention heterogeneous shift and mixture penalty;
- mention small labeled target calibration;
- mention label-free proxies fail;
- mention broad benchmark only as directional support;
- remove `28/28`, `36 data points`, and `2e-17` from abstract.

Expected: abstract is concise and no longer reads like an appendix.

- [x] **Step 2: Replace seven contribution bullets with three**

Use these three bullets:

1. source-target structure and protocol inventory;
2. mixture penalty as diagnostic decomposition;
3. small labeled calibration plus proxy/baseline boundary.

Expected: contribution list no longer overclaims theorem/baseline scope.

- [x] **Step 3: Add scope statement near the end of Introduction**

Add:

```latex
\paragraph{Scope.}
Our claims are deliberately bounded. The main study uses a controlled three-budget menu and a small number of paper-grade source-target environments; SASC uses labeled target calibration examples; and BEST-Route/Lewis-Lim comparisons are artifact-compatible adaptations, not full reproductions under the original systems' native traces.
```

Expected: limitations appear before reviewers reach the conclusion.

- [x] **Step 4: Align conclusion with safer claim set**

Remove `theory is sharper` and strong broad-validation language. Emphasize:

- mixture penalty is diagnostic;
- small labeled calibration is useful;
- fully label-free deployment remains open;
- broad benchmark is directional.

Expected: conclusion reinforces rather than expands the claim boundary.

## Task 5: Fix Results Wording, Statistical Claims, And Broad Benchmark Tone

**Files:**
- Modify: `paper/sections/4_results.tex`

- [x] **Step 1: Fix source-composition target naming**

Where the source-composition figure/text says `mixed-target set T1+T2+T4+T5`, call it the `source-composition diagnostic subset`, not the main mixed protocol.

Expected: no confusion with the main mixed `T1+T2+T4+T5+T6` protocol.

- [x] **Step 2: Downgrade significance language**

Replace claims of `paired p<0.001` and `statistically significant` where they rely on few environments with:

```text
under the current within-environment bootstrap
```

and add:

```text
Because the number of target environments is small, these intervals should be read as example-level uncertainty rather than a substitute for a future environment-level replication.
```

Expected: pseudo-replication risk is acknowledged.

- [x] **Step 3: Downgrade broad benchmark leaderboard tone**

Remove bold winner styling for tiny calibration and Short-CoT in the broad summary table. Replace `wins` with `has the best point estimate` or `is highest in this small directional suite`.

Expected: broad benchmark cannot be mistaken for a precise leaderboard.

- [x] **Step 4: Clarify same-label-budget fairness**

Strengthen the paragraph around Target-Only Best Fixed Budget:

```text
This is the primary fairness comparator for SASC because both methods use the same \(k=8\) labeled target split.
```

Expected: SASC is not compared unfairly against only zero-shot baselines.

## Task 6: Verification And Claim Audit

**Files:**
- Modify: `research/运行命令与实验记录.md`
- Modify: `research/项目已完成工作记录.md`

- [x] **Step 1: Run claim audit**

Run:

```powershell
rg -n "28/28|23/23|2\\s*\\\\times|correct classifications|dominates|full reproduction|label-free deployment is solved|calibration cost.*zero|q_S < 0.5|target-agnostic policy.*env|statistically significant|p<0.001|universal winner|verified across" paper/sections
```

Expected: remaining hits are either removed or explicitly caveated.

- [ ] **Step 2: Run LaTeX verification**

Status: attempted with `pdflatex`, `latexmk`, and `xelatex`; all returned exit code 1 with no console output and did not refresh `main.log`. The planned Tectonic fallback path is absent in this checkout. A direct executable check, `& 'C:\Program Files\MiKTeX 2.9\miktex\bin\x64\pdflatex.exe' --version`, returned `exit=-1073741515`, consistent with a local Windows DLL/runtime load failure before TeX starts. This remains a local toolchain blocker, not a verified paper build.

Run from `paper/`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

If unavailable or failing due local wrapper issues, run the repository's known fallback:

```powershell
..\tools\tectonic\tectonic.exe main.tex --keep-logs --keep-intermediates
```

Expected: `paper/main.pdf` regenerates, or any compile failure is recorded with the blocking error.

- [x] **Step 3: Record operations and stage completion**

Append to:

- `research/运行命令与实验记录.md`
- `research/项目已完成工作记录.md`

Expected: all commands, files changed, verification status, and remaining deferred tasks are recorded.

## Deferred Jobs After This Local Pass

- [x] Compute lambda sensitivity / flip-threshold table for target classifications.
  - Completed locally on 2026-05-18.
  - Code: `eco_thinker/analysis/objective_improvements.py`
  - Script: `eco_thinker/scripts/analyze_objective_improvements.py`
  - Output: `research/local_validation/objective_improvements_2026-05-18/`
  - Paper integration: `paper/sections/4_results.tex` (`tab:lambda_sensitivity_main`) and corrected `paper/sections/A_appendix.tex` environment inventory.
- [x] Add leave-one-target-environment robustness for the mixture penalty.
  - Completed locally on 2026-05-18.
  - Result: pool2 mixture penalty is positive whenever both target types remain, but becomes zero when `T4` is removed from the main protocols.
  - Paper integration: `paper/sections/4_results.tex`.
- [ ] Implement hierarchical or cluster-robust uncertainty analysis over target environment and calibration seed.
  - Leave-one deletion is now done; full hierarchical bootstrap remains deferred until more environment-level replication is available.
- [ ] Run answer-confidence baseline on at least one clear `b0`-fallback target.
- [ ] If remote budget allows, scale 2-3 broad benchmark cases to `n=256`.
