# Proxy Divergence Decomposition

## Target

This analysis strengthens the proxy-reliability story by decomposing the
cross-budget divergence rate into disjoint correctness events, instead of
treating divergence as a single undifferentiated signal.

For each environment $e$, define:

- $G_e = \Pr[b_0 \text{ wrong}, b_1 \text{ correct} \mid e]$
- $R_e = \Pr[b_0 \text{ correct}, b_1 \text{ wrong} \mid e]$
- $W_e = \Pr[b_0 \text{ wrong}, b_1 \text{ wrong}, a_0 \neq a_1 \mid e]$

Then the observed divergence rate, accuracy gap, and utility gap satisfy the
exact identities:

```
q_e = \Pr[a_0 \neq a_1 \mid e] = G_e + R_e + W_e
Delta_acc(e) = Acc(b_1, e) - Acc(b_0, e) = G_e - R_e
Delta_util(e) = Delta_acc(e) - kappa_e
```

The proxy problem is therefore structural: divergence mixes useful gain
events with regression and joint-failure disagreement events, while the
decision problem is defined on utility after subtracting the cost term.

## Per-Environment Decomposition

| Env | Oracle | n | Delta_util | Delta_acc | kappa | q | G | R | W_diff | G / q | (R+W) / q |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T4 | b1-capture | 256 | +0.1184 | +0.2070 | 0.0886 | 0.9453 | 0.2070 | 0.0000 | 0.7383 | 21.9% | 78.1% |
| T6 | b0-fallback | 256 | -0.0551 | +0.0156 | 0.0707 | 0.2656 | 0.0156 | 0.0000 | 0.2500 | 5.9% | 94.1% |
| T7 | b0-fallback | 128 | -0.0397 | +0.0547 | 0.0944 | 0.9844 | 0.0547 | 0.0000 | 0.9297 | 5.6% | 94.4% |
| T1 | b0-fallback | 128 | -0.0569 | +0.0391 | 0.0960 | 0.9844 | 0.0391 | 0.0000 | 0.9453 | 4.0% | 96.0% |
| T2 | b0-fallback | 128 | -0.0885 | +0.0000 | 0.0885 | 0.2109 | 0.0000 | 0.0000 | 0.2109 | 0.0% | 100.0% |
| T5 | b0-fallback | 128 | -0.0569 | +0.0391 | 0.0960 | 0.9688 | 0.0469 | 0.0078 | 0.9141 | 4.8% | 95.2% |

## Main Findings

1. High divergence is not the same object as positive utility transfer.
2. Even on the only clear b1-capture target (T4), most divergence still comes
   from `both wrong, different answers`, not from pure `b0 wrong, b1 correct`
   events.
3. On the false-positive environments T1, T5, and T7, more than 94% of
   divergence is nuisance mass `(R + W)` rather than true gain mass `G`.
4. The b0-fallback targets can still have positive `Delta_acc`, but they remain
   negative in utility because the gain mass is too small to clear the fixed
   cost penalty `kappa_e`.
5. Therefore, any threshold on divergence alone is non-identifiable without an
   extra assumption that controls `W_e`, `R_e`, and the cost threshold.

## Paper-Ready Interpretation

A divergence-only proxy observes $q_e = G_e + R_e + W_e$, while the decision
problem is driven by the sign of $Delta_util(e) = G_e - R_e - kappa_e$. These
are different objects. The proxy can only work when the nuisance mass
$R_e + W_e$ is known to be small and the remaining gain mass is large enough
to exceed the cost threshold $kappa_e$; our structured targets violate exactly
this condition.

