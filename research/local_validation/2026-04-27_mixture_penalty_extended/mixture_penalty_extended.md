# Extended Mixture Penalty Verification (P1)

**Protocol**: Extended mixed: S2 -> T4+T6+T7+T11+T12

## Per-environment utilities (always_b0 vs always_b1)

| Env | Kind | n_b0 | n_b1 | b0 utility | b1 utility | Δ(b1-b0) | Type |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| T4 | model-shift (Qwen2.5-3B / GSM8K direct) | 256 | 256 | -0.1048 | 0.0137 | +0.1184 | b1-capture |
| T6 | cross-family (Mistral-7B / GSM8K direct) | 256 | 256 | -0.0639 | -0.1190 | -0.0551 | b0-fallback |
| T7 | cross-family holdout (Mistral-7B / GSM8K structured) | 256 | 256 | -0.1626 | -0.1870 | -0.0244 | b0-fallback |
| T11 | task-type axis (Phi-4-mini / BBH-4 structured) | 256 | 256 | -0.1015 | 0.1128 | +0.2143 | b1-capture |
| T12 | model-family + task axis (Qwen3-8B / StrategyQA structured) | 256 | 256 | -0.0861 | 0.2243 | +0.3104 | b1-capture |

## Mixture penalty and theoretical lower bound

| Quantity | Value |
| --- | ---: |
| n environments | 5 |
| b1-capture envs | T4, T11, T12 |
| b0-fallback envs | T6, T7 |
| p (b1-capture fraction) | 0.6000 |
| delta_c (min b1-capture gain) | 0.118422 |
| delta_f (min b0-fallback gain) | 0.024418 |
| macro b0 utility | -0.1038 |
| macro b1 utility | 0.0090 |
| best unified policy | always_b1 |
| best unified utility | 0.0090 |
| oracle split utility | 0.0248 |
| **observed mixture penalty** | **0.015895** |
| bound formula | (1-p) * delta_f = 0.4000 * 0.024418 |
| **theoretical lower bound** | **0.009767** |
| bound satisfied | True |
| **tightness ratio** | **1.6274x** |

