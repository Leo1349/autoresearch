# Exact vs Loose (parser-based) Accuracy Comparison

cost_weight=0.001  pool2_margin=0.02

## Per-environment

| Env | α(b0) exact | α(b0) loose | α(b1) exact | α(b1) loose | Δα loose | λΔc | Δu exact | Δu loose | label exact | label loose | universal cond. ok |
|-----|---:|---:|---:|---:|---:|---:|---:|---:|---|---|:---:|
| S2 | 0.0000 | 0.0000 | 0.0469 | 0.5703 | +0.5703 | +0.0960 | -0.0491 | +0.4743 | b0_fallback | target_b1_capture | ✓ |
| T4 | 0.0078 | 0.0156 | 0.1172 | 0.2148 | +0.1992 | +0.0954 | +0.0140 | +0.1038 | target_mixed | target_b1_capture | ✓ |
| T6 | 0.0547 | 0.0781 | 0.0703 | 0.0859 | +0.0078 | +0.0707 | -0.0551 | -0.0629 | b0_fallback | b0_fallback | ✓ |
| T7 | 0.0000 | 0.0000 | 0.0703 | 0.0820 | +0.0820 | +0.0947 | -0.0244 | -0.0127 | b0_fallback | target_mixed | ✓ |
| T8 | 0.0039 | 0.0234 | 0.0234 | 0.0352 | +0.0117 | +0.0770 | -0.0575 | -0.0653 | b0_fallback | b0_fallback | ✓ |

## 4-target holdout mixture penalty (T4+T6+T7+T8)

| Mode | best unified | best utility | oracle split | mixture penalty | p | δc_min | lower bound | tightness |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| exact | always_b0 | -0.1097 | -0.1062 | +0.0035 | 0.250 | +0.0140 | +0.0035 | 1.000x |
| loose | always_b0 | -0.0970 | -0.0710 | +0.0260 | 0.250 | +0.1038 | +0.0260 | 1.000x |
