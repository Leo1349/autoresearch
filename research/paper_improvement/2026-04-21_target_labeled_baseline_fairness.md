# 2026-04-21 Target-Labeled Fairness Baseline for Broad Benchmark

## Goal

Address the broad-benchmark fairness gap identified in the paper review notes:

- `Ours: Tiny Calibration` uses `k=8` target labels.
- Existing external baselines are mostly fixed-budget, source-only transfer, or prompt-side heuristics.
- We therefore add a same-budget target-labeled comparator that uses the exact same `k=8` calibration split, but selects among a larger fixed budget menu `{b0, b1, b2}`.

Method name used in code and rebuilt tables:

- `Target-Only Best Fixed Budget`

This baseline:

- uses the same held-out evaluation split as `Ours: Tiny Calibration`
- uses the same `k=8` target calibration examples and seeds `0..9`
- selects the single best fixed budget from `{always_b0, always_b1, always_b2}` by calibration utility, tie-breaking by lower regret

## Code Change

Updated:

- `eco_thinker/scripts/build_extended_main_table.py`

New behavior:

- adds `--include-target-labeled-baselines`
- keeps old behavior unchanged by default
- when enabled, emits `Target-Only Best Fixed Budget` into the rebuilt broad-benchmark main table

## Commands

### 1. Static check

```bash
python -m py_compile eco_thinker/scripts/build_extended_main_table.py
```

### 2. Rebuild broad benchmark table with the fair baseline

```bash
python -m eco_thinker.scripts.build_extended_main_table \
  --manifest research/benchmark_runs/2026-04-07_latest_models_plus_gemma/benchmark_manifest.json \
  --output-dir research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness \
  --k-shot 8 \
  --seeds 0,1,2,3,4,5,6,7,8,9 \
  --include-target-labeled-baselines
```

## Artifacts

- `research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness/extended_main_table.md`
- `research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness/extended_main_table.csv`
- `research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness/extended_main_table.json`
- `research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness/extended_appendix_table.md`

## Macro Summary

Macro-averaged over the 15 dataset-model cases:

| Method | Utility | Regret | Fallback-Safe | Capture-Rate |
| --- | ---: | ---: | ---: | ---: |
| Direct | -0.1182 | 0.2582 | 1.0000 | 0.0000 |
| Short-CoT | -0.0058 | 0.1458 | 0.0000 | 1.0000 |
| High-Compute | -0.2932 | 0.4332 | 0.0000 | 1.0000 |
| Difficulty Router | -0.1033 | 0.2433 | 0.6970 | 0.3095 |
| Confidence / Early-stop | -0.0770 | 0.2170 | 0.4250 | 0.5563 |
| Unified Value Transfer | -0.1043 | 0.2443 | 0.9562 | 0.0575 |
| Target-Only Best Fixed Budget | -0.0053 | 0.1495 | 0.2667 | 0.7333 |
| Ours: Tiny Calibration | -0.0035 | 0.1477 | 0.2867 | 0.7133 |

## Case-Level Comparison Against Ours

Across the 15 cases:

- `12/15` cases are numerically identical between `Target-Only Best Fixed Budget` and `Ours: Tiny Calibration`
- `3/15` cases differ

The differing cases are:

| Case | Fair baseline delta vs Ours | What changed |
| --- | --- | --- |
| `bbh4::qwen3_8b` | utility `-0.0348`, regret `+0.0348` | the 3-budget selector chooses `b2` on 1 seed; `pool2` stays on `b1` for all 10 seeds |
| `commonsenseqa::phi4_mini` | utility `-0.0230`, regret `+0.0230` | the 3-budget selector chooses `b2` on 1 seed; `pool2` stays in `{b0,b1}` |
| `strategyqa::phi4_mini` | utility `+0.0308`, regret `-0.0308` | the 3-budget selector chooses `b2` on 3 seeds; `pool2` cannot access that option |

Seed-level budget-selection counts on the 3 differing cases:

| Case | `pool2` | `full {b0,b1,b2}` |
| --- | --- | --- |
| `bbh4::qwen3_8b` | `b1 x10` | `b1 x9`, `b2 x1` |
| `commonsenseqa::phi4_mini` | `b0 x7`, `b1 x3` | `b0 x6`, `b1 x3`, `b2 x1` |
| `strategyqa::phi4_mini` | `b1 x7`, `b0 x3` | `b1 x6`, `b2 x3`, `b0 x1` |

## Findings

1. The fairness gap is materially reduced.
   A same-budget target-labeled comparator is now present, and it is strong enough to matter.

2. The fair baseline does not overturn the current result.
   `Ours: Tiny Calibration` remains slightly better on macro utility (`-0.0035` vs `-0.0053`) and macro regret (`0.1477` vs `0.1495`).

3. The current broad benchmark still does not support a universal-winner story.
   `Short-CoT` still has the best macro regret, and winner identity still flips across cases.

4. The new result strengthens the minimality argument more than the superiority argument.
   In `12/15` cases, allowing the same `k=8` target labels but enlarging the fixed budget menu from `{b0,b1}` to `{b0,b1,b2}` changes nothing.
   The remaining `3/15` cases come entirely from occasional `b2` selections.

## Paper-Level Interpretation

The broad benchmark can now support the following stronger but still defensible claim:

- `Tiny Calibration` is not merely beating zero-shot or prompt-side baselines.
- A same-budget target-labeled fixed-budget selector is nearly tied with it, and slightly worse on average.
- Therefore the broad benchmark supports `pool2` as a credible minimal repair, not just an easy win over weaker comparison classes.

What the broad benchmark still does **not** support:

- `Ours` is the overall winner under all metrics
- `Ours` decisively beats all same-budget target-labeled competitors
- `pool2` is always better than a richer budget menu

## Recommended Next Step

If this result is integrated into the paper, the cleanest move is:

1. add `Target-Only Best Fixed Budget` to the broad-benchmark discussion as the same-budget fairness comparator
2. state explicitly that the new comparator is nearly tied with `Ours`, with only 3 differing cases
3. use this to defend the `minimal repair` framing, not to escalate to a stronger `state-of-the-art method` claim
