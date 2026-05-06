# Lewis-Lim Answer-Confidence Remote Run

Date: 2026-05-05

## Scope

This run enriches the Round14 Qwen3-8B StrategyQA full64 raw artifacts with
closed-set answer probability and margin fields, rebuilds labels from the
enriched raw files, and reruns the fixed source-target router protocol.

## Inputs

- Source raw:
  `research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/direct.jsonl`
- Source raw:
  `research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/short.jsonl`
- Target raw:
  `research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/structured.jsonl`
- Model snapshot:
  `/root/autodl-tmp/hf_cache/models--Qwen--Qwen3-8B/snapshots/b968826d9c46dd6066d109eabc6255188de91218`

## Enrichment Coverage

| Raw file | Rows | Scored rows | Missing rows |
| --- | ---: | ---: | ---: |
| `direct.answer_confidence.jsonl` | 192 | 141 | 51 |
| `short.answer_confidence.jsonl` | 192 | 103 | 89 |
| `structured.answer_confidence.jsonl` | 192 | 93 | 99 |

Budget-level answer-probability coverage:

| Raw file | B0 | B1 | B2 |
| --- | ---: | ---: | ---: |
| `direct.answer_confidence.jsonl` | 54/64 | 45/64 | 42/64 |
| `short.answer_confidence.jsonl` | 32/64 | 25/64 | 46/64 |
| `structured.answer_confidence.jsonl` | 2/64 | 37/64 | 54/64 |

Missing rows are primarily cases where the original selected answer key was
empty or outside the closed yes/no option set. Those are treated as missing
confidence instead of assigning a misleading probability to a long parsed text.

## Source-Target Result

Protocol: train on `direct + short`, test on `structured`, execution mode
`benchmark`.

| Policy | Utility | Regret | Accuracy | Cost | Fallback |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lewis-Lim answer-confidence CoT | 0.157453 | 0.183250 | 0.359375 | 201.921875 | 0.968750 |
| Always B0 | -0.106047 | 0.446750 | 0.000000 | 106.046875 | 0.000000 |
| Always B1 | 0.157453 | 0.183250 | 0.359375 | 201.921875 | 0.000000 |
| Always B2 | -0.054797 | 0.395500 | 0.531250 | 586.046875 | 0.000000 |

Lewis-Lim selected B1 for all 64 structured target examples:

- 62/64 via missing B0 answer-probability fallback.
- 2/64 via observed B0 answer-probability below the source-tuned threshold
  `0.223`.

## Interpretation

The answer-probability enrichment changes the Round14 Lewis-Lim baseline from
the older log-prob proxy behavior, which selected B0 for all target examples,
to a conservative confidence-gated CoT behavior that escalates all structured
target examples to B1. On this target it exactly matches Always-B1 and is much
better than the legacy log-prob proxy (`-0.106/0.447` utility/regret), but it
still remains below the Round14 tiny calibration result (`0.170/0.182`).

This is a stronger Lewis-Lim-style baseline than the log-prob proxy, but it is
still an adaptation: it uses closed-set continuation probabilities from the
available raw artifacts rather than the original paper's exact confidence
instrumentation.
