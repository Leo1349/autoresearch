# Paper Innovation Refinement Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Strengthen the paper's innovation framing while keeping the TACIT-style label-free idea as a bounded negative stress test rather than an unsupported main method.

**Architecture:** The revision keeps SASC as the main deployable contribution and uses TACIT as appendix evidence about the boundary of label-free target-structure inference. Main-text edits should be short and high-signal; appendix edits carry the numeric evidence and go/no-go decision.

**Tech Stack:** LaTeX manuscript under `paper/sections/*.tex`, TACIT artifacts under `research/local_validation/tacit_2026-05-19/`, project records under `research/*.md`, PowerShell for inspection, pytest for local TACIT regression tests, and the local TeX toolchain only as an attempted build check.

---

## Current Scientific Decision

TACIT is not promoted to the main method in this pass. The current TACIT offline simulation is scientifically useful because it tests a more ambitious label-free/label-efficient innovation, but the result is negative on the available artifacts:

- nearest-centroid fingerprint target-type prediction: `0/5` on mixed main and `0/3` on holdout;
- scalar accuracy-floor heuristic: `4/5` on mixed main and `2/3` on holdout, but misses the single positive `b1_capture` case;
- oracle `delta_u` sign: perfect, but label-derived and not deployable;
- deterministic active-anchor selectors are below random-k calibration on utility/regret;
- risk-controlled routing lowers some over-escalation but loses too much capture recall.

Therefore the paper should say: stronger target-structure inference is a promising future direction, but the first TACIT-style offline stress test did not clear the go/no-go threshold.

## Task 1: Record Plan and Scope

**Files:**
- Create: `research/PAPER_INNOVATION_REFINEMENT_PLAN_2026-05-20.md`
- Modify later: `research/运行命令与实验记录.md`
- Modify later: `research/项目已完成工作记录.md`

- [x] **Step 1: Write this plan file**

Record the exact scientific scope before touching paper text: TACIT is a negative stress test, not a main contribution.

- [x] **Step 2: Append operation records after verification**

Record the file edits, verification commands, exit status, and any build blocker in the project logs.

## Task 2: Main-Text Innovation Framing

**Files:**
- Modify: `paper/sections/0_abstract.tex`
- Modify: `paper/sections/1_introduction.tex`
- Modify: `paper/sections/4_results.tex`
- Modify: `paper/sections/5_conclusion.tex`

- [x] **Step 1: Tighten abstract**

Add one sentence-level reference to "proxy and target-structure stress tests" so the abstract captures the stronger innovation attempt without claiming success.

- [x] **Step 2: Tighten introduction contribution boundary**

Extend the third contribution to say that the paper reports a negative TACIT-style offline stress test, and that fully label-free target-structure inference remains unresolved.

- [x] **Step 3: Add main-results bridge**

In the proxy-ablation section, add a short paragraph pointing to the appendix TACIT stress test and explaining why it strengthens the current SASC boundary.

- [x] **Step 4: Tighten conclusion**

Mention TACIT-style fingerprints and active-anchor heuristics in limitations/future work as an attempted but currently unsupported label-free direction.

## Task 3: Appendix TACIT Stress Test

**Files:**
- Modify: `paper/sections/A_appendix.tex`

- [x] **Step 1: Insert appendix subsection**

Insert `\subsection{Offline target-structure inference stress test}` after the proxy-ablation table and before selection behavior.

- [x] **Step 2: Add numeric table**

Add a compact table with mixed-main and holdout results:

```text
mixed: fingerprint 0/5, scalar floor 4/5, oracle sign 5/5, best active -0.086, random-k -0.078
holdout: fingerprint 0/3, scalar floor 2/3, oracle sign 3/3, best active -0.107, random-k -0.093
```

- [x] **Step 3: State interpretation**

Clearly state that these are offline reconstructed trace features, not raw semantic answer-transition features; the result is negative and should not be read as a deployment-ready label-free method.

## Task 4: Verification

**Files:**
- Inspect modified TeX and records.

- [x] **Step 1: Search for new labels and TACIT mentions**

Run:

```powershell
rg -n "TACIT|target-structure inference stress|sec:tacit_stress_test|tab:tacit_stress_test" paper\sections
```

- [x] **Step 2: Run whitespace/conflict check**

Run:

```powershell
git diff --check -- paper\sections\0_abstract.tex paper\sections\1_introduction.tex paper\sections\4_results.tex paper\sections\5_conclusion.tex paper\sections\A_appendix.tex research\PAPER_INNOVATION_REFINEMENT_PLAN_2026-05-20.md
```

- [x] **Step 3: Run TACIT regression tests**

Run:

```powershell
python -m pytest tests/test_tacit_features.py tests/test_tacit_active.py -q
```

- [x] **Step 4: Attempt paper build if local TeX responds**

Run from `paper/`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Expected outcome may remain blocked by the known local MiKTeX runtime issue; record the actual exit status and do not claim PDF success unless the command succeeds.

## Command Log For This Round

Initial inspection commands already run before this plan was written:

```powershell
Get-Content C:\Users\Administrator\.codex\skills\using-superpowers\SKILL.md
Get-Content C:\Users\Administrator\.codex\skills\brainstorming\SKILL.md
Get-Content C:\Users\Administrator\.codex\skills\writing-plans\SKILL.md
Get-Content C:\Users\Administrator\.codex\skills\verification-before-completion\SKILL.md
git branch --show-current; git log --oneline -5; git status --short -- paper research eco_thinker tests
Get-Content -Encoding UTF8 paper\sections\0_abstract.tex
Get-Content -Encoding UTF8 paper\sections\1_introduction.tex
Get-Content -Encoding UTF8 paper\sections\4_results.tex
Get-Content -Encoding UTF8 paper\sections\5_conclusion.tex
Get-Content -Encoding UTF8 paper\sections\A_appendix.tex
rg -n "TACIT|proxy|label-free|calibration|mixture penalty|contribution|future|limitation|negative|diagnostic|target" paper\sections\3_problem_setup.tex paper\sections\4_results.tex paper\sections\5_conclusion.tex paper\sections\A_appendix.tex
Get-Content -Encoding UTF8 research\TACIT_EXECUTION_RESULTS_2026-05-19.md
rg -n "Tiny calibration beats|Proxy ablations|label-free|Log-probability|External stress|Selection behavior|baseline definitions|Appendix-only baseline" paper\sections\4_results.tex paper\sections\A_appendix.tex
rg -n "Proxy|proxy|label-free|TACIT|disagreement|log-probability|Limitations|Future work" paper\sections\0_abstract.tex paper\sections\1_introduction.tex paper\sections\5_conclusion.tex
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\mixed_main\active_anchor_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\holdout\active_anchor_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\tacit_summary.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\mixed_main\fingerprint_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\holdout\fingerprint_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\mixed_main\risk_control_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\holdout\risk_control_report.md
rg -n "nearest|centroid|accuracy_floor|oracle|0/5|0/3|4/5|2/3|5/5|3/3|LCB|risk|random" research\TACIT_EXECUTION_RESULTS_2026-05-19.md research\local_validation\tacit_2026-05-19 -g "*.md"
```

## Final Status

Completed on 2026-05-20. Paper text now treats TACIT as a bounded negative appendix stress test, not as a promoted main method. Verification:

- `rg -n "TACIT|target-structure inference stress|sec:tacit_stress_test|tab:tacit_stress_test" paper\sections`: exit 0, labels and references present.
- `git diff --check -- paper\sections\0_abstract.tex paper\sections\1_introduction.tex paper\sections\4_results.tex paper\sections\5_conclusion.tex paper\sections\A_appendix.tex research\PAPER_INNOVATION_REFINEMENT_PLAN_2026-05-20.md`: exit 0 with only LF/CRLF warnings from Git.
- `python -m pytest tests/test_tacit_features.py tests/test_tacit_active.py -q`: exit 0, latest rerun `9 passed in 0.04s`.
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex` from `paper/`: exit 1 with no console output; `paper/main.log` was not refreshed and `pdflatex --version` also exits 1 with no output. This matches the previously recorded local MiKTeX runtime/toolchain blocker, so PDF build success is not claimed.
