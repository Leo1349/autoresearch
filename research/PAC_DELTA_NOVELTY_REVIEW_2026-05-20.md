# PAC-Delta Novelty Review

Date: 2026-05-20

Scope: analyze whether **PAC-Delta: Self-Audited Proxy-Assisted Calibration for Marginal Compute Utility** is scientifically reasonable and novel relative to recent published/accepted papers and current arXiv preprints.

## 1. Executive Judgment

PAC-Delta is **reasonable and worth an offline implementation**, but it should not yet be promoted as a main-paper claim without empirical gains.

My score:

| Dimension | Score | Judgment |
|---|---:|---|
| Problem fit | 8.0 / 10 | Very aligned with this paper's target-shift story. |
| Method reasonableness | 7.5 / 10 | Control-variate/model-assisted estimation is statistically sound if sampling and audit are handled carefully. |
| Novelty vs adaptive TTC | 7.0 / 10 | Distinct from difficulty routing and stopping-risk calibration because it targets marginal compute utility. |
| Novelty vs active testing / doubly robust evaluation | 6.0 / 10 | This is the closest overlap; must differentiate by the target quantity and deployment decision. |
| Empirical risk | 6.0 / 10 | Current quick probes show proxy variance reduction is weak and target-dependent. |
| Overall innovation potential if positive | 7.0-7.5 / 10 | Strong enough to upgrade the method story if it beats SASC at small k. |

Final verdict:

> PAC-Delta is not a paradigm-level invention, but it is a credible method contribution: it turns failed proxy routing into audited proxy-assisted estimation of the target-side compute-utility gap.

## 2. What PAC-Delta Actually Claims

PAC-Delta should be framed narrowly:

```text
Estimate Delta_e = E_target[U(b1)-U(b0)]
with fewer target labels by using cheap proxies only as audited variance reducers.
```

It should not claim:

- label-free routing;
- universal adaptive compute;
- a new SOTA routing algorithm;
- proxy signals are reliable target-type classifiers.

The key design is:

```text
hat_Delta =
    mean_unlabeled_pool m(x)
    + mean_labeled_anchors [D(x)-m(x)]
```

where `D(x)=U(b1,x)-U(b0,x)` and `m(x)` is a cheap proxy prediction. If `Var(D-m)` is not lower than `Var(D)` on a pilot audit, the method falls back to ordinary SASC.

This is a good response to the TACIT failure: TACIT trusted proxy-derived fingerprints too much; PAC-Delta treats proxies as untrusted auxiliary information.

## 3. Literature Search Summary

### 3.1 Adaptive test-time compute and routing

**BEST-Route** is accepted to ICML 2025 and directly studies adaptive LLM routing with test-time optimal compute. It routes by choosing model and number of responses based on query difficulty and quality thresholds, reporting large cost savings with minimal performance drop.

Source: https://arxiv.org/abs/2506.22716

Overlap:

- adaptive compute allocation;
- cost-quality tradeoff;
- routing under budget.

Difference:

- BEST-Route routes across models and best-of-n response counts;
- PAC-Delta estimates the target-side sign/confidence interval of `U(b1)-U(b0)` under target/environment shift;
- PAC-Delta's unit is the marginal value of an extra reasoning budget on a shifted target, not query difficulty alone.

**AdaCoT** adaptively triggers CoT with RL to trade off reasoning quality and token cost.

Source: https://arxiv.org/abs/2505.11896

Difference:

- AdaCoT learns when to invoke CoT from implicit query complexity;
- PAC-Delta asks whether the target environment's marginal compute utility is positive and how confidently this can be known from few labels.

**T2** adapts test-time scaling strategy for contextual QA.

Source: https://arxiv.org/abs/2505.17427

Difference:

- T2 is a task-specific adaptive strategy/depth method;
- PAC-Delta is a target-shift calibration estimator for marginal compute value.

**The Art of Scaling Test-Time Compute** is a broad empirical study showing no single TTS strategy universally dominates and that strategy choice depends on model, difficulty, and budget.

Source: https://arxiv.org/abs/2512.02008

This paper actually supports the motivation for PAC-Delta, because it reinforces that compute strategy must be selected conditionally rather than treated as universal.

### 3.2 Conformal / risk-control reasoning

**Conformal Thinking** is accepted to ICML 2026 and frames reasoning budget/stopping as distribution-free risk control. It calibrates stopping thresholds and risk-accuracy tradeoffs under a validation set.

Source: https://arxiv.org/abs/2602.03814

**ORCA** calibrates the sampling process using conformal prediction and test-time training, providing valid confidence estimates under distribution shift and improving compute savings.

Source: https://arxiv.org/abs/2604.01170

**SAFER** calibrates sampling budget and filtering for risk-constrained sample-then-filter in open-ended QA.

Source: https://arxiv.org/abs/2510.10193

Overlap:

- risk control;
- calibration;
- compute efficiency.

Difference:

- these works mostly calibrate final-answer risk, sampling/stopping rules, or prediction-set/filtering risk;
- PAC-Delta calibrates the **marginal utility gap of extra compute**;
- PAC-Delta's object is not "is the answer safe/confident?" but "is the extra reasoning budget worth its cost on this shifted target?"

This distinction is meaningful, but reviewers will still see the conformal framing as close. PAC-Delta should therefore avoid claiming novelty from "confidence intervals" alone. The novelty must be the target quantity and the self-audited proxy-assisted estimator.

### 3.3 Active testing and model-assisted evaluation

**Active Testing of Large Language Models via Approximate Neyman Allocation** is a May 2026 arXiv paper. It uses surrogate-model semantic entropy to stratify the evaluation pool and approximate Neyman allocation, reducing evaluation MSE and label budget.

Source: https://arxiv.org/abs/2605.10075

**Valid Best-Model Identification for LLM Evaluation via Low-Rank Factorization** is a May 2026 arXiv paper. It combines bandit selection with cheap predicted scores and uses doubly robust estimators to retain statistical validity while reducing variance.

Source: https://arxiv.org/abs/2605.10405

These are the strongest overlap risks.

Overlap:

- surrogate/proxy predictions are used to reduce evaluation cost;
- stratification / doubly robust / variance-reduced estimators;
- finite-sample or valid confidence-style reasoning.

Difference:

- active testing estimates general model performance or benchmark risk;
- best-model identification estimates each model's benchmark performance and chooses the best model;
- PAC-Delta estimates the **paired marginal compute utility** `U(b1)-U(b0)` for a target environment and uses the estimate to decide whether to spend more test-time compute.

The difference is real but narrower than the difference vs routing papers. PAC-Delta should explicitly cite this line and say:

> We adapt the model-assisted evaluation idea to a different deployment quantity: the target-side marginal value of extra reasoning compute.

If this is not stated, reviewers may say PAC-Delta is just active testing/control variates applied to your setting.

### 3.4 Compute-aware reward/search methods

**Reward Model Generalization for Compute-Aware Test-Time Reasoning** studies how PRM generalization affects compute efficiency and proposes CATS for compute-aware tree search.

Source: https://arxiv.org/abs/2505.18065

Difference:

- CATS controls search behavior using reward-model signals;
- PAC-Delta calibrates whether a fixed extra budget has positive utility under target shift.

This is related but not a direct collision.

## 4. Is The Idea Reasonable?

Yes, for three reasons.

### 4.1 It targets the right estimand

The paper's core empirical object is not generic correctness or difficulty. It is:

```text
Delta_e = E[U(b1)-U(b0)]
```

This quantity directly determines whether `always_b1` or `always_b0` is better in the minimal policy pool. PAC-Delta estimates exactly this quantity, so it is well matched to the current paper.

### 4.2 It explains why proxies can fail as routers but still help

The current paper shows disagreement/logprob/prompt features can fail structurally as decision rules. PAC-Delta does not contradict that. It says:

```text
proxy may be biased for direct routing
but useful for variance reduction if label residuals correct it
```

This is a mature way to use weak signals. It avoids the overclaim that hurt TACIT.

### 4.3 It has a built-in safety valve

The self-audit gate is important:

```text
use proxy iff Var(D-m) < Var(D)
otherwise use SASC
```

This converts negative proxy results into an explicit method component. On fallback targets where logprob/source-router proxies hurt, PAC-Delta should reject the proxy and avoid regression.

## 5. Main Technical Risks

### Risk 1: The audit can invalidate the nominal confidence interval

If the same tiny labeled set is used both to decide whether to use the proxy and to build the final interval, the interval may be anti-conservative.

Mitigation:

- split labels into pilot-audit and estimation subsets;
- or use conservative union bounds / Bonferroni over proxy choices;
- or report intervals empirically rather than claiming strict conformal validity until the selection effect is handled.

### Risk 2: Proxy gains may be too small

The quick local probes are mixed:

- prompt-only and source-router proxies barely reduce variance in several environments and can be harmful;
- prompt + Delta logprob gives mild reduction on T11/T12/T4 but worsens T6/T7.

This means the self-audit gate is not optional. It also means expected gains may mainly appear in `k<=4`, not necessarily at `k=8` or `k=16`.

### Risk 3: Reviewers may see it as active testing

This is the strongest novelty objection. Active testing and doubly robust LLM evaluation already use surrogate predictions for label-cost reduction.

Mitigation:

- frame PAC-Delta as **compute-utility calibration under target shift**, not evaluation cost reduction;
- evaluate utility/regret decisions, not only MSE of performance estimates;
- compare against SASC and same-label target fixed-budget selection, not just uniform sampling.

### Risk 4: "PAC" name may be misleading

If no PAC-style finite-sample guarantee is proven, the name PAC-Delta may sound overclaimed.

Recommendation:

- Use a safer name in the paper draft, such as:
  - `Proxy-Audited Delta Calibration`
  - `Audited Delta Calibration`
  - `Self-Audited Utility-Gap Calibration`
- Keep PAC-Delta as an internal working name unless the proof is strong.

## 6. Innovation Assessment

### If implemented and positive

PAC-Delta can raise method innovation from about `5.5/10` to `7.0/10`.

It would provide:

1. a sharper estimand: marginal compute utility, not generic accuracy;
2. a method beyond simple target validation;
3. a principled way to use failed proxies safely;
4. a clear connection to target shift and mixture penalty.

### If implemented but weak

If it mostly falls back to SASC or gives negligible gains, it should not become the main method. It can still be an appendix result:

> proxy-assisted calibration was attempted, but current proxies did not reliably reduce label complexity.

That would still strengthen the paper's honesty, but not its algorithmic novelty.

### Current score before implementation

I would rate the innovation as:

```text
Conceptual novelty: 7.0 / 10
Statistical/method novelty: 6.5 / 10
Fit to current paper: 8.0 / 10
Risk-adjusted top-conference value: 6.8 / 10
```

The idea is good enough to implement offline, but not good enough to claim before results.

## 7. Recommended Go / No-Go Criteria

Promote PAC-Delta only if all are true:

1. It improves sign accuracy or reduces CI width versus SASC in at least two protocols.
2. It does not reduce utility/regret on fallback-heavy targets such as T6/T7.
3. The audit gate rejects harmful proxies in environments where residual variance increases.
4. It helps most at small label budgets (`k=2` or `k=4`), where SASC has the most room to improve.
5. The comparison includes:
   - SASC;
   - target-only best fixed budget at same k;
   - source-router baselines;
   - proxy-as-router ablations;
   - PAC-Delta with and without audit.

If these fail, do not promote it.

## 8. Recommended Paper Framing

The best claim would be:

> Shift-robust test-time compute should calibrate the marginal utility of extra reasoning, not directly trust difficulty or confidence proxies. Proxy signals that fail as routers can still reduce target-label complexity when used as audited control variates for utility-gap calibration.

The paper should explicitly separate this from active testing:

> Unlike active testing, whose goal is to estimate benchmark performance with fewer labels, our goal is to choose a compute policy under target shift by estimating the cost-sensitive marginal utility gap between budgets.

## 9. Sources Checked

Primary or near-primary sources:

- BEST-Route: https://arxiv.org/abs/2506.22716
- AdaCoT: https://arxiv.org/abs/2505.11896
- T2: https://arxiv.org/abs/2505.17427
- Thought Calibration: https://arxiv.org/abs/2505.18404
- The Art of Scaling Test-Time Compute: https://arxiv.org/abs/2512.02008
- Conformal Thinking: https://arxiv.org/abs/2602.03814
- ORCA: https://arxiv.org/abs/2604.01170
- SAFER: https://arxiv.org/abs/2510.10193
- Active Testing of LLMs via Approximate Neyman Allocation: https://arxiv.org/abs/2605.10075
- Valid Best-Model Identification for LLM Evaluation via Low-Rank Factorization: https://arxiv.org/abs/2605.10405
- Reward Model Generalization for Compute-Aware Test-Time Reasoning: https://arxiv.org/abs/2505.18065

## 10. Operations Record

Local files read:

```powershell
Get-Content C:\Users\Administrator\.codex\skills\using-superpowers\SKILL.md
Get-Content -Encoding UTF8 research\NEXT_INNOVATION_IDEA_PAC_DELTA_2026-05-20.md
Get-Content -Encoding UTF8 research\PAPER_INNOVATION_EVALUATION_2026-05-19.md
Get-Content -Encoding UTF8 research\TACIT_EXECUTION_RESULTS_2026-05-19.md
```

Web searches included:

```text
PAC-Delta proxy-assisted calibration marginal compute utility test-time compute
"proxy-assisted" "calibration" "control variate" "LLM"
"marginal compute utility" "test-time compute" "LLM"
"control variate" "test-time compute" "LLM"
"doubly robust" "large language model" evaluation
"control variate" "large language model" evaluation
"model-assisted" "large language model" evaluation
"proxy-assisted" "LLM" evaluation
```

Documentation changes:

```text
Added research/PAC_DELTA_NOVELTY_REVIEW_2026-05-20.md
```

Code changes: none.
