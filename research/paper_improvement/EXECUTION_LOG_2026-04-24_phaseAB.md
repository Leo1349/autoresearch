# Execution Log — Phase A + B (2026-04-24 plan)

> Driver: Paper-Editor agent (Round 10).
> Plan: `research/paper_improvement/2026-04-24_experiment_design_plan.md` § Phase A + Phase B.
> Scope tags: A2, B1, B2, A4, A3, B3 (deferred), compile verification.
> Note: log file created during the 2026-04-27 working session (the 2026-04-24 plan was paused; this is the catch-up execution that closes Phase A+B).

---

## [2026-04-27 09:45] A2 — Extract T11 calibration k-sweep

### Purpose
Materialize the R093 T11 calibration sweep (K={2,4,8,16}) as a standalone CSV so the appendix table and downstream analyses can cite a single source of truth. The plan doc speculated K={24,32} as well, but the actual report only contains K∈{2,4,8,16}; we use only what is real.

### Source
- `research/benchmark_runs/2026-04-23_194103_extended_bench/analysis/phi4_mini/bbh4/target_calibration/target_calibration_report.md`
  (section "Calibration Sweep").

### Action
Wrote `research/local_validation/2026-04-24_t11_calib_sweep/t11_calib_sweep.csv` with columns
`k, mean_utility, std_utility, mean_regret, std_regret, gain_vs_unified` and four rows for K∈{2,4,8,16}.

### Diff summary
- `research/local_validation/2026-04-24_t11_calib_sweep/t11_calib_sweep.csv` — new file (5 lines incl. header).

### Key data captured
| K  | Mean Utility | Std Utility | Gain vs always_b1 |
|----|-------------:|------------:|------------------:|
| 2  | 0.005        | 0.106       | -0.108            |
| 4  | 0.047        | 0.098       | -0.065            |
| 8  | 0.090        | 0.065       | -0.023            |
| 16 | 0.110        | 0.008       | -0.003            |

K=16 std collapses to 0.008 and the mean (0.110) is statistically indistinguishable from `always_b1` (0.113).

---

## [2026-04-27 09:46] B1 — Add `tab:t11_calib_sweep` to appendix

### Purpose
Surface the K-sweep convergence inside the paper so reviewers see "k=8 looks below `always_b1`" alongside "k=16 already converges."

### Action
Inserted a new `\begin{table}[h]` block immediately after `tab:broad_benchmark_T11` in `paper/sections/A_appendix.tex`. Caption explains the std collapse and the convergence to `always_b1`'s 0.113.

### Diff summary
- `paper/sections/A_appendix.tex` — added 18-line table block with `\label{tab:t11_calib_sweep}`, columns K / Mean Utility / Std Utility / Mean Regret / Std Regret / Gain vs Unified; rows K∈{2,4,8,16}.

---

## [2026-04-27 09:47] B2 — Update T11 paragraph in 4_results.tex

### Purpose
Reframe the existing "k=8 utility 0.090 below always_b1's 0.113" as a sampling-variance observation that resolves by k=16, instead of the previous standalone sentence that read like a calibration shortcoming.

### Action
Replaced the single-sentence k=8 description with the convergence narrative referenced both `tab:broad_benchmark_T11` and the new `tab:t11_calib_sweep`.

### Diff summary
- `paper/sections/4_results.tex` — 1 sentence replaced by 2 sentences in the T11 paragraph (~line 258); now mentions k=8 std=0.065, k=16 std=0.008, mean 0.110 ≈ always_b1's 0.113.

---

## [2026-04-27 09:48] A4 — T4 double-protocol clarifying clause

### Purpose
Pre-empt the reviewer concern that the T4 Δu number drifts between protocols ($+0.118$ broad vs $+0.014$ exact-accuracy). Make explicit that both protocols classify T4 as $b_1$-capture, with the exact-accuracy figure decomposing as $\Delta\alpha - \lambda\Delta c$.

### Action
Appended one clarifying sentence inside the existing target-taxonomy paragraph (immediately after the per-environment Δu list, around line 57).

### Diff summary
- `paper/sections/4_results.tex` — appended 1 sentence: "The $\Delta u=+0.118$ figure is reported under the broad-benchmark accuracy protocol; under the exact-accuracy main protocol the same $\Delta u$ resolves to $+0.014 = \Delta\alpha - \lambda\Delta c$ with $\Delta\alpha=0.109$ and $\lambda\Delta c=0.095$, and both protocols classify \texttt{T4} as $b_1$-capture."

---

## [2026-04-27 09:49] A3 — INNOVATION_ANALYSIS.md Round 10 section

### Purpose
Document T11 as the second main-protocol $b_1$-capture environment (orthogonal to T4 along model-shift vs task-type axes), and capture the calibration k-sweep result in the project's running innovation ledger.

### Action
Appended a `Round 10 (2026-04-24)` section to `INNOVATION_ANALYSIS.md` summarizing background (R-A, R-B), key findings (T11 = 2nd paper-grade b1-capture; k-sweep convergence), impact on innovation list (O3 ⭐⭐⭐⭐⭐ stable, O5 ⭐⭐⭐⭐ up), residual risks (R-A pending T12; R-G now mitigated in 4_results.tex), and product index pointing to the CSV, appendix table, paragraph edits, this log, and the upstream plan.

### Diff summary
- `INNOVATION_ANALYSIS.md` — appended ~75 lines (Round 10 subsection at end of file).

---

## [2026-04-27 09:50] B3 — Figure regeneration (DEFERRED)

### Status
DEFERRED — output-path mismatch makes regeneration non-trivial within the 15-minute budget.

### Diagnosis
- `research/figures_v2/fix_figures.py` writes to `figures/paper_v2_2026-04-23/`.
- `research/figures_v2/plot_all_figures_v2.py` also writes to `figures/paper_v2_2026-04-23/`.
- The paper's `\includegraphics` paths reference `figures/paper_structure_aware_sequential_v2_2026-04-13/` (the directory that actually contains the current `fig_target_taxonomy.pdf` referenced from `4_results.tex`).
- `fix_figures.py` does not contain a `fig_target_taxonomy` block — only `fig_08_per_env_du`, etc. Adding a new T11 row would require either (a) editing `plot_all_figures_v2.py`'s TAXONOMY constant and re-running the full 12-figure pipeline against a different `OUT` directory, or (b) writing a fresh single-figure script targeting the older 2026-04-13 path.

### Decision
Skipping per the plan ("If matplotlib or paths are unclear, SKIP this and document it as deferred"). The new appendix table `tab:t11_calib_sweep` already provides the missing T11 evidence in tabular form, and the T11 paragraph in §4 cites it. Figure update remains a Phase B follow-up; it is not blocking for the cross-review round.

---

## [2026-04-27 09:51] Compile verification

### Commands (all run from `paper/`)
```bash
PDFLATEX="/c/Users/Administrator/AppData/Local/Programs/MiKTeX/miktex/bin/x64/pdflatex.exe"
"$PDFLATEX" -interaction=nonstopmode -halt-on-error main.tex   # pass 1 → /tmp/pdflatex_run1.log
"$PDFLATEX" -interaction=nonstopmode -halt-on-error main.tex   # pass 2 → /tmp/pdflatex_run2.log
"$PDFLATEX" -interaction=nonstopmode -halt-on-error main.tex   # pass 3 → /tmp/pdflatex_run3.log
```

### Result
- Pass 1 exit 0; output `Output written on main.pdf (34 pages, 757327 bytes).`
- Pass 2 exit 0.
- Pass 3 exit 0; final `Output written on main.pdf (34 pages, 757492 bytes).`
- `grep -ciE "undefined references|undefined citations|undefined control|reference.*undefined|citation.*undefined" /tmp/pdflatex_run3.log` → 0.
- Only warnings in the log are benign `h → ht` float-specifier rewrites (LaTeX repositioning floats; no content lost).

### Final state
- Pages: **34**
- File size: **757,492 bytes (≈ 740 KB)**
- Undefined refs: **0**
- Undefined citations: **0**

---

## Deferred / hand-off notes for the orchestrator and cross-review

1. **B3 figure update** — defer to a dedicated figure pass; the appendix table covers the same evidence in text form for now. Suggested next steps: edit `plot_all_figures_v2.py`'s `TAXONOMY` to append T11 (env="T11", oracle_b0=0.031, u0=-0.1015, u1=0.1128, label="b1_capture") and rebuild only `fig_target_taxonomy.pdf`, then either copy to the 2026-04-13 directory or update the `\includegraphics` path in `4_results.tex`.
2. **EXPERIMENT_TRACKER.md** — orchestrator will add R094 (Phase A2 post-processing) and R095 (Phase B1/B2 paper updates) in a single consolidated step after all phases finish, per scope rules. Not modified here.
3. **Concerns for cross-review**: (a) the T4 $\Delta u$ double-protocol clause sits in the same paragraph as the b0-fallback list — keep it as a clarifying clause rather than a footnote so it does not break flow; (b) the new `tab:t11_calib_sweep` immediately follows `tab:broad_benchmark_T11` — order is intentional (data table + sweep table on the same b1-capture environment).

---

## [2026-04-27 10:53] B3 — Target taxonomy figure with T11 overlay

### Purpose
Close the deferred Phase-B3 figure update by adding T11 as a visually distinct broad-benchmark-derived, n=256 validation point without changing the original main T1--T8 data points.

### Command
```powershell
E:\anaconda3\python.exe research\figures_v2\plot_target_taxonomy_with_t11.py
```

### Products
- `research/figures_v2/plot_target_taxonomy_with_t11.py`
- `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_target_taxonomy.pdf`
- `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_target_taxonomy.png`
- `research/local_validation/2026-04-24_t11_calib_sweep/fig_target_taxonomy.pdf`

### Result summary
- T1--T8 points are preserved.
- T11 is overlaid with a diamond marker and annotated as `BBH-4, n=256`.
- The T11 x-axis screening value uses `alpha(b0)=0.03125`, consistent with the T11 paper-grade source-target summary.
- `paper/sections/4_results.tex` caption and paragraph now state that T11 is a broad-benchmark-derived overlay, not part of the main-protocol aggregate.

---

## [2026-04-27 10:53] Phase F — High-accuracy log-prob proxy check

### Purpose
Test whether the label-free log-probability proxy becomes useful in the higher-accuracy S2/T4 regime, using existing parsed per-example log-prob artifacts from the 2026-04-22 analysis.

### Command
```powershell
E:\anaconda3\python.exe research\local_validation\2026-04-26_lp_proxy_high_acc\run_high_acc_logprob.py
```

### Products
- `research/local_validation/2026-04-26_lp_proxy_high_acc/run_high_acc_logprob.py`
- `research/local_validation/2026-04-26_lp_proxy_high_acc/correlation.csv`
- `research/local_validation/2026-04-26_lp_proxy_high_acc/scatter.pdf`
- `research/local_validation/2026-04-26_lp_proxy_high_acc/summary.md`

### Result summary
- S2: Pearson `r=+0.193`, lp-proxy utility gain vs best unified `-0.0165`.
- T4: Pearson `r=-0.184`, lp-proxy utility gain vs best unified `-0.0123`.
- The strict Phase-F success threshold `|r| < 0.15` is not met, so this is not a strong "across regimes" closure.
- Both correlations remain far below the `r > 0.4` effective-proxy failure-mode boundary, and the LP proxy loses utility on both S2 and T4. Treat as weak negative evidence against log-prob as a useful high-accuracy proxy.

---

## [2026-04-27 10:53] Phase C — Launch T12 remote paper-grade pilot

### Purpose
Start the third paper-grade b1-capture candidate from Phase C: Qwen3-8B on StrategyQA with 256 target examples.

### Command
```powershell
E:\anaconda3\python.exe tools\run_remote_benchmark_suite.py `
  --host connect.cqa1.seetacloud.com `
  --port 35435 `
  --user root `
  --repo-root E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep `
  --remote-code-dir /root/autodl-tmp/Auto-claude-code-research-in-sleep `
  --remote-python /root/miniconda3/bin/python `
  --hf-cache-dir /root/autodl-tmp/hf_cache `
  --dataset-cache-dir /root/autodl-tmp/dataset_cache `
  --hf-endpoint https://hf-mirror.com `
  --models qwen3_8b `
  --datasets strategyqa `
  --limit-override 256 `
  --poll-seconds 60 `
  --shutdown-after
```

### Products
- Local runner logs: `research/paper_improvement/2026-04-27_t12_remote_run/runner_stdout.log`, `runner_stderr.log`
- Remote run directory: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-27_105325_extended_bench`
- Remote screen: `bench_2026-04-27_105325_extended_bench_qwen3_8b`

### Result summary
- Port check passed: `connect.cqa1.seetacloud.com:35435` reachable.
- Remote screen launched successfully.
- Initial remote log shows Qwen3-8B artifact fetch in progress.
- Tracker row R099 records this as `REMOTE-RUNNING`; final analysis is pending completion and local artifact download.

---

## [2026-04-27 10:58] Tracker update

### Purpose
Close the documentation gap left by the Phase A/B catch-up and record D/E/F/C status in the central tracker.

### Action
Appended R094--R099 to `research/EXPERIMENT_TRACKER.md`.

### Result summary
- R094: T11 calibration k-sweep extraction.
- R095: A/B paper integration plus completed B3 figure overlay.
- R096: Phase D richer-policy LR router.
- R097: Phase E tightness bootstrap, noting 19/50 non-finite lower-bound resamples.
- R098: Phase F high-accuracy log-prob proxy check, explicitly marked as weak evidence because strict `|r|<0.15` did not pass.
- R099: Phase C T12 remote run, currently `REMOTE-RUNNING`.

---

## [2026-04-27 11:02] Compile verification after B3/F integration

### Purpose
Verify that the updated taxonomy figure, Results caption/paragraph, tracker/log updates, and Phase-F artifacts leave the paper in a clean compilable state.

### Command
```powershell
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

### Products
- `paper/main.pdf`
- `research/paper_improvement/2026-04-27_t12_remote_run/pdflatex_run1.log`
- `research/paper_improvement/2026-04-27_t12_remote_run/pdflatex_run2.log`
- `research/paper_improvement/2026-04-27_t12_remote_run/pdflatex_run3.log`

### Result summary
- Passes: 3/3.
- Final PDF: 34 pages, 752,339 bytes.
- Undefined references/citations/control sequences: 0.

---

## [2026-04-27 13:22] Phase C complete - T12 remote paper-grade pilot

### Purpose
Finish the third paper-grade b1-capture candidate from Phase C and decide whether it closes the R-A residual risk.

### Products
- Remote runner logs: `research/paper_improvement/2026-04-27_t12_remote_run/runner_stdout.log`, `runner_stderr.log`
- Downloaded benchmark artifacts: `research/benchmark_runs/2026-04-27_105325_extended_bench/`
- Local digest: `research/local_validation/2026-04-27_t12_qwen3_strategyqa/t12_summary.md`
- Calibration sweep table: `research/local_validation/2026-04-27_t12_qwen3_strategyqa/t12_calib_sweep.csv`

### Result summary
- T12 setup: `Qwen/Qwen3-8B` on StrategyQA with 256 structured-target examples.
- `always_b0`: utility `-0.086`, accuracy `0.020`, cost `105.7`.
- `always_b1`: utility `+0.224`, accuracy `0.426`, cost `201.5`.
- `always_b2`: utility `-0.035`, accuracy `0.551`, cost `585.7`.
- `Delta u = +0.310`, `Delta alpha = +0.406`, `lambda Delta c = 0.096`.
- Tiny calibration at `k=8` matches the best unified policy (`always_b1`) with mean utility `0.224` and std `0.006`.
- Conclusion: T12 is a third paper-grade b1-capture environment and closes the Phase-C/R-A requirement.

---

## [2026-04-27 13:56] T12 paper integration and compile verification

### Purpose
Integrate T12 into the Results and Appendix, then verify the paper still compiles.

### Paper updates
- Added a T12 paragraph to `paper/sections/4_results.tex`.
- Added T12 summary and tiny-calibration tables to `paper/sections/A_appendix.tex`.
- Updated `INNOVATION_ANALYSIS.md` and `research/EXPERIMENT_TRACKER.md` with the T12 evidence.

### Compile command
The normal `paper/main.pdf` target is currently locked by another Windows process, so verification used a separate job name:

```powershell
cd paper
C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe -jobname=main_t12_verify -interaction=nonstopmode -halt-on-error main.tex
C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe main_t12_verify
C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe -jobname=main_t12_verify -interaction=nonstopmode -halt-on-error main.tex
C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe -jobname=main_t12_verify -interaction=nonstopmode -halt-on-error main.tex
```

### Products
- Verified PDF: `paper/main_t12_verify.pdf`
- Compile logs: `research/paper_improvement/2026-04-27_t12_remote_run/pdflatex_t12_verify_run1.log`, `bibtex_t12_verify.log`, `pdflatex_t12_verify_run2.log`, `pdflatex_t12_verify_run3.log`

### Result summary
- Passes: 3/3 `pdflatex` plus 1/1 `bibtex`.
- Verified PDF: 34 pages, 755,850 bytes.
- Undefined references/citations/control sequences: 0.
- Copying `main_t12_verify.pdf` over `paper/main.pdf` failed because `main.pdf` is still open in another process; this is a file lock, not a LaTeX error.
