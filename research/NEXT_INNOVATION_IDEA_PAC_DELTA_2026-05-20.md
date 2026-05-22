# Next Innovation Idea: PAC-Delta

Date: 2026-05-20

Working name: **PAC-Delta: Self-Audited Proxy-Assisted Calibration for Marginal Compute Utility**

Scope: this document records the next recommended innovation point after TACIT was found negative on current artifacts. The goal is to raise the paper beyond "tiny target validation selects a budget" while avoiding overlap with recent adaptive test-time compute, conformal reasoning, and active testing work.

## 1. Bottom Line

The best next innovation point is:

> Use unreliable proxy signals only as auditable variance-reduction tools for estimating the target-side marginal utility gap, not as direct routing decisions.

The method estimates

```text
Delta_e = E_target[ U(b1) - U(b0) ]
```

with a tiny number of labeled target anchors. Existing proxies such as prompt features, source-router scores, log-probability gaps, vote margins, and budget disagreement are allowed to propose a surrogate `m(x)`, but the final decision is based on a label-corrected estimator and a confidence interval over the residuals. If the proxy does not reduce residual variance on a small pilot, the method falls back to ordinary SASC.

This is a stronger idea than promoting TACIT, because TACIT's current fingerprint/active-anchor route can be wrong in every leave-one-target case. PAC-Delta turns that weakness into the design principle: proxy signals are not trusted as classifiers; they are audited and used only when they lower the sample complexity of estimating `Delta_e`.

## 2. Why This Is Different From Current SASC

Current SASC:

```text
sample k target labels -> estimate mean utility for b0 and b1 -> choose larger
```

PAC-Delta:

```text
unlabeled target pool + source/broad proxy model -> proxy prediction m(x)
small labeled pilot -> audit whether residual D(x)-m(x) has lower variance
if proxy passes audit: estimate Delta_e with a control-variate / model-assisted estimator
if proxy fails audit: revert to SASC
confidence interval on Delta_e -> choose b1, choose b0, or request more anchors
```

where

```text
D(x) = U(b1, x) - U(b0, x).
```

The point is not that proxy signals are reliable. The point is that a bad proxy can be detected before it is allowed to influence deployment, while a partially useful proxy can reduce the number of labels needed to infer the sign of `Delta_e`.

## 3. Concrete Estimator

For a target pool `U` with cheap proxy predictions `m_i = m(x_i)` available for every unlabeled example, and a uniformly sampled labeled anchor set `L`, use

```text
hat_Delta_cv =
    mean_{i in U} m_i
    + mean_{i in L} (D_i - m_i).
```

This estimator is label-corrected. If `m` is biased, the residual term corrects the target mean under uniform sampling. If `m` is useful, the residual variance is smaller than the raw variance of `D_i`, so fewer target labels are needed to decide the sign.

For stratified or active sampling, use inclusion-probability correction:

```text
hat_Delta_ht =
    mean_U m_i
    + (1/N) sum_{i in L} (D_i - m_i) / pi_i.
```

where `pi_i` is the probability that example `i` was labeled. This keeps the estimator honest when anchors are chosen from high-uncertainty or high-variance strata.

## 4. Self-Audit Gate

PAC-Delta must not repeat TACIT's mistake of trusting a proxy because it sounds semantically plausible. Before using the proxy-corrected estimator, it runs a pilot audit:

```text
raw_var = Var_L(D_i)
resid_var = Var_L(D_i - m_i)
use_proxy iff resid_var <= rho * raw_var
```

Recommended default:

```text
rho = 0.90
```

If the proxy fails the audit, PAC-Delta reports the failure and returns to the ordinary SASC mean estimator. This makes the method robust to the negative proxy results already in the paper.

## 5. Decision Rule

Build an empirical Bernstein or conformal-style interval around the selected estimator:

```text
CI(Delta_e) = [L_e, U_e].
```

Then route at the target level:

```text
choose b1 if L_e > 0
choose b0 if U_e <= 0
otherwise collect more anchors or use the conservative target default
```

Optional cluster-level extension:

```text
estimate Delta_h per stratum/cluster h
route b1 only for strata whose L_h > 0
route b0 for strata whose U_h <= 0
fallback for uncertain strata
```

The cluster extension should be treated as phase 2. The first paper-grade version should focus on target-level `Delta_e` because it is easier to verify with existing artifacts.

## 6. Novelty Boundary Against Recent Work

Recent adaptive test-time compute and reasoning-control papers make the space crowded:

- BEST-Route routes across models and best-of-n sample counts using query difficulty and quality thresholds: https://arxiv.org/abs/2506.22716
- AdaCoT and related adaptive-CoT work optimize when/how much to reason, usually from difficulty or learned controller signals: https://arxiv.org/abs/2505.11896
- T2 adapts reasoning strategy/depth for contextual QA: https://arxiv.org/abs/2505.17427
- Thought Calibration uses hidden-state dynamics to stop reasoning when additional thoughts plateau: https://arxiv.org/abs/2505.18404
- The Art of Scaling Test-Time Compute finds no single test-time scaling strategy universally dominates: https://arxiv.org/abs/2512.02008
- Conformal Thinking / ORCA / SAFER-style work brings conformal or risk-controlled calibration into reasoning and sampling: https://arxiv.org/abs/2602.03814, https://arxiv.org/abs/2604.01170, https://arxiv.org/abs/2510.10193
- Active Testing with approximate Neyman allocation uses surrogate signals to reduce evaluation-label cost: https://arxiv.org/abs/2605.10075

PAC-Delta's defensible novelty is narrower:

> It calibrates the sign and confidence interval of the marginal compute-utility gap `U(b1)-U(b0)` under target/environment shift.

This is not the same as final-answer confidence, stopping-risk calibration, generic active testing of model accuracy, or direct difficulty routing. The target quantity is the cost-sensitive value of extra compute.

## 7. Why This Is Better Than TACIT For This Project

TACIT tried:

```text
unlabeled fingerprints -> target type prediction -> active anchors -> risk control
```

The current result is negative:

- mixed fingerprint nearest-centroid: `0/5`;
- holdout fingerprint nearest-centroid: `0/3`;
- active anchors below random-k on utility/regret;
- risk control loses too much capture recall.

PAC-Delta instead says:

```text
proxy can be wrong as a classifier and still useful as a variance reducer,
but only after a pilot residual audit.
```

This directly absorbs the negative TACIT result. It also gives a cleaner theorem than the current mixture-penalty accounting:

1. label-corrected estimator remains unbiased/consistent for the target marginal utility gap under the sampling design;
2. if residual variance is lower than raw variance, the sign-error probability improves at the same label budget;
3. if the proxy audit fails, the method falls back to SASC and does not inherit proxy-router failure.

## 8. Quick Local Feasibility Probe

I ran read-only probes on existing artifacts, without adding code or changing files.

### Main mixed protocol

File:

```text
research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl
```

Available:

- 15,360 rows;
- 5 target environments;
- fixed-policy rows for `always_b0`, `always_b1`, `always_b2`;
- source-trained router outputs such as `delta_ridge_b0_b1`, `delta_support_guard_b0_b1`, `value_risk_fallback`;
- prompt-side features.

Per-target raw paired `DeltaU = U(b1)-U(b0)`:

| Env | N | mean DeltaU | sd |
|---|---:|---:|---:|
| T1 | 128 | -0.0569 | 0.1945 |
| T2 | 128 | -0.0885 | 0.0259 |
| T4 | 256 | +0.1184 | 0.4130 |
| T5 | 128 | -0.0569 | 0.1945 |
| T6 | 256 | -0.0551 | 0.1302 |

Prompt features alone are not useful enough as a control variate: leave-one-target residual variance ratios were approximately `0.98`, `119.67`, `0.99`, `0.98`, and `1.04`. Source-router features were only mildly helpful on T1/T5 and failed on T4/T6. This is good evidence for the self-audit gate: the method must not assume proxy usefulness.

### Extended protocol with log-probability

File:

```text
research/local_validation/2026-04-29_best_route_bo1/extended_s2_t4_t6_t7_t11_t12/source_target_predictions.jsonl
```

Using prompt features plus `Delta log_prob`, residual variance ratios were:

| Env | N | corr(proxy, DeltaU) | residual/raw variance |
|---|---:|---:|---:|
| T11 / Phi-4-mini BBH-4 | 256 | 0.315 | 0.911 |
| T12 / Qwen3-8B StrategyQA | 256 | 0.199 | 0.963 |
| T4 | 256 | 0.236 | 0.946 |
| T6 | 256 | -0.033 | 2.218 |
| T7 | 128 | 0.036 | 1.284 |

This pattern is exactly what PAC-Delta is designed for: proxies can help slightly on some capture-like targets and hurt badly on fallback targets, so a safe method needs to audit residual variance and fall back when the proxy is harmful.

## 9. Candidate Comparison

| Candidate | Novelty | Feasibility | Risk | Verdict |
|---|---:|---:|---:|---|
| Utility-boundary screening | medium | very high | looks too simple | keep as foundation |
| TACIT-style label-free target inference | high | medium | already negative | appendix/future only |
| Semantic answer-transition proxy | high | low-medium | needs new raw traces/judges | future work |
| PAC-Delta control-variate calibration | medium-high | high | proxy gains may be small | recommended |

PAC-Delta is the best next idea because it is methodologically real, fits existing evidence, and has a safety valve when proxies fail.

## 10. Minimal Implementation Plan

No remote GPU is required for phase 1.

### Phase 1: Offline PAC-Delta estimator

Create:

```text
eco_thinker/analysis/pac_delta.py
eco_thinker/scripts/run_pac_delta_offline.py
tests/test_pac_delta.py
```

Inputs:

- main mixed source-target prediction files;
- holdout prediction files;
- extended T4/T6/T7/T11/T12 files;
- optional log-probability artifacts.

Outputs:

```text
research/local_validation/pac_delta_2026-05-20/
```

Core metrics:

- raw SASC estimator sign error at `k in {2,4,8,16}`;
- PAC-Delta estimator sign error at the same `k`;
- CI width reduction;
- wrong escalation / wrong fallback rate;
- utility/regret after decision;
- audit pass/fail rate by environment and proxy family.

### Phase 2: Proxy families

Start with fixed, auditable proxies:

1. prompt-only ridge;
2. source-router score/features;
3. log-probability gap where available;
4. combined proxy with cross-target leave-one-environment training;
5. oracle-labeled upper bound only for sanity, never as deployable method.

### Phase 3: Paper integration if positive

Promote only if:

- PAC-Delta reduces CI width or sign error versus SASC on at least two main/extended protocols;
- audit fallback prevents regressions on T6/T7-like fallback targets;
- utility/regret is at least tied with SASC and better in label-limited `k <= 4` settings;
- the method remains honest about label use and does not claim label-free deployment.

If phase 1 is negative, keep it as a short appendix result and do not promote.

## 11. Recommended Paper Claim If Successful

The upgraded claim would be:

> Shift-robust test-time compute should estimate the marginal value of extra compute, not trust source-trained difficulty or confidence proxies. Proxy signals that fail as routers can still reduce label complexity when used as audited control variates for target-side utility-gap calibration.

This is a cleaner and more novel method claim than "tiny target labels choose a budget", while still being much safer than "label-free TACIT solves target inference."

## 12. Commands And Search Record

Local inspection:

```powershell
Get-Content C:\Users\Administrator\.codex\skills\using-superpowers\SKILL.md
Get-Content C:\Users\Administrator\.codex\skills\brainstorming\SKILL.md
Get-Content C:\Users\Administrator\.codex\skills\dispatching-parallel-agents\SKILL.md
Get-Content -Encoding UTF8 research\PAPER_INNOVATION_REFINEMENT_PLAN_2026-05-20.md
Get-Content -Encoding UTF8 research\INNOVATIVE_METHOD_PROPOSAL_2026-05-19.md
Get-Content -Encoding UTF8 research\TACIT_EXECUTION_RESULTS_2026-05-19.md
Get-Content -Encoding UTF8 research\PAPER_INNOVATION_EVALUATION_2026-05-19.md
Get-Content research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl -TotalCount 2
rg -n "proxy|calibration|negative_regret|budget_agreement|prompt_complexity|log_prob|vote|source_target_predictions|utility_gap|delta" eco_thinker\analysis eco_thinker\scripts tests research\local_validation -g "*.py" -g "*.md"
rg --files research\router_baselines research\local_validation | rg "source_target_predictions\.jsonl|labels\.jsonl|per_env_summary\.json|proxy|calibration|tacit"
```

Read-only Python probes:

```powershell
# artifact inventory and available feature keys
# per-target paired DeltaU mean/sd
# leave-one-target prompt-feature residual variance ratio
# source-router-feature residual variance ratio
# extended protocol prompt+DeltaLP residual variance ratio
```

Web searches:

```text
arxiv 2026 adaptive test-time compute routing large language models budget reasoning
arxiv 2025 2026 test-time compute scaling language models routing budget confidence
arxiv 2026 conformal test-time reasoning large language models compute calibration
arxiv 2025 active learning calibration large language models test-time compute routing
site:arxiv.org/abs "test-time compute" "routing" "language models" "2026"
site:arxiv.org/abs "adaptive" "test-time compute" "large language models" "2026"
"Active Testing" "Large Language Models" "Approximate Neyman Allocation"
arxiv "control variate" "large language models" calibration "test-time"
arxiv "doubly robust" "LLM" routing calibration
```

Parallel agents:

- Literature scout: checked recent adaptive TTC, conformal/risk-control, and routing work.
- Feasibility scout: inspected local artifacts and ranked feasible method ideas.
- Reviewer/novelty critic: compared cost-sensitive screening, benchmark/taxonomy, and semantic-transition proxy directions.

## 13. Final Decision

Stop searching here for this round. PAC-Delta is a sufficiently promising next innovation point because it satisfies all four constraints:

1. **Novel enough:** it targets marginal compute-utility calibration under shift, not generic difficulty/confidence routing.
2. **Grounded in current evidence:** it explains why proxy routers fail while still extracting possible value from proxies.
3. **Feasible:** phase 1 is offline and uses existing artifacts.
4. **Safe for top-conference writing:** the method has a built-in audit/fallback mechanism, so it does not overclaim label-free deployment.
