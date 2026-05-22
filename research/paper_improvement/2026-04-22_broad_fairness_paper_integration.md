# 2026-04-22 Broad Fairness Paper Integration and Local Compile

## Scope

Integrate the same-`k=8` target-labeled fairness baseline into the paper and verify the local PDF build.

Source analysis used:

- `research/paper_improvement/2026-04-21_target_labeled_baseline_fairness.md`
- `research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness/extended_main_table.md`

## Files Edited

- `paper/sections/4_results.tex`
- `paper/sections/A_appendix.tex`

## Paper Changes

### `paper/sections/4_results.tex`

- Added `Target-Only Best Fixed Budget` to the broad benchmark summary table.
- Expanded the baseline description from six to seven baselines.
- Defined the fairness comparator explicitly:
  - same `k=8` target calibration split as `Ours: Tiny Calibration`
  - selects the best fixed budget from `{b0,b1,b2}` by calibration utility
  - tie-breaks by lower regret
- Updated the broad-benchmark interpretation paragraph:
  - `Ours` remains best on macro utility
  - `Short-CoT` remains best on macro regret
  - the same-budget fairness comparator is nearly tied with `Ours`
  - `12/15` cases are exactly matched
  - the remaining `3/15` differences come from occasional `b2` selection
- Clarified that adding this fairness comparator does not change any case-level winner identity.

### `paper/sections/A_appendix.tex`

- Added `Target-Only Best Fixed Budget` to `tab:broad_macro_by_model`.
- Added `Target-Only Best Fixed Budget` rows to every dataset block in `tab:broad_full`.
- Updated all dataset `\multirow{}` counts from `7` to `8`.
- Added one concise paragraph defining the appendix-only baselines:
  - `Prompt Rule`
  - `Delta Ridge`
  - `Delta Threshold`
  - `Source-Aware Two-Stage`
  - `Value Ridge`
  - `Value+Risk Fallback`

## Commands

### 1. Initial `latexmk` attempt

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe' -C
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe' -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Result:

- `latexmk -C` succeeded.
- `latexmk -pdf` failed on Windows process spawning for `bibtex`, even though MiKTeX binaries were installed.

Observed error:

```text
bibtex main: Could not open bibtex log file for 'main'
Can't spawn "bibtex  "main.aux""
```

### 2. Explicit local compile workaround

```powershell
$env:PATH = 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64;' + $env:PATH
& pdflatex -interaction=nonstopmode -halt-on-error main.tex
& bibtex main
& pdflatex -interaction=nonstopmode -halt-on-error main.tex
& pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Result:

- Full compile succeeded.
- Output:
  - `paper/main.pdf`
  - `32` pages
  - file size `700806` bytes

## Post-Compile Checks

### Warnings in `main.log`

Searched with:

```powershell
rg -n "undefined|Citation|Warning" main.log
```

Result:

- No undefined citations or undefined references remain in the final log.
- Remaining warnings are only float-placement warnings:
  - ``LaTeX Warning: `h' float specifier changed to `ht'.``

### PDF metadata

Checked with:

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdfinfo.exe' main.pdf
```

Result:

- `Pages: 32`
- `File size: 700806 bytes`

### Font embedding

Checked with:

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdffonts.exe' main.pdf
```

Result:

- All listed fonts are embedded (`emb = yes` for every row).

## Key Numerical Facts Written Into the Paper

- Broad benchmark macro summary:
  - `Target-Only Best Fixed Budget`: utility `-0.005`, regret `0.149`, fallback-safe `0.267`, capture-rate `0.733`
  - `Ours: Tiny Calibration`: utility `-0.003`, regret `0.148`, fallback-safe `0.287`, capture-rate `0.713`
- By model family:
  - Qwen3-8B: `0.077 / 0.157`
  - Phi-4-mini: `-0.041 / 0.180`
  - Gemma-3-4B: `-0.052 / 0.111`
- Case-level relation to `Ours`:
  - exact match on `12/15` cases
  - residual differences only on:
    - `BBH-4 / Qwen3-8B`
    - `StrategyQA / Phi-4-mini`
    - `CommonsenseQA / Phi-4-mini`

## Outcome

- The broad-benchmark fairness gap is now explicitly addressed inside the paper.
- The revised text supports the intended claim:
  - `Ours` is a minimal, competitive repair
  - not a universal winner over all baselines under all metrics
- Local PDF compilation now works on this machine via explicit `pdflatex/bibtex` invocation.
