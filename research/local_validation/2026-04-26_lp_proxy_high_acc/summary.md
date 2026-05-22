# Phase F High-Accuracy Log-Prob Proxy Check

Source artifacts: `research/local_validation/2026-04-22_log_prob_analysis/`.

| Env | Pearson r | |r|<0.15? | LP-proxy gain vs best unified | Interpretation |
|---|---:|---:|---:|---|
| S2 | +0.193 | false | -0.0165 | weak but above strict threshold; proxy still loses utility |
| T4 | -0.184 | false | -0.0123 | weak but above strict threshold; proxy still loses utility |

Conclusion: the strict |r|<0.15 success threshold is not met on S2/T4,
but both environments remain far below the `r>0.4` success/failure-mode
boundary for an effective proxy, and the LP-based policy loses utility
against the best unified pool2 baseline in both cases.
