# 2026-03-31 Submission-Style Review and Polish

## Scope

This pass focused on submission-style writing quality rather than new experiments.
The target was to make the paper more self-contained, more conservative in tone,
and easier to review without access to internal project context.

## Files Edited

- `paper/sections/0_abstract.tex`
- `paper/sections/1_introduction.tex`
- `paper/sections/2_related_work.tex`
- `paper/sections/3_problem_setup.tex`
- `paper/sections/4_results.tex`
- `paper/sections/5_conclusion.tex`
- `paper/sections/A_appendix.tex`
- `AUTO_REVIEW.md`

## Review Inputs

Two parallel review passes were used.

1. `Abstract / Introduction / Results / Conclusion`
   - Focus: overclaim, comparison-class ambiguity, submission-style prose.
2. `Related Work / Problem Setup / Appendix`
   - Focus: self-containedness, notation consistency, caption tone, appendix sufficiency.

## Main Fixes

### 1. Overclaim and tone softening

- Replaced sweeping phrasing such as "this is the wrong abstraction" with
  narrower wording such as "this abstraction becomes insufficient".
- Replaced rhetorical phrasing such as "real cost of pretending" and
  "This completes the paper's argument" with neutral results prose.
- Replaced slogan-like phrasing with concrete method statements.

### 2. Comparison-class clarification

- Clarified that `Unified` in the main summary refers to the best single
  target-agnostic policy chosen from the policy family used in the
  source-target transfer experiments.
- Repeated that `pool2` calibration is compared against the best
  target-agnostic choice from the same two-policy pool, not against the full
  unified-router family.

### 3. Broad benchmark self-containedness

- Added explicit setup text in `Problem Setup` for the external broad benchmark:
  same utility, same `b0/b1/b2` budget menu, direct+short sources, structured
  target, 32 held-out target examples per case, `pool2`, `k=8`, and seeds `0--9`.
- Clarified that broad-benchmark numbers are case-level macro averages and are
  not directly comparable to the protocol-level tables in the core paper.
- Clarified that Gemma-2-9B and Llama-3.1-8B are excluded from all reported
  broad-benchmark aggregates because of gated-access failures in the current
  remote environment.
- Added a caption note explaining why `Unified Value Transfer` and `Direct`
  coincide in many broad-benchmark cases.

### 4. Environment naming consistency

- Changed the appendix inventory column from `Model family` to
  `Canonical target model`.
- Standardized the paper-grade environment inventory to checkpoint-level names:
  `Meta-Llama-3-8B-Instruct`, `Qwen2.5-3B-Instruct`,
  `Qwen2.5-7B-Instruct`, and `Mistral-7B-Instruct-v0.3`.

### 5. Related-work restraint

- Softened broad claims about prior work so the wording matches the actual
  citation support in the section.
- Reframed the positioning paragraph as "closest prior lines of work primarily"
  rather than making exclusivity claims.

## Compile Status

Compilation was re-run with:

```powershell
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Final status:

- `paper/main.pdf` builds successfully
- no missing figures
- no missing citations
- no undefined cross-references
- remaining warnings are limited to minor `Underfull \hbox` and float-placement warnings

## Outcome

This pass did not change the experimental claims. It made the paper more
submission-ready by:

- tightening the prose,
- reducing avoidable reviewer objections,
- making the appendix easier to read in isolation,
- and locking the broad-benchmark section to an external-validation role.
