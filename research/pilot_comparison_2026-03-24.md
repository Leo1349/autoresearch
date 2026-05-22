# Pilot Comparison 2026-03-24

范围：当前可访问 backbone `Qwen/Qwen2.5-7B-Instruct` 上完成的 4 组小规模 pilot。  
说明：这不是最终论文证据；它的作用是验证链路、预算差异和 shift 是否真实存在。

## Runs

- `S1`: GSM8K direct source
- `S2`: GSM8K short-CoT source
- `T1`: GSM8K structured-CoT prompt shift
- `T2`: MATH-500 direct domain shift

对应目录：
- [2026-03-24_pilot_s1_qwen8](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/remote_runs/2026-03-24_pilot_s1_qwen8)
- [2026-03-24_pilot_s2_qwen8](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/remote_runs/2026-03-24_pilot_s2_qwen8)
- [2026-03-24_pilot_t1_qwen8](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/remote_runs/2026-03-24_pilot_t1_qwen8)
- [2026-03-24_pilot_t2_qwen8](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/remote_runs/2026-03-24_pilot_t2_qwen8)

## Summary Table

| Env | Budget | Acc | Avg Cost | Avg Utility | Avg Regret |
| --- | --- | ---: | ---: | ---: | ---: |
| `S1` | `b0` | 0.000 | 102.750 | -0.103 | 0.243 |
| `S1` | `b1` | 0.125 | 174.750 | -0.050 | 0.190 |
| `S1` | `b2` | 0.375 | 544.000 | -0.169 | 0.309 |
| `S2` | `b0` | 0.125 | 123.500 | 0.001 | 0.421 |
| `S2` | `b1` | 0.500 | 202.375 | 0.298 | 0.125 |
| `S2` | `b2` | 0.625 | 563.500 | 0.062 | 0.361 |
| `T1` | `b0` | 0.125 | 145.500 | -0.021 | 0.226 |
| `T1` | `b1` | 0.250 | 241.500 | 0.009 | 0.197 |
| `T1` | `b2` | 0.125 | 625.500 | -0.500 | 0.706 |
| `T2` | `b0` | 0.250 | 142.625 | 0.107 | 0.000 |
| `T2` | `b1` | 0.250 | 238.625 | 0.011 | 0.096 |
| `T2` | `b2` | 0.125 | 622.625 | -0.498 | 0.605 |

## Most Important Signals

- `S1` already shows nontrivial budget separation.
  `b2` gives the best raw accuracy, but its average utility is worse than `b1` because the extra cost is too large.

- `S2` is currently the cleanest positive signal for routing.
  `b1` has the best average utility, while `b2` reaches the best raw accuracy but overspends.
  This is exactly the kind of pattern a useful router should exploit.

- `T1` shows prompt shift can change the usefulness of extra compute.
  Under structured prompting, `b2` collapses badly: accuracy drops back to `0.125`, utility falls to `-0.500`, and regret rises to `0.706`.
  This is the strongest current evidence that budget value is not stable under prompt shift.

- `T2` shows a domain shift where low budget dominates.
  On this small MATH-500 slice, `b0` is oracle for all 8 examples.
  That is an early sign that compute policies learned on arithmetic-style prompts may overthink on a different domain.

## Oracle Budget Patterns

- `S1`: `b0=5`, `b1=1`, `b2=2`
- `S2`: `b0=4`, `b1=3`, `b2=1`
- `T1`: `b0=6`, `b1=2`, `b2=0`
- `T2`: `b0=8`, `b1=0`, `b2=0`

Interpretation:

- The oracle budget is not fixed across environments.
- `T1` and `T2` both shift oracle mass toward cheaper budgets.
- This supports the paper framing that `value-of-compute` is environment-dependent and may fail under shift.

## Caveats

- All four runs use the accessible Qwen backbone, not the final paper-intended Llama source backbone.
- Sample size is only `8` examples per environment.
- Current `b2` is still a rough approximation of higher compute, not a mature best-of-`N` implementation.
- The `parse accuracy` line in the raw run logs is exact correctness, not pure parser success.

## Immediate Recommendation

The current pilot evidence is already strong enough to justify the next engineering step:

1. freeze these pilot outputs as milestone evidence
2. improve candidate selection / scoring for `b2`
3. implement a first simple router baseline on the generated label files
4. when available, rerun `S1/T1/T2` on the intended paper backbone family
