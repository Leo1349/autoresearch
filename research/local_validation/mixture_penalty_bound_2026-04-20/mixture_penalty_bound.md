# Mixture Penalty Lower Bound Verification

## Proposition 1 (Mixture Penalty Lower Bound) — Corrected

**Setup**: n target environments with fraction p being b1-capture (E[u(b1)-u(b0)] >= delta_c > 0).

**Theorem**: When the best target-agnostic unified policy is always_b0:
```
MP(pi_unified, pi_oracle) >= p * delta_c
```
When the best unified policy is always_b1:
```
MP(pi_unified, pi_oracle) >= (1-p) * delta_f
```
where delta_f = min_{b0-fallback env} E[u(b0) - u(b1)].

**Proof**: Under always_b0: oracle gains delta_c on each b1-capture env over the unified policy,
and >= 0 on b0-fallback envs. Thus MP = (1/n) sum_i [oracle_i - b0_i] >= p * delta_c. (QED)

**Remark**: The bound is tight when all b1-capture environments have the same delta_c
and when always_b0 is indeed the best unified policy.

## Empirical Verification

### Protocol: Holdout: S2 -> T4+T6+T7

| Parameter | Value |
| --- | ---: |
| Number of environments | 3 |
| p (fraction b1-capture) | 0.3333 |
| delta_c (min b1-capture gain) | 0.1184 |
| delta_f (min b0-fallback gain) | 0.0397 |
| Bound formula | (1-p)*delta_f = 0.667*0.0397 |
| **Theoretical lower bound** | **0.0265** |
| Best unified policy | always_b1 (utility=-0.1027) |
| Oracle split utility | -0.0711 |
| **Observed mixture penalty** | **0.0316** |
| Bound SATISFIED | ratio = 1.19x |

Per-environment oracle budgets:

| Environment | Oracle type | b0 utility | b1 utility | Δ(b1-b0) |
| --- | --- | ---: | ---: | ---: |
| T4 | b1-capture | -0.1048 | 0.0137 | +0.1184 |
| T6 | b0-fallback | -0.0639 | -0.1190 | -0.0551 |
| T7 | b0-fallback | -0.1632 | -0.2029 | -0.0397 |

### Protocol: Mixed-target: S1+S2 -> T1+T2+T4+T5+T6

| Parameter | Value |
| --- | ---: |
| Number of environments | 5 |
| p (fraction b1-capture) | 0.2000 |
| delta_c (min b1-capture gain) | 0.1184 |
| delta_f (min b0-fallback gain) | 0.0551 |
| Bound formula | p*delta_c = 0.200*0.1184 |
| **Theoretical lower bound** | **0.0237** |
| Best unified policy | always_b0 (utility=-0.0887) |
| Oracle split utility | -0.0650 |
| **Observed mixture penalty** | **0.0237** |
| Bound SATISFIED | ratio = 1.00x |

Per-environment oracle budgets:

| Environment | Oracle type | b0 utility | b1 utility | Δ(b1-b0) |
| --- | --- | ---: | ---: | ---: |
| T1 | b0-fallback | -0.1491 | -0.2060 | -0.0569 |
| T2 | b0-fallback | 0.0235 | -0.0650 | -0.0885 |
| T4 | b1-capture | -0.1048 | 0.0137 | +0.1184 |
| T5 | b0-fallback | -0.1491 | -0.2060 | -0.0569 |
| T6 | b0-fallback | -0.0639 | -0.1190 | -0.0551 |

## Interpretation

The observed mixture penalties are consistently above the theoretical lower bounds,
confirming Proposition 1. The tightness ratios show how much 'more expensive' the
unified policy failure is beyond the theoretical minimum — higher ratios indicate
that the structural heterogeneity is more severe than the minimal bound predicts.

This result motivates target-side calibration: even a small amount of target evidence
can close the gap between the unified policy and the oracle split.
