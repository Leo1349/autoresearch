# R107 R099 Answer-Confidence Lewis-Lim Baseline

Scope: appendix/boundary baseline on R099/T12 Qwen3-8B StrategyQA n=256 artifacts.

## Target Metrics

| Policy | Utility | Regret | Accuracy | Cost | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: |
| Always-B0 | -0.086 | 0.481 | 0.020 | 105.7 | 0.000 |
| Always-B1 | 0.224 | 0.171 | 0.426 | 201.5 | 0.000 |
| Always-B2 | -0.035 | 0.430 | 0.551 | 585.7 | 0.000 |
| Lewis-Lim answer-confidence CoT | 0.225 | 0.169 | 0.426 | 200.4 | 0.961 |

## Lewis-Lim Diagnostics

- selected budgets: `{'b1': 253, 'b0': 3}`
- note suffix counts: `{'fallback=b1': 246, 'threshold=0.245': 10}`
- This is still a Lewis-Lim-style adaptation over closed-option continuation scoring, not an exact reproduction of every original confidence-CoT instrumentation variant.
