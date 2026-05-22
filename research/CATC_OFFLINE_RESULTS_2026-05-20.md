# CATC Offline Results

Date: 2026-05-20

Status: implemented and locally replayed.

Code:

- `eco_thinker/analysis/catc.py`
- `eco_thinker/scripts/run_catc_offline.py`
- `tests/test_catc.py`

Outputs:

- `research/local_validation/catc_2026-05-20/mixed_main/`
- `research/local_validation/catc_2026-05-20/holdout/`
- `research/local_validation/catc_2026-05-20/extended_fixed2/`
- `research/local_validation/catc_2026-05-20/mixed_main_fixed3/`
- `research/local_validation/catc_2026-05-20/mixed_main_k64_eps002/`
- `research/local_validation/catc_2026-05-20/holdout_k64_eps002/`
- `research/local_validation/catc_2026-05-20/extended_k64_eps002/`
- `research/local_validation/catc_2026-05-20/broad_*/`

## 1. What Was Implemented

Implemented Certified Adaptive Target Calibration (CATC), an offline replay version of the proposed PAC-SASC idea:

- candidate policies are treated as target-side compute-policy arms;
- target calibration examples are sampled sequentially;
- CATC tracks policy utilities and confidence certificates;
- supported certificates:
  - Hoeffding policy-value bound;
  - empirical Bernstein policy-value bound;
  - paired-gap empirical Bernstein bound;
- output includes selected policy, used labels, stop reason, residual certified regret bound, true selected regret, and empirical certificate coverage.

The first implementation focuses on fixed-policy replay:

```text
fixed2 = {always_b0, always_b1}
fixed3 = {always_b0, always_b1, always_b2}
```

## 2. Verification

Commands executed:

```powershell
python -m pytest tests/test_catc.py -q
python -m pytest tests/test_catc.py tests/test_pac_delta.py tests/test_tacit_features.py tests/test_tacit_active.py tests/test_objective_improvements.py -q
```

Observed results:

```text
7 passed in 0.05s
28 passed in 0.08s
```

The initial TDD red test failed as expected before implementation:

```text
ModuleNotFoundError: No module named 'eco_thinker.analysis.catc'
```

## 3. Data Range Diagnostic

Command:

```powershell
@'
from pathlib import Path
from eco_thinker.analysis.tacit_features import load_jsonl
from eco_thinker.scripts.run_catc_offline import build_policy_rows_from_predictions
for name, path in [
    ('mixed', Path('research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl')),
    ('holdout', Path('research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl')),
    ('extended', Path('research/local_validation/2026-04-29_best_route_bo1/extended_s2_t4_t6_t7_t11_t12/source_target_predictions.jsonl')),
]:
    rows = build_policy_rows_from_predictions(load_jsonl(path), policy_pool='fixed2')
    values = [v for row in rows for v in row['utility_by_policy'].values()]
    gaps = [row['utility_by_policy']['always_b1'] - row['utility_by_policy']['always_b0'] for row in rows]
    envs = sorted({row['environment'] for row in rows})
    print(name, 'rows', len(rows), 'envs', len(envs), 'utility_min', round(min(values), 6), 'utility_max', round(max(values), 6), 'utility_width', round(max(values)-min(values), 6), 'gap_min', round(min(gaps), 6), 'gap_max', round(max(gaps), 6))
'@ | python -
```

Observed diagnostic:

| Protocol | Rows | Envs | Utility Width | Gap Min | Gap Max |
|---|---:|---:|---:|---:|---:|
| mixed | 896 | 5 | 1.787 | -0.096 | 0.990 |
| holdout | 640 | 3 | 1.248 | -0.096 | 0.990 |
| extended | 1152 | 5 | 1.248 | -1.073 | 0.990 |

Conclusion: `range_width=2.0` is a reasonable conservative default for the main replay. The absence of early stopping is not simply due to an absurdly loose range assumption.

## 4. Main Replay, k_max=16

Command pattern:

```powershell
python -m eco_thinker.scripts.run_catc_offline <source_target_predictions.jsonl> --output-dir <output_dir> --policy-pool fixed2 --k-min 2 --k-max 16 --seeds 0,1,2,3,4 --confidence-modes hoeffding,empirical_bernstein,paired_eb
```

### Mixed Main, fixed2

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | -0.071669 | 0.080101 | 16.000 | 0.880 | 0.000 | 5.994032 | 1.000 |
| hoeffding | -0.071669 | 0.080101 | 16.000 | 0.880 | 0.000 | 1.872410 | 1.000 |
| paired_eb | -0.071669 | 0.080101 | 16.000 | 0.880 | 0.000 | 5.762944 | 1.000 |

### Holdout, fixed2

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | -0.078375 | 0.108063 | 16.000 | 0.867 | 0.000 | 5.986110 | 1.000 |
| hoeffding | -0.078375 | 0.108063 | 16.000 | 0.867 | 0.000 | 1.874041 | 1.000 |
| paired_eb | -0.078375 | 0.108063 | 16.000 | 0.867 | 0.000 | 5.813834 | 1.000 |

### Extended, fixed2

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | 0.020644 | 0.121544 | 16.000 | 0.920 | 0.000 | 6.004680 | 1.000 |
| hoeffding | 0.020644 | 0.121544 | 16.000 | 0.920 | 0.000 | 1.803685 | 1.000 |
| paired_eb | 0.020644 | 0.121544 | 16.000 | 0.920 | 0.000 | 5.840594 | 1.000 |

### Mixed Main, fixed3

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | -0.071669 | 0.080101 | 16.000 | 0.880 | 0.000 | 6.383671 | 1.000 |
| hoeffding | -0.071669 | 0.080101 | 16.000 | 0.880 | 0.000 | 1.923866 | 1.000 |
| paired_eb | -0.071669 | 0.080101 | 16.000 | 0.880 | 0.000 | 6.630297 | 1.000 |

## 5. Sensitivity Replay, k_max=64, epsilon=0.02

Command pattern:

```powershell
python -m eco_thinker.scripts.run_catc_offline <source_target_predictions.jsonl> --output-dir <output_dir> --policy-pool fixed2 --k-min 2 --k-max 64 --epsilon 0.02 --range-width <observed_safe_width> --seeds 0,1,2,3,4 --confidence-modes hoeffding,empirical_bernstein,paired_eb
```

### Mixed Main, range_width=1.8

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | -0.063576 | 0.071675 | 64.000 | 1.000 | 0.000 | 1.667754 | 1.000 |
| hoeffding | -0.063576 | 0.071675 | 64.000 | 1.000 | 0.000 | 0.873108 | 1.000 |
| paired_eb | -0.063576 | 0.071675 | 64.000 | 1.000 | 0.000 | 1.533758 | 1.000 |

### Holdout, range_width=1.25

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | -0.075533 | 0.097332 | 64.000 | 1.000 | 0.000 | 1.189946 | 1.000 |
| hoeffding | -0.075533 | 0.097332 | 64.000 | 1.000 | 0.000 | 0.577783 | 1.000 |
| paired_eb | -0.075533 | 0.097332 | 64.000 | 1.000 | 0.000 | 1.097988 | 1.000 |

### Extended, range_width=1.25

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| empirical_bernstein | 0.019688 | 0.115578 | 64.000 | 1.000 | 0.000 | 1.156953 | 1.000 |
| hoeffding | 0.019688 | 0.115578 | 64.000 | 1.000 | 0.000 | 0.498965 | 1.000 |
| paired_eb | 0.019688 | 0.115578 | 64.000 | 1.000 | 0.000 | 1.070342 | 1.000 |

## 6. Broad Benchmark Sanity Check

Command:

```powershell
$base = 'research\local_validation\2026-04-29_best_route_bo1\broad_latest_models_plus_gemma\cases'; Get-ChildItem $base -Recurse -Filter source_target_predictions.jsonl | ForEach-Object { $task = $_.Directory.Name; $model = $_.Directory.Parent.Name; $out = "research/local_validation/catc_2026-05-20/broad_${model}_${task}"; python -m eco_thinker.scripts.run_catc_offline $_.FullName --output-dir $out --policy-pool fixed2 --k-min 2 --k-max 16 --seeds 0,1,2 --confidence-modes hoeffding,paired_eb }
```

Observed aggregate over 15 local broad cases:

| Mode | Utility | Regret | Used k | Sign Acc | Stop Rate | Cert Bound | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| hoeffding | 0.013520 | 0.133637 | 16.000 | 0.911111 | 0.000 | 1.807755 | 1.000 |
| paired_eb | 0.013520 | 0.133637 | 16.000 | 0.911111 | 0.000 | 5.859802 | 1.000 |

## 7. Objective Evaluation

Positive:

- The algorithmic scaffold is now real and test-covered.
- CATC exactly formalizes SASC as target-side policy identification.
- The residual certificate is empirically covering: coverage is `1.0` in all replay summaries.
- At `k_max=64`, point decisions become more reliable: sign accuracy reaches `1.0` on mixed, holdout, and extended fixed2.

Negative:

- With finite-sample distributional bounds, CATC does not stop early in any current replay.
- Certified regret bounds are conservative and often too wide to be paper-main evidence.
- Empirical Bernstein and paired EB are wider than Hoeffding here because the linear `R log/t` term dominates at small `t`.
- Fixed3 increases the union/pair burden and makes certificates wider without changing utility in this artifact.

## 8. Go / No-Go

Current decision:

```text
Do not promote CATC as the main empirical method yet.
```

Best current paper positioning:

```text
SASC remains the empirical main method.
CATC/PAC-SASC becomes a formal theory and appendix contribution:
it provides finite-sample coverage and explains why aggressive point SASC works but is not certified at small k.
```

The paper should not claim that CATC achieves low-label certified early stopping on the current artifacts.

## 9. Next Improvement Path

To make CATC main-paper strong, the next technical step should be a tighter certificate, not more proxy engineering:

1. Add finite-population or without-replacement bounds for offline target batches.
2. Add paired Hoeffding or empirical-Bernstein variants with explicit gap-range width rather than `2 * utility_range_width`.
3. Add a hybrid rule:
   - point SASC for deployment utility;
   - CATC residual certificate for risk reporting.
4. Evaluate larger `k_max` sweeps and report the label budget needed for non-vacuous certification.
5. If still conservative, keep CATC as theorem-backed appendix and avoid overclaiming.

## 10. Remote Status

- Remote server was not started.
- No GPU job was launched.
- All results above are local offline replays over existing artifacts.
