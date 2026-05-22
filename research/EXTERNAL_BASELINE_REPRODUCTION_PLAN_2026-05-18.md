# External Baseline Reproduction Plan - 2026-05-18

Goal: strengthen external baseline coverage without over-claiming official
method reproduction.

## Baseline Status

| Baseline | Current status | Claim boundary | Next action |
| --- | --- | --- | --- |
| BEST-Route | `BEST-Route-BO1` implemented and evaluated on main, Extended, and broad protocols | Main-table eligible only as BO1 budget-only adaptation | Done for this cycle; wording scoped in paper |
| Lewis-Lim / confidence-CoT | Log-prob proxy broad run, answer-confidence Round14 full64 run, and R107 answer-confidence R099/T12 n=256 run | Appendix/boundary evidence; not full original instrumentation | Done for this cycle; use R107 as stronger appendix boundary check |
| DiffAdapt-style | Single-target hidden-state probe | Diagnostic only, not official reproduction | Keep in scope matrix; no main table claim |
| Fixed budgets | Complete anchor baselines | Main-table eligible | No new experiment |
| Target-only best fixed budget | Fair same-`k=8` comparator | Main-table eligible fairness comparator | Keep |

## Execution Plan and Status

1. Done. Ran Lewis-Lim-style answer-confidence enrichment on R099/T12:
   `research/benchmark_runs/2026-04-27_105325_extended_bench/`.
2. Done. Rebuilt labels from enriched raw rows.
3. Done. Reran source-target router on direct+short -> structured.
4. Done. Summarized Lewis-Lim answer-confidence row against Always-B0/B1/B2.
5. Done. Added an external/adapted baseline scope matrix to the appendix.
6. Done. Tightened paper wording:
   - BEST-Route comparisons are limited to the BO1 budget-only adaptation.
   - Lewis-Lim rows are Lewis-Lim-style, not full original reproduction.
   - DiffAdapt-style hidden-state probe is diagnostic only.
   - Broad benchmark numbers are directional, not a precise leaderboard.
   - Low `alpha(b0)` alone does not certify `b1-capture`; it only motivates
     calibration or direct `Delta alpha` estimation.

## R107 Result

Artifact directory:

```text
research/remote_runs/2026-05-18_r099_answer_confidence_lewis_lim/
```

Target metrics on R099/T12 Qwen3-8B StrategyQA n=256:

| Policy | Utility | Regret | Accuracy | Cost | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: |
| Always-B0 | -0.086 | 0.481 | 0.020 | 105.7 | 0.000 |
| Always-B1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.000 |
| Always-B2 | -0.035 | 0.430 | 0.551 | 585.7 | 0.000 |
| Lewis-Lim answer-confidence CoT | 0.225 | 0.169 | 0.426 | 200.4 | 0.961 |

Diagnostics:

```text
selected budgets: {'b1': 253, 'b0': 3}
note suffix counts: {'fallback=b1': 246, 'threshold=0.245': 10}
enrichment coverage:
  direct: 575/768 scored
  short: 450/768 scored
  structured: 350/768 scored
```

Interpretation: R107 is the strongest completed Lewis-Lim-style
answer-confidence boundary check because it uses the paper-grade T12 n=256
artifacts. It effectively collapses to Always-B1 on this target; the tiny
utility/regret edge comes from selecting B0 on 3 examples.

## Verification Plan

Local:

```powershell
python -m pytest tests/test_external_baselines.py
python -m compileall -q eco_thinker
python -m eco_thinker.scripts.inspect_tasks
```

Remote:

```bash
/root/miniconda3/bin/python -m py_compile eco_thinker/models/hf_adapter.py eco_thinker/scripts/enrich_answer_confidence.py eco_thinker/policies/stub.py eco_thinker/scripts/run_source_target_router.py eco_thinker/scripts/build_labels.py
/root/miniconda3/bin/python -m eco_thinker.scripts.enrich_answer_confidence ...
/root/miniconda3/bin/python -m eco_thinker.scripts.build_labels ...
/root/miniconda3/bin/python -m eco_thinker.scripts.run_source_target_router ...
```

Completion requires:

- Done: remote run status `DONE`.
- Done: artifacts pulled locally.
- Done: remote shutdown command sent.
- Done: two SSH probes failed after shutdown.
- Done: local verification commands recorded.

## Local Verification Results

Commands completed:

```powershell
python -m pytest tests/test_external_baselines.py
python -m pytest -q
python -m compileall -q eco_thinker
python -m eco_thinker.scripts.inspect_tasks
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe' main
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
git diff --check -- <touched files>
```

Results:

```text
pytest targeted: 4 passed in 0.14s
pytest full suite: 4 passed in 1.83s
compileall: pass
inspect_tasks: ok: True
paper compile: main.pdf generated, 39 pages, 803445 bytes
main.log final scan: no undefined references/citations and no rerun warnings
git diff --check: no whitespace errors; only CRLF conversion warnings on Windows
```

Tooling note: the PATH-default `C:\Program Files\MiKTeX 2.9` LaTeX tools fail
silently in this environment. The working toolchain is the user-local MiKTeX at
`C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64`.
