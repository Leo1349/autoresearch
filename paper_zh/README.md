# Chinese Paper Draft

## Artifact

- `paper_zh/shift_robust_ttc_cn.md`

## Source Material

The Chinese draft is based on the current validated English paper and recent experiment records:

- `paper/sections/0_abstract.tex`
- `paper/sections/1_introduction.tex`
- `paper/sections/2_related_work.tex`
- `paper/sections/3_problem_setup.tex`
- `paper/sections/4_results.tex`
- `paper/sections/5_conclusion.tex`
- `research/paper_improvement/2026-04-21_target_labeled_baseline_fairness.md`
- `research/paper_improvement/2026-04-22_broad_fairness_paper_integration.md`

## Scope

This is a Chinese manuscript draft, not a line-by-line translation. It preserves the current paper's technical claims:

- source composition controls whether transferable test-time compute signal exists
- heterogeneous targets induce measurable mixture penalty
- the minimal two-policy pool has a sharp lower-bound interpretation
- `k=8` structure-aware sequential calibration is statistically justified
- log-probability and divergence-only proxies have structured failure modes
- the broad benchmark supports a competitive minimal-repair framing rather than a universal-winner claim
- the same-budget `Target-Only Best Fixed Budget` comparator addresses the target-label fairness objection

## Validation

Basic checks performed:

```powershell
Get-Content paper_zh\shift_robust_ttc_cn.md -TotalCount 40
(Get-Content paper_zh\shift_robust_ttc_cn.md | Measure-Object -Character -Word -Line)
rg -n "Target-Only Best Fixed Budget|0.0237|72.7|28/28|log-probability|SASC|混合惩罚" paper_zh\shift_robust_ttc_cn.md
```

Result:

- The file exists and is readable as UTF-8 Markdown.
- The draft contains the key numerical claims and fairness-baseline result.
- Current draft length is roughly 17k characters.

## Next Step

If needed, convert this Markdown draft into a formal Chinese LaTeX paper using `ctexart` or a target Chinese conference/journal template.
