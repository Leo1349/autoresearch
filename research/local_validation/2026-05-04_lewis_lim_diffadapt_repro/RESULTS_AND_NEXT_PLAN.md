# Results And Next Plan

## Completed

1. Lewis-Lim Confidence-CoT baseline

- Implemented `lewis_lim_confidence_cot_b0_b1`.
- Because current raw artifacts do not contain answer probabilities, P(True),
  margin confidence, or verbalized confidence, the implemented baseline uses
  the available B0 mean generated-token log-probability as a direct-answer
  confidence/perplexity proxy.
- Broad 15-case macro:
  - utility/regret: `-0.0561 / 0.1961`
  - better than BEST-Route-BO1 (`-0.0951 / 0.2351`) and the older
    Confidence/Early-stop (`-0.0769 / 0.2170`)
  - behind Short-CoT (`-0.0058 / 0.1458`) and Ours: Tiny Calibration
    (`-0.0033 / 0.1477`)
- Round14 full64 check:
  - selected B0 for 64/64 structured StrategyQA target examples
  - target utility/regret/accuracy/cost: `-0.1060 / 0.4467 / 0.0000 / 106.0`

Interpretation: this closes the baseline slot as an honest Lewis-Lim-style
confidence gate, while showing the same risk emphasized by Lewis-Lim and by our
own proxy analysis: one confidence signal is not stable under source-target
shift.

2. DiffAdapt hidden-state probe

- Added `eco_thinker/scripts/run_hidden_state_probe.py`.
- The runner reuses existing raw prompts and labels, performs prefill-only
  hidden-state extraction through `HFCausalLMAdapter.prefill()`, trains a
  source-only dual-ridge probe on `delta_u(b1)-delta_u(b0)`, and evaluates
  B0/B1 target routing.
- CLI import/help works locally.
- Full GPU run completed on the reopened remote.
- Remote artifact root:
  `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64`.
- Target metrics:
  - utility/regret: `0.0052 / 0.3355`
  - accuracy/cost: `0.1563 / 151.0`
  - oracle match: `0.3594`
  - best-enabled budget accuracy: `0.4844`
  - B1 rate: `0.4688`
- It selected 34 B0 and 30 B1 on the 64 target examples.

Interpretation: the hidden-state probe is better than the Lewis-Lim Round14
log-prob gate, but it remains below always Short-CoT and tiny calibration on the
same target. This is useful as a transparent DiffAdapt-style approximation, not
as an official DiffAdapt reproduction.

3. BEST-Route-BO1 boundary

- Added a Limitations sentence in `paper/sections/5_conclusion.tex`.
- The paper now explicitly states that BEST-Route is a BO1 budget-only
  adaptation and not a full model-and-best-of-n reproduction with per-response
  reward traces.

4. Round14 positioning

- Added
  `research/remote_runs/2026-05-03_round14_full_remote_experiment/ROUND14_ANALYSIS.md`.
- R104 in `research/EXPERIMENT_TRACKER.md` now says Round14 is current-code
  stack/path reproduction and does not replace R099.

5. Reproducibility cleanup

- Marked stale tracker rows as `SUPERSEDED`, `EXCLUDED`, or
  `SHUTDOWN-CONFIRMED`.
- Added R105 for this run.
- `compileall` and smoke imports pass.
- `check_stack` correctly fails under `D:\python` because `PyYAML` is missing;
  release validation still requires a fresh `environment.yml` environment.
- Paper rebuild passes with TeX Live `pdflatex/bibtex/pdflatex/pdflatex`.

6. Answer-confidence Lewis-Lim preparation

- Added `HFCausalLMAdapter.score_continuations()` and
  `eco_thinker/scripts/enrich_answer_confidence.py`.
- New enriched raw fields are `answer_probability`, `answer_margin`,
  `answer_score`, `answer_top_key`, `answer_confidence_options`, and compact
  continuation scores.
- `LewisLimConfidenceCoTRouter` now prefers answer probability, then margin,
  then legacy log-prob, so old artifacts remain reproducible while new enriched
  artifacts support a stronger Lewis-Lim reproduction.
- Local compatibility check on Round14 old raw artifacts passed:
  `lewis_lim_confidence_cot_b0_b1` still uses `b0_log_prob` and reproduces
  `utility/regret/accuracy/cost = -0.106 / 0.447 / 0.000 / 106.0` on the
  structured target.
- Execution log:
  `research/local_validation/2026-05-05_answer_confidence_lewis_lim/EXECUTION_LOG.md`.

7. Remote answer-confidence Lewis-Lim run

- Completed a remote GPU enrichment pass over the Round14 raw files using the
  local Qwen3-8B snapshot.
- Enriched artifact root:
  `research/remote_runs/2026-05-05_answer_confidence_lewis_lim/`.
- Final enrichment coverage after closed-option filtering:
  - direct: `141/192` rows scored
  - short: `103/192` rows scored
  - structured: `93/192` rows scored
- The target structured B0 direct-confidence coverage is only `2/64`, so the
  Lewis-Lim policy mostly escalates missing-confidence cases to B1.
- Enriched Round14 source-target result:
  - Lewis-Lim answer-confidence CoT: `utility/regret/accuracy/cost =
    0.157 / 0.183 / 0.359 / 201.9`
  - selected B1 for `64/64` target examples
  - fallback rate `62/64 = 0.969`
- This improves the old log-prob proxy Round14 result (`-0.106 / 0.447`) and
  matches Always-B1 on this target, but remains below Round14 tiny calibration
  (`0.170 / 0.182` utility/regret).

## Next Plan

1. Finish remote DiffAdapt-style probe

- Completed in this continuation.
- Remaining action is only to keep the boundary wording explicit if this result
  enters the paper or appendix.

2. Decide whether to strengthen Lewis-Lim

- Completed for the Round14 StrategyQA full64 check.
- Remaining optional extension is to apply the same enrichment to the 15-case
  broad benchmark artifacts if the paper needs a broad-table replacement for
  the current Lewis-Lim log-prob proxy. This is more expensive and should only
  be done if reviewer risk justifies changing the baseline table.

3. Keep R099 as main T12 evidence

- Do not replace R099 n=256 with Round14 full64.
- Use Round14 only as current-stack reproducibility evidence.

4. Final release validation

- Create and activate a fresh `environment.yml` environment.
- Run:
  - `python -m compileall -q eco_thinker`
  - `python -m eco_thinker.scripts.check_stack`
  - smoke imports
  - paper build
- Archive exact table/figure manifests and hashes in the release bundle.
