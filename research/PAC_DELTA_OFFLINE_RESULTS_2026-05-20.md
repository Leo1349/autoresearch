# PAC-Delta Offline Phase-1 Results

Date: 2026-05-20

## Executive Verdict

PAC-Delta is implemented and reproducible as an offline analysis, but the current evidence is **mixed-to-negative for a main-method claim**.

The method is still scientifically useful as a diagnostic:

- cost-only proxies consistently reduce CI width by a small amount;
- prompt token/char proxies are often rejected by the self-audit gate;
- nonzero log-prob proxies are mostly rejected and do not improve decisions;
- none of the tested proxies improves utility or sign accuracy over the corresponding PAC target-only CI decision;
- SASC-style target-only point decisions often outperform the conservative PAC-CI decision on utility/regret.

Recommendation:

> Do not promote PAC-Delta as the next main innovation yet. Keep it as an appendix/diagnostic result unless a stronger deployable proxy or a less conservative decision rule produces clear gains.

## Implemented Components

- Core estimator:
  - `eco_thinker/analysis/pac_delta.py`
- Offline runner:
  - `eco_thinker/scripts/run_pac_delta_offline.py`
- Tests:
  - `tests/test_pac_delta.py`
- Plan:
  - `research/PAC_DELTA_OFFLINE_PHASE1_PLAN_2026-05-20.md`
- Outputs:
  - `research/local_validation/pac_delta_2026-05-20/mixed_main/`
  - `research/local_validation/pac_delta_2026-05-20/holdout/`
  - `research/local_validation/pac_delta_2026-05-20/logprob_holdout/`

## Method Implemented

For rows with true paired utility gap:

```text
D(x) = U(b1, x) - U(b0, x)
```

PAC-Delta estimates:

```text
Delta_hat = mean_pool m(x) + mean_anchor [D(x)-m(x)]
```

The proxy is used only if the anchor audit passes:

```text
Var_anchor(D-m) < Var_anchor(D)
```

The runner also reports:

- `target_only_point`: SASC-style point decision, choose `b1` if anchor mean gap is positive.
- `target_only`: conservative PAC-CI decision, choose `b1` only if lower CI bound is positive.
- proxy-assisted PAC-CI variants:
  - `cost_only_proxy`
  - `prompt_tokens_only_proxy`
  - `prompt_chars_only_proxy`
  - `log_prob_delta_proxy` when nonzero log-prob rows exist.

## Protocols Run

### Mixed main

Input:

```text
research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl
```

Command:

```powershell
python -m eco_thinker.scripts.run_pac_delta_offline research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl --output-dir research/local_validation/pac_delta_2026-05-20/mixed_main --k-values 2,4,8,16 --seeds 0,1,2,3,4
```

Key result:

| Method | k | Utility | Regret | Sign Acc | Proxy Use | CI Width |
|---|---:|---:|---:|---:|---:|---:|
| SASC target-only point | 2 | -0.077144 | 0.085910 | 0.880 | 0.000 | 0.272699 |
| PAC target-only CI | 2 | -0.088705 | 0.097471 | 0.800 | 0.000 | 0.272699 |
| PAC cost-only proxy | 2 | -0.088705 | 0.097471 | 0.800 | 1.000 | 0.262400 |
| SASC target-only point | 8 | -0.076939 | 0.085812 | 0.840 | 0.000 | 0.136122 |
| PAC target-only CI | 8 | -0.088451 | 0.097324 | 0.800 | 0.000 | 0.136122 |
| PAC cost-only proxy | 8 | -0.088451 | 0.097324 | 0.800 | 0.880 | 0.127471 |

Interpretation:

- Cost-only proxy narrows CI width by about `0.009-0.014`, but does not improve sign accuracy or utility.
- SASC point decision remains stronger than PAC-CI on small k.

### Holdout

Input:

```text
research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl
```

Command:

```powershell
python -m eco_thinker.scripts.run_pac_delta_offline research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl --output-dir research/local_validation/pac_delta_2026-05-20/holdout --k-values 2,4,8,16 --seeds 0,1,2,3,4
```

Key result:

| Method | k | Utility | Regret | Sign Acc | Proxy Use | CI Width |
|---|---:|---:|---:|---:|---:|---:|
| SASC target-only point | 2 | -0.091231 | 0.121207 | 0.800 | 0.000 | 0.455592 |
| PAC target-only CI | 2 | -0.110499 | 0.140476 | 0.667 | 0.000 | 0.455592 |
| PAC cost-only proxy | 2 | -0.110499 | 0.140476 | 0.667 | 1.000 | 0.437333 |
| SASC target-only point | 8 | -0.092227 | 0.121975 | 0.667 | 0.000 | 0.252963 |
| PAC target-only CI | 8 | -0.110874 | 0.140623 | 0.667 | 0.000 | 0.252963 |
| PAC cost-only proxy | 8 | -0.110874 | 0.140623 | 0.667 | 0.933 | 0.239785 |

Interpretation:

- Cost-only proxy again narrows CI width slightly.
- It does not improve utility, regret, or sign accuracy.
- SASC point decision is clearly better at k=2 and k=4.

### Nonzero log-prob holdout

Input:

```text
research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/source_target_holdout/source_target_predictions.jsonl
```

Command:

```powershell
python -m eco_thinker.scripts.run_pac_delta_offline research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/source_target_holdout/source_target_predictions.jsonl --output-dir research/local_validation/pac_delta_2026-05-20/logprob_holdout --k-values 2,4,8,16 --seeds 0,1,2,3,4
```

Key result:

| Method | k | Utility | Regret | Sign Acc | Proxy Use | CI Width |
|---|---:|---:|---:|---:|---:|---:|
| PAC target-only CI | 2 | -0.109599 | 0.078840 | 0.750 | 0.000 | 0.257316 |
| PAC log-prob delta | 2 | -0.109599 | 0.078840 | 0.750 | 0.000 | 0.257316 |
| PAC cost-only proxy | 2 | -0.109599 | 0.078840 | 0.750 | 1.000 | 0.246000 |
| PAC target-only CI | 8 | -0.109885 | 0.078891 | 0.750 | 0.000 | 0.164438 |
| PAC log-prob delta | 8 | -0.109885 | 0.078891 | 0.750 | 0.100 | 0.162481 |
| PAC cost-only proxy | 8 | -0.109885 | 0.078891 | 0.750 | 0.850 | 0.149630 |

Interpretation:

- Log-prob proxy is rejected at k=2 and k=4, and used rarely at k=8/k=16.
- It does not improve utility or sign accuracy.
- Cost-only remains the only proxy with consistent CI-width compression, but the compression does not change decisions.

## Go / No-Go Assessment

| Criterion | Result | Judgment |
|---|---|---|
| Smaller CI width than target-only | Mostly yes for cost-only, weakly for log-prob at larger k | Diagnostic positive |
| Better sign accuracy at k=2 or k=4 | No | No-go for main claim |
| Better utility/regret | No | No-go for main claim |
| Safe on fallback-heavy targets | No regression relative to PAC-CI, but worse than SASC point in some protocols | Mixed |
| Audit rejects weak/harmful proxies | Yes, especially prompt/log-prob proxies | Diagnostic positive |

Final status:

```text
PAC-Delta phase-1 = diagnostic / appendix candidate, not main innovation.
```

## Recommended Next Action

Do not spend remote GPU time on PAC-Delta as currently defined.

Two possible follow-ups:

1. Keep PAC-Delta as an appendix result:
   - "Audited proxies can modestly reduce uncertainty, but cheap deployable proxies do not replace target labels or improve target policy selection."

2. If continuing innovation search:
   - move away from conservative CI decision rules;
   - focus on improving SASC itself, e.g. adaptive target-label allocation, paired uncertainty-aware point decisions, or learned proxy scaling with held-out target anchors;
   - use `target_only_point` as the actual baseline, not PAC target-only CI.

## Verification

- `python -m pytest tests/test_pac_delta.py -q`
  - `9 passed in 0.04s`
- `python -m pytest tests/test_pac_delta.py tests/test_tacit_features.py tests/test_tacit_active.py tests/test_objective_improvements.py -q`
  - `21 passed in 0.08s`

