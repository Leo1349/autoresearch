# TACIT Execution Results

Date: 2026-05-19

Scope: execution report for `research/TACIT_EXECUTION_PLAN_2026-05-19.md`.

## 1. Executive Result

Status: **TACIT-negative for current artifacts**.

The local implementation and offline analysis were completed. The result does **not** support promoting TACIT into the paper as a new main method yet. The current artifacts support useful fingerprint extraction and active-anchor simulation, but the proposed TACIT pipeline does not clear the predefined go/no-go criteria:

- fingerprint target-type prediction does not outperform simpler signals;
- active anchor selectors do not beat random-k SASC on the main utility/regret metrics;
- risk-controlled routing reduces some over-escalation modes but loses too much capture recall and utility;
- therefore remote validation and paper integration are not justified in this pass.

This is a useful negative execution result: the idea is not ready as a main contribution without stronger unlabeled fingerprints or more target environments.

## 2. Completed Work

### Code Added

- `eco_thinker/analysis/tacit_features.py`
  - JSONL loading.
  - artifact inventory.
  - fixed-policy prediction rows -> label-like budget traces.
  - example-level fingerprint extraction.
  - environment-level fingerprint aggregation.
  - CSV/JSON/Markdown writers.
- `eco_thinker/analysis/tacit_active.py`
  - leave-one-environment target-type prediction.
  - nearest-centroid fingerprint predictor.
  - random and active anchor selectors.
  - anchor-policy simulation.
  - lower-confidence-bound risk-controlled routing.
- `eco_thinker/scripts/run_tacit_offline.py`
  - CLI for `inventory`, `fingerprints`, `predict-target-type`, `active-anchors`, `risk-control`, `all`, and `--preset main`.

### Tests Added

- `tests/test_tacit_features.py`
- `tests/test_tacit_active.py`

The tests cover:

- budget-trace completeness checks;
- artifact inventory;
- prediction-row reconstruction into budget traces;
- example and environment fingerprints;
- leave-one-environment evaluation;
- active anchor selection;
- conservative routing decisions.

### Local Outputs Generated

- `research/local_validation/tacit_2026-05-19/tacit_summary.md`
- `research/local_validation/tacit_2026-05-19/mixed_main/artifact_inventory.md`
- `research/local_validation/tacit_2026-05-19/mixed_main/example_fingerprints.jsonl`
- `research/local_validation/tacit_2026-05-19/mixed_main/environment_fingerprints.csv`
- `research/local_validation/tacit_2026-05-19/mixed_main/target_type_prediction.md`
- `research/local_validation/tacit_2026-05-19/mixed_main/active_anchor_report.md`
- `research/local_validation/tacit_2026-05-19/mixed_main/risk_control_report.md`
- `research/local_validation/tacit_2026-05-19/holdout/artifact_inventory.md`
- `research/local_validation/tacit_2026-05-19/holdout/example_fingerprints.jsonl`
- `research/local_validation/tacit_2026-05-19/holdout/environment_fingerprints.csv`
- `research/local_validation/tacit_2026-05-19/holdout/target_type_prediction.md`
- `research/local_validation/tacit_2026-05-19/holdout/active_anchor_report.md`
- `research/local_validation/tacit_2026-05-19/holdout/risk_control_report.md`

## 3. Main Results

### Artifact Coverage

Mixed main protocol now has complete reconstructed traces for five target environments:

| Environment | Rows | Coverage |
|---|---:|---:|
| T1 | 128 | 1.000 |
| T2 | 128 | 1.000 |
| T4 | 256 | 1.000 |
| T5 | 128 | 1.000 |
| T6 | 256 | 1.000 |

The key fix was reconstructing budget traces from fixed-policy rows in `source_target_predictions.jsonl`, because the initial label glob only covered T1/T2/T5.

### Fingerprint Target-Type Prediction

Mixed main:

| Predictor | Cases | Accuracy |
|---|---:|---:|
| fingerprint_nearest_centroid | 5 | 0.000 |
| scalar_accuracy_floor | 5 | 0.800 |
| scalar_delta_u_sign | 5 | 1.000 |
| scalar_oracle_b0_rate | 5 | 0.800 |

Holdout:

| Predictor | Cases | Accuracy |
|---|---:|---:|
| fingerprint_nearest_centroid | 3 | 0.000 |
| scalar_accuracy_floor | 3 | 0.667 |
| scalar_delta_u_sign | 3 | 1.000 |
| scalar_oracle_b0_rate | 3 | 0.667 |

Interpretation:

- The current nearest-centroid fingerprint is not viable.
- The single-positive-target setting makes leave-one-target prediction especially harsh: when T4 is held out, there is no positive target left for supervised centroid prediction.
- The `scalar_delta_u_sign` row is an oracle/label-derived sanity check, not a deployable unlabeled proxy.

### Active Anchor Simulation

Mixed main:

- random-k remains strongest on average utility/regret.
- margin-boundary selection is safer on over-escalation but sacrifices capture recall and utility.

Holdout:

- random-k again has better utility/regret than the active selectors.
- deterministic selectors often become too conservative or overfit the wrong side of the small target mixture.

Interpretation:

- The current active selectors are not yet better than random calibration.
- The best current scientific conclusion remains the previous one: small target calibration is useful, but the proposed active-anchor mechanism needs stronger unlabeled structure to outperform random sampling.

### Risk-Controlled Routing

Risk-controlled routing lowers some over-escalation cases but often defaults to `b0`, which causes under-escalation on T4-like capture targets. In the current artifacts this tradeoff is not favorable enough for a main-method claim.

## 4. Go / No-Go Decision

| Criterion | Result | Decision |
|---|---|---|
| C1 fingerprint signal | Failed | no method promotion |
| C2 active label efficiency | Failed | no remote validation |
| C3 fallback safety | Mixed, utility-negative | no paper integration |
| C4 narrative clarity | Conceptually strong, empirically unsupported | future work only |

Final decision: **do not run remote validation and do not integrate TACIT as the paper's main method in this pass**.

## 5. What This Means For The Paper

The previous paper positioning should remain:

> diagnostic empirical study + minimal target calibration remedy.

TACIT should not replace SASC yet. If mentioned, it should be described as a future direction:

> richer target-structure inference may improve label efficiency, but our first offline TACIT simulation did not outperform random tiny calibration on the current artifacts.

The negative result also strengthens the paper's existing limitation: true label-efficient or label-free target-structure inference remains unresolved.

## 6. Recommended Next Research Step

The TACIT idea should only be revisited after one of these is available:

1. raw answer-transition traces, not only utility curves;
2. more positive `b1_capture` target environments, so leave-one target prediction has support on both sides;
3. stronger unlabeled trace features, such as answer clusters, semantic equivalence, contradiction markers, or hidden-state shift features;
4. a designed active-label experiment where selected anchors are chosen from unlabeled features rather than offline utility gaps.

## 7. Commands Run

```powershell
python -m pytest tests/test_tacit_features.py tests/test_tacit_active.py -q
python -m py_compile eco_thinker\analysis\tacit_features.py eco_thinker\analysis\tacit_active.py eco_thinker\scripts\run_tacit_offline.py
python -m eco_thinker.scripts.run_tacit_offline --preset main --output-dir research\local_validation\tacit_2026-05-19
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\tacit_summary.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\mixed_main\artifact_inventory.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\mixed_main\target_type_prediction.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\mixed_main\active_anchor_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\holdout\active_anchor_report.md
Get-Content -Encoding UTF8 research\local_validation\tacit_2026-05-19\holdout\risk_control_report.md
```
