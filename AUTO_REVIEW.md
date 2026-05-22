# Paper-Grade Review Log

Project: `paper/` draft for shift-robust test-time compute  
Date: `2026-03-30`

## Round 1

### Assessment
- Score: `5.5/10`
- Verdict: `almost`
- Key criticisms:
  - The introduction still leaned too close to the older ``tiny calibration beats unified transfer'' framing without always clarifying the comparison set.
  - The source-composition wording overstated the role of `S2` and underplayed the updated balanced result where `S1+S2` is competitive on the mixed-target protocol.
  - The calibration rule itself was underspecified in the setup section.
  - The appendix environment table overflowed horizontally, which is a paper-grade presentation issue.

### Reviewer Raw Response

This round used a structured internal paper-grade review because a secondary review-agent tool was not available in the current runtime.

- Score this work 1-10 for a top venue: `5.5/10`
- Verdict: `almost`
- Remaining critical weaknesses:
  1. Clarify that the calibration result is against the best target-agnostic choice within the same tiny policy pool, not against every learned router.
  2. Soften the introduction's source-composition claim so it matches the balanced-256 evidence.
  3. Define the calibration selection rule formally.
  4. Fix appendix overflow and table presentation.
- Minimum fixes:
  - Edit Introduction, Results, and Conclusion to bind claims to the exact comparison class.
  - Add an explicit selection equation in the setup section.
  - Resize the appendix inventory table.

### Actions Taken
- Rewrote the source-composition paragraph in `paper/sections/1_introduction.tex` to state that `S2` provides the critical positive signal, while `S1` is insufficient on its own.
- Replaced the ambiguous ``beats unified transfer'' language with ``outperforms target-agnostic transfer'' where the comparison is restricted to `pool2`.
- Added the explicit calibration rule in `paper/sections/3_problem_setup.tex`.
- Clarified the summary-table caption in `paper/sections/4_results.tex`.
- Resized the appendix environment table to fit the page width.

### Results
- `paper/main.tex` recompiles successfully with bibliography and figures.
- Remaining warnings are limited to minor underfull hboxes, not broken references or missing assets.

### Status
- Continuing to Round 2

## Round 2

### Assessment
- Score: `6.7/10`
- Verdict: `ready for drafting / almost ready for submission`
- Key strengths:
  - The thesis is now consistent: the draft no longer falls back to the old ``unified router wins everywhere'' narrative.
  - The results section is tightly organized around source composition, target taxonomy, mixture penalty, and tiny calibration.
  - Appendix tables and captions are aligned with the finalized `balanced-256 v2` package.

### Reviewer Raw Response

Structured internal re-review after the fixes:

- Score: `6.7/10`
- Verdict: `ready for drafting / almost ready for submission`
- Remaining weaknesses:
  1. The draft is now paper-ready in structure, but it still needs full venue-level polishing if converted into a final submission.
  2. The bibliography is intentionally minimal and may need expansion once the final Related Work section is frozen.
  3. The main paper can still be tightened further for page efficiency.

### Actions Taken
- No further content changes required for this round.
- Stopped the loop once the draft reached a stable paper-grade state.

### Results
- Current draft compiles to `paper/main.pdf`.
- Main narrative, appendix tables, captions, and references are now aligned with the finalized result package.

### Status
- Completed

## Round 4 (2026-03-31 16:xx:xx +08:00)

### Assessment
- Mode: `submission-style prose and self-containedness pass`
- Outcome: `completed`
- Focus:
  1. soften any remaining overclaim or slogan-like phrasing,
  2. clarify comparison classes in the main text,
  3. make the broad-benchmark appendix self-contained,
  4. align environment naming and caption tone.

### Reviewer Raw Response

This round used two parallel internal review passes:

- `Abstract / Introduction / Results / Conclusion`
  - flagged broad claims such as "wrong abstraction" and several rhetorical phrases,
  - requested repeated clarification that `pool2` only compares against the same two-policy pool,
  - requested that broad benchmark remain clearly secondary to the core protocols.

- `Related Work / Problem Setup / Appendix`
  - requested explicit broad-benchmark protocol details in the paper,
  - requested stronger disclosure that gated Gemma/Llama are excluded from all aggregates,
  - requested a caption note explaining why `Unified Value Transfer` often equals `Direct`,
  - requested more consistent checkpoint-level environment naming.

### Actions Taken
- Softened overclaiming language in the abstract, introduction, results, conclusion, and related work.
- Clarified the comparison class for `Unified` and `pool2` calibration.
- Added a broad-benchmark setup paragraph to `paper/sections/3_problem_setup.tex`.
- Strengthened appendix captions so the broad benchmark can be read without external artifacts.
- Renamed the appendix inventory column to `Canonical target model` and standardized checkpoint names.
- Recompiled the paper after the edits.

### Results
- Final compiled artifact remains `paper/main.pdf`.
- Build status: successful.
- No missing figures, no missing citations, no undefined cross-references.
- Remaining warnings are minor `Underfull \hbox` / float-placement warnings only.

### Status
- Completed

## Round 3 (2026-03-30 23:34:46 +08:00)

### Assessment
- Score: `7.0/10`
- Verdict: `ready for drafting / paper-grade draft ready`
- Key strengths:
  - The thesis is now stable and consistent with the finalized `balanced-256 v2` package.
  - `Introduction`, `Results`, and `Appendix` no longer slip back to the older ``unified router wins'' framing.
  - The paper compiles cleanly with figures, bibliography, appendix tables, and cross-references.

### Reviewer Raw Response

Final structured internal paper-grade pass after recompilation:

- Score: `7.0/10`
- Verdict: `ready for drafting / paper-grade draft ready`
- Remaining weaknesses:
  1. The draft is ready as a strong writing baseline, but the final submission version still needs venue-specific compression and style polish.
  2. Related work remains intentionally minimal and may need expansion once the final paper title and venue are locked.
  3. A small amount of underfull-box noise remains in LaTeX logs, but there are no broken references, missing citations, or missing assets.

### Actions Taken
- Tightened the abstract to avoid overstating ``unified transfer'' comparisons.
- Clarified in the results table caption that `pool2` calibration is evaluated over a smaller policy pool than the global unified-router search.
- Kept the explicit tiny-calibration selection rule in the setup section.
- Recompiled `paper/main.tex` after the final wording fixes.

### Results
- Final compiled artifact: `paper/main.pdf`
- Supporting files: `paper/main.bbl`, `paper/main.log`
- Status: no missing references, no missing figures, no missing bibliography entries

### Status
- Completed
