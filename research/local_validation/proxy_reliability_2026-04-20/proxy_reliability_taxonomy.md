# Proxy Reliability Taxonomy: Cross-Budget Divergence Analysis

## Overview

Environments are placed in a 2×2 matrix based on:
- **Row**: oracle type (b1-capture vs b0-fallback)
- **Col**: b0-b1 divergence rate (high ≥ 0.50 vs low < 0.50)

The cross-budget divergence proxy WORKS in quadrants A and B, FAILS in C and D.

## Per-Environment Results

| Env | Oracle | b0 acc | b1 acc | b1-b0 Δacc | Diverge rate | Proxy pred | Proxy OK? | Quadrant |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| T4 | b1-capture | 0.008 | 0.215 | +0.207 | 0.945 | b1-capture | **YES** | A: |
| T6 | b0-fallback | 0.055 | 0.070 | +0.016 | 0.266 | b0-fallback | **YES** | B: |
| T7 | b0-fallback | 0.000 | 0.055 | +0.055 | 0.984 | b1-capture | **NO** | C: |
| T1 | b0-fallback | 0.000 | 0.039 | +0.039 | 0.984 | b1-capture | **NO** | C: |
| T2 | b0-fallback | 0.156 | 0.156 | +0.000 | 0.211 | b0-fallback | **YES** | B: |
| T5 | b0-fallback | 0.008 | 0.047 | +0.039 | 0.969 | b1-capture | **NO** | C: |

## Quadrant Definitions

| Quadrant | Oracle | Divergence | Proxy result | Explanation |
| --- | --- | --- | --- | --- |
| A | b1-capture | high | **Works** | b0 fails (wrong answers), b1 succeeds → they produce different answers |
| B | b0-fallback | low | **Works** | both b0 and b1 can answer the task → they produce the same answer |
| C | b0-fallback | high | **Fails** | both b0 and b1 struggle, each producing different wrong answers |
| D | b1-capture | low | **Fails** | rare: b0 and b1 agree despite b1 being genuinely better overall |

## Why Proxy Fails: Theoretical Explanation

The fundamental limitation of cross-budget divergence as a label-free proxy:

```
High b0-b1 divergence has TWO causes:
  (a) b0 is wrong, b1 is right       → TRUE b1-capture signal
  (b) b0 and b1 are BOTH wrong        → FALSE positive

Without answer quality labels, we cannot distinguish (a) from (b).
```

**Evidence from this analysis:**
- T7 is quadrant C: divergence=0.984, but b0_acc=0.000 and b1_acc=0.055 → both budgets struggling
- T1 is quadrant C: divergence=0.984, but b0_acc=0.000 and b1_acc=0.039 → both budgets struggling
- T5 is quadrant C: divergence=0.969, but b0_acc=0.008 and b1_acc=0.047 → both budgets struggling

## Sufficient Condition for Proxy Reliability

The divergence proxy is reliable when the following condition holds:

```
Condition (Proxy Reliability):
  IF the parser can reliably extract the final answer at ALL budget levels
  AND b0-b1 divergence is predominantly caused by b0 parser / capability failures
  THEN cross-budget divergence rate ≈ P(b0 fails | example)
       which correlates with b1-capture environments.
```

In practice, this condition is violated when:
1. The parser captures full reasoning chains instead of final answers (structured CoT tasks)
2. Both b0 and b1 struggle with the task (hard math, complex reasoning)

