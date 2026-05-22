# CATC / PAC-SASC Strong Contribution Design

Date: 2026-05-20

Status: proposed main-method upgrade design. No code implementation in this document.

## 1. Executive Summary

The strongest next contribution is not another proxy router. It is a certified version of the paper's existing SASC idea:

> **Certified Adaptive Target Calibration (CATC): a sequential target-side policy-selection algorithm for test-time compute under shift, with finite-sample confidence certificates and near-optimality guarantees.**

Current SASC is empirically strong but algorithmically simple. CATC upgrades it into a formal method:

- candidate policies can be `{always_b0, always_b1}` or a larger policy pool;
- target calibration labels are acquired sequentially;
- each policy's target utility is tracked with confidence bounds;
- the algorithm stops early when one policy is certified `epsilon`-optimal;
- output includes the selected policy, used label budget, confidence interval, certified regret bound, and stop reason.

This turns the paper's positioning from:

> "tiny target calibration is a strong empirical baseline"

into:

> "shift-robust test-time compute can be formulated as target-side best-policy identification; CATC solves it with a small labeled calibration budget and a finite-sample certificate."

## 2. Why This Is Stronger Than PAC-Delta

PAC-Delta tried to use cheap proxies as variance reducers. Offline phase-1 showed:

- cost-only proxy slightly narrows CI but does not improve decisions;
- prompt/log-prob proxies are mostly rejected;
- SASC target-only point decisions remain stronger than conservative PAC-CI decisions.

CATC therefore keeps the reliable part:

- paired target utility observations;
- target-wise policy selection;
- small calibration budgets.

It removes the weak part:

- no dependence on label-free proxies;
- no claim that cheap features solve target shift;
- no over-conservative CI rule that loses to SASC.

The innovation becomes a principled target-label allocation and stopping algorithm, not a proxy-replacement story.

## 3. Problem Formulation

Let a target environment be `e`. Let candidate compute policies be:

```text
Pi = {pi_1, ..., pi_M}
```

Examples:

- minimal pool: `{always_b0, always_b1}`;
- full fixed-budget pool: `{always_b0, always_b1, always_b2}`;
- router pool: source-trained router, confidence router, BEST-Route-style adapted router, SASC fixed decisions;
- hybrid pool: fixed budgets plus selected lightweight routers.

For target calibration example `x_i`, evaluating policy `pi` gives:

```text
Z_i(pi) = U(x_i, e, pi(x_i)).
```

The target utility of policy `pi` is:

```text
mu_e(pi) = E_{x~e}[Z(pi)].
```

Goal:

```text
return pi_hat such that mu_e(pi*) - mu_e(pi_hat) <= epsilon
with probability at least 1-delta,
using as few target calibration examples as possible.
```

Here:

```text
pi* = argmax_{pi in Pi} mu_e(pi).
```

This is best-arm identification, but the "arms" are test-time compute policies and the reward is cost-sensitive utility under target shift.

## 4. Algorithm: CATC

### 4.1 Inputs

```text
target examples stream X_e
candidate policies Pi
minimum labels k_min
maximum labels k_max
confidence delta
indifference tolerance epsilon
utility bound [a, b]
confidence mode: empirical_bernstein or hoeffding
evaluation mode: paired
```

The recommended first implementation uses paired evaluation:

- for each calibration example, collect utilities for all fixed-budget policies in the pool;
- this matches existing artifacts where `utility_by_budget` is available;
- for router policies, use existing `source_target_predictions.jsonl` if each policy has a row per example.

### 4.2 State

For each policy `pi`, after `t` calibration examples:

```text
mean_t(pi) = average utility
radius_t(pi) = confidence radius
LCB_t(pi) = mean_t(pi) - radius_t(pi)
UCB_t(pi) = mean_t(pi) + radius_t(pi)
```

For paired policy gaps, maintain:

```text
D_t(pi, rho) = average [Z_i(pi) - Z_i(rho)]
R_t(pi, rho) = confidence radius over paired differences
LCB_gap_t(pi, rho) = D_t(pi, rho) - R_t(pi, rho)
```

The paired-gap version is preferred because it reduces variance: policies are evaluated on the same examples.

### 4.3 Stop Rule

Let:

```text
best_t = argmax_pi mean_t(pi)
challenger_t = argmax_{rho != best_t} UCB_t(rho)
```

CATC stops when either condition holds:

#### Policy-value certificate

```text
LCB_t(best_t) >= max_{rho != best_t} UCB_t(rho) - epsilon
```

#### Paired-gap certificate

For all challengers `rho`:

```text
LCB_gap_t(best_t, rho) >= -epsilon
```

If neither condition holds by `k_max`, return the current empirical best policy with a residual certificate:

```text
certified_regret_bound = max_rho UCB_t(rho) - LCB_t(best_t)
```

### 4.4 Output

For each target environment:

```json
{
  "selected_policy": "always_b1",
  "used_k": 8,
  "stopped": true,
  "stop_reason": "paired_gap_certificate",
  "epsilon": 0.01,
  "delta": 0.05,
  "estimated_utility": 0.123,
  "certified_regret_bound": 0.009,
  "best_challenger": "always_b0",
  "target_type": "b1_capture",
  "eval_mean_utility": 0.118,
  "eval_mean_regret": 0.031
}
```

## 5. Confidence Bounds

### 5.1 Hoeffding Bound

For bounded utility in `[a,b]`, width `R=b-a`, with `M` policies and time-uniform union bound over `t <= k_max`:

```text
rad_t = R * sqrt(log(2*M*k_max/delta)/(2*t))
```

This is simple and conservative.

### 5.2 Empirical Bernstein Bound

For sample variance `s_t^2`:

```text
rad_t = sqrt(2*s_t^2*log(3*M*k_max/delta)/t)
        + 3*R*log(3*M*k_max/delta)/t
```

This can stop earlier when observed variance is low.

### 5.3 Paired-Difference Bound

For each pair `(pi, rho)`, define:

```text
D_i = Z_i(pi) - Z_i(rho)
```

Then use the same empirical Bernstein radius on `D_i`, with range:

```text
R_gap <= 2R
```

or the tighter observed maximum-minus-minimum bound if the implementation keeps it explicitly.

The paired-difference version should be the primary CATC variant because the paper's core decision is usually `b1` vs `b0`, and paired utility gaps have lower variance than independent policy means.

## 6. Theoretical Claims

### Theorem 1: Finite-Sample Correctness

Assume per-example utilities are bounded in `[a,b]`, and all confidence intervals are built with a valid time-uniform union bound over policies and calibration steps. With probability at least `1-delta`, for every target environment and every step `t <= k_max`, all true policy utilities lie inside their confidence intervals:

```text
mu_e(pi) in [LCB_t(pi), UCB_t(pi)] for all pi in Pi.
```

Consequently, if CATC stops by the policy-value certificate, its selected policy is `epsilon`-optimal:

```text
mu_e(pi*) - mu_e(pi_hat) <= epsilon.
```

### Theorem 2: Paired-Gap Certificate

Under the same boundedness assumption, if the paired-gap confidence intervals are valid for all ordered pairs `(pi, rho)`, then the paired-gap stop condition:

```text
LCB_gap_t(pi_hat, rho) >= -epsilon for all rho != pi_hat
```

implies:

```text
mu_e(pi*) - mu_e(pi_hat) <= epsilon
```

with probability at least `1-delta`.

### Theorem 3: Margin-Dependent Sample Complexity

Let:

```text
Delta_e = mu_e(pi*) - max_{pi != pi*} mu_e(pi)
```

If `Delta_e > epsilon`, then Hoeffding CATC stops after:

```text
O(R^2 log(M*k_max/delta) / (Delta_e - epsilon)^2)
```

calibration examples.

This turns the current empirical observation into a formal statement:

- easy targets with large utility gap stop early;
- near-boundary targets such as T7 require more calibration;
- mixture penalty is reduced most efficiently when the calibration budget is spent on high-margin target-type decisions.

### Theorem 4: Mixture-Penalty Recovery Bound

Let target environments have weights `w_e`. Let `pi_uni` be the best target-agnostic policy and `pi_e*` the target-wise oracle policy in `Pi`. If CATC returns an `epsilon_e`-optimal policy for each target with failure probability `delta_e`, then with probability at least `1 - sum_e delta_e`:

```text
E_e[mu_e(pi_CATC(e))]
>=
E_e[mu_e(pi_e*)] - E_e[epsilon_e].
```

Therefore CATC recovers the mixture penalty up to calibration error:

```text
Utility(CATC) - Utility(pi_uni)
>=
MixturePenalty(Pi) - E_e[epsilon_e].
```

This is the theoretical bridge from the paper's current diagnostic decomposition to a certified algorithmic contribution.

## 7. Relationship to Existing SASC

Current SASC:

```text
fixed k, two policies, point decision, empirical stopping heuristic
```

CATC:

```text
adaptive k, arbitrary policy pool, certified epsilon-optimal decision, explicit regret certificate
```

SASC becomes a special case:

```text
Pi = {always_b0, always_b1}
k fixed
epsilon = 0
decision = sign(mean utility gap)
no certificate
```

This is important for paper writing. We should not discard SASC. We should present CATC as the formal version that explains and controls SASC's behavior.

## 8. Experimental Plan

### 8.1 Main Offline Replay

Run CATC on existing artifacts:

1. Mixed main:

```text
research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl
```

2. Holdout:

```text
research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl
```

3. Extended set:

```text
research/local_validation/2026-04-29_best_route_bo1/extended_s2_t4_t6_t7_t11_t12/source_target_predictions.jsonl
```

4. Broad benchmark cases:

```text
research/local_validation/2026-04-29_best_route_bo1/broad_latest_models_plus_gemma/cases/*/*/source_target_predictions.jsonl
```

### 8.2 Candidate Policy Pools

#### Pool A: Minimal fixed pool

```text
{always_b0, always_b1}
```

This is the cleanest theoretical comparison and directly matches the main SASC claim.

#### Pool B: Three fixed budgets

```text
{always_b0, always_b1, always_b2}
```

This tests whether CATC can safely include expensive `b2` without over-escalation.

#### Pool C: Paper policy pool

Use policies present in `source_target_predictions.jsonl`, restricted to policies with complete rows per target example.

Examples:

- `always_b0`
- `always_b1`
- `always_b2`
- source-trained routers
- confidence / adapted external baselines when present.

This is less clean theoretically but valuable for showing CATC as a wrapper around any policy family.

### 8.3 Baselines

Compare against:

- Best unified policy in same pool.
- Oracle target-wise split in same pool.
- Existing fixed-k SASC at `k=2,4,8,16,32`.
- Existing heuristic sequential SASC.
- Conservative PAC target-only CI from PAC-Delta.
- CATC-Hoeffding.
- CATC-Empirical-Bernstein.
- CATC-PairedGap-Empirical-Bernstein.

### 8.4 Metrics

Primary:

- mean utility;
- mean regret;
- calibration labels used, `used_k`;
- utility gain over best unified;
- fraction of mixture penalty recovered;
- regret reduction over best unified;
- sign accuracy / target-type accuracy for Pool A;
- certified regret bound.

Safety:

- over-escalation rate: selects `b1`/`b2` when fallback is better;
- under-escalation rate: selects `b0` when extra compute is better;
- stop failure rate: reaches `k_max` without certificate;
- certificate coverage: empirical frequency that true chosen-policy regret is below certified bound.

Efficiency:

- mean used k;
- median used k;
- percentage stopped at `k_min`;
- performance at equal average label budget.

### 8.5 Expected Positive Pattern

CATC should be promoted only if it shows at least two of:

- matches or improves SASC utility at lower average `used_k`;
- reduces over-escalation on fallback targets relative to fixed-k SASC;
- recovers at least `70%` of the oracle mixture penalty at `mean used_k <= 8`;
- empirical Bernstein or paired-gap bound stops earlier than Hoeffding without coverage failure;
- certificate coverage is conservative but not vacuous.

## 9. Implementation Design

### 9.1 New Analysis Module

Create:

```text
eco_thinker/analysis/catc.py
```

Responsibilities:

- confidence-bound functions;
- policy utility matrix construction;
- CATC sequential loop;
- paired-gap certification;
- replay simulation across target environments and random seeds;
- aggregate metrics and markdown summaries.

Suggested public API:

```python
def hoeffding_radius(range_width: float, t: int, log_term: float) -> float: ...

def empirical_bernstein_radius(values: Sequence[float], range_width: float, log_term: float) -> float: ...

def policy_confidence_state(values_by_policy: dict[str, list[float]], ...) -> dict: ...

def catc_select_policy(rows: Sequence[dict], policies: Sequence[str], config: CatcConfig) -> dict: ...

def simulate_catc(rows: Sequence[dict], config: CatcConfig, seeds: Sequence[int]) -> list[dict]: ...
```

### 9.2 New Runner

Create:

```text
eco_thinker/scripts/run_catc_offline.py
```

Responsibilities:

- load `source_target_predictions.jsonl`;
- group rows by `(environment, example_id, policy)`;
- keep policies with complete target examples;
- support pool selection:
  - `--policy-pool fixed2`
  - `--policy-pool fixed3`
  - `--policy-pool all-complete`
- run CATC variants;
- output:
  - `catc_results.csv`
  - `catc_summary.json`
  - `catc_summary.md`
  - `catc_policy_traces.jsonl`
  - `catc_comparison.csv`

### 9.3 Tests

Create:

```text
tests/test_catc.py
```

Required tests:

1. Hoeffding radius shrinks with `t`.
2. Empirical Bernstein radius shrinks on low-variance observations.
3. Paired-gap certificate selects the correct policy when all paired gaps are positive.
4. CATC stops early on a large-margin target.
5. CATC reaches `k_max` on a boundary target and reports residual certificate.
6. Policy matrix builder rejects incomplete policies.
7. Runner helper reconstructs fixed2/fixed3 pools from prediction rows.

### 9.4 Documentation Outputs

Create:

```text
research/CATC_IMPLEMENTATION_PLAN_2026-05-20.md
research/CATC_OFFLINE_RESULTS_2026-05-20.md
```

Update:

```text
research/运行命令与实验记录.md
research/项目已完成工作记录.md
```

## 10. Paper Integration Plan

### 10.1 Rename Method Section

Current:

```text
Tiny and sequential target calibration
```

Proposed:

```text
Certified Adaptive Target Calibration
```

SASC becomes the heuristic/simple special case.

### 10.2 New Algorithm Box

Add an algorithm box:

```text
Algorithm 1: Certified Adaptive Target Calibration
Input: target calibration stream, policy pool Pi, epsilon, delta, k_min, k_max
for t = 1..k_max:
  evaluate policies on next target example
  update paired utility gaps
  compute confidence bounds
  if some policy is epsilon-certified:
      stop and return policy plus certificate
return empirical best plus residual bound
```

### 10.3 New Theorem Block

Add:

- finite-sample certificate theorem;
- mixture-penalty recovery theorem;
- margin-dependent label complexity proposition.

### 10.4 Results Reorganization

Main table should include:

```text
Best unified
Oracle split
SASC fixed k=8
Heuristic sequential SASC
CATC-Hoeffding
CATC-EB
CATC-PairedGap-EB
```

Columns:

```text
Utility | Regret | Used k | Mixture penalty recovered | Certified regret bound
```

### 10.5 Claims After CATC

If empirical results are positive, the paper can claim:

1. Test-time compute under shift can be formalized as target-side policy identification.
2. Heterogeneous targets create a mixture penalty for target-agnostic policies.
3. CATC recovers most of that penalty with small labeled target evidence and finite-sample certificates.
4. Proxy-only approaches remain unreliable under the tested shifts.

This is much stronger than the current SASC-only claim.

## 11. Novelty Boundary

CATC is closest to:

- best-arm identification;
- active testing / adaptive evaluation;
- conformal / risk-control methods;
- adaptive test-time compute routing.

The novelty is the combination:

```text
target-shifted test-time compute policy selection
+ paired cost-sensitive utility gaps
+ mixture-penalty recovery theorem
+ small target-label calibration certificate
```

To avoid overclaiming:

- do not say CATC invents best-arm identification;
- say it instantiates and specializes policy identification for shifted test-time compute;
- emphasize paired utility evaluation and mixture-penalty recovery;
- cite active testing and conformal risk-control as adjacent but different targets.

## 12. Risks

### Risk 1: Bounds may be too conservative

Hoeffding may stop too late or never stop before `k_max`.

Mitigation:

- include empirical Bernstein;
- include paired-gap EB;
- report residual certificates even when not stopped.

### Risk 2: CATC may not beat SASC point decision

This is possible because SASC point decision is aggressive and empirically strong.

Mitigation:

- compare on label efficiency, safety, and certificate coverage;
- position CATC as safe/certified variant;
- keep SASC as high-utility heuristic.

### Risk 3: Larger policy pools may make certification harder

More policies increase union-bound cost and near-ties.

Mitigation:

- primary theorem and main result use fixed2;
- fixed3/all-complete are secondary;
- report how policy-pool size affects `used_k`.

### Risk 4: Reviewers may see this as standard bandits

Mitigation:

- tie every theorem to mixture penalty and target-shift compute policy selection;
- show why per-example query routing is not the same as target-environment policy certification;
- emphasize paired replay on compute budgets.

## 13. Go / No-Go

Promote CATC to main method if:

- it matches SASC utility within `0.005` while using fewer labels or providing certificates;
- or it improves safety/regret on holdout fallback targets;
- or it recovers `>=70%` of mixture penalty at mean `used_k <= 8`;
- and confidence certificates are empirically valid.

Keep it as theory/appendix if:

- bounds are too conservative and never stop before `k_max`;
- utility is clearly worse than SASC with no compensating safety/certificate benefit;
- all-complete policy pools become too noisy to certify.

## 14. Immediate Next Steps

1. Write implementation plan:
   - `research/CATC_IMPLEMENTATION_PLAN_2026-05-20.md`
2. Implement with TDD:
   - `tests/test_catc.py`
   - `eco_thinker/analysis/catc.py`
   - `eco_thinker/scripts/run_catc_offline.py`
3. Run offline replay:
   - mixed main;
   - holdout;
   - extended;
   - broad benchmark if local artifacts are complete.
4. Write results:
   - `research/CATC_OFFLINE_RESULTS_2026-05-20.md`
5. If positive:
   - revise `paper/sections/3_problem_setup.tex`;
   - revise `paper/sections/4_results.tex`;
   - add theorem/algorithm box;
   - add CATC table.

## 15. Expected Paper-Level Outcome

If CATC works empirically, the paper's contribution level improves from:

```text
diagnostic empirical paper + simple calibration baseline
```

to:

```text
diagnostic empirical paper + certified target-side calibration algorithm
```

This is the cleanest route toward ACL/EMNLP main competitiveness because it adds an actual algorithmic/theoretical contribution without abandoning the evidence already accumulated.

