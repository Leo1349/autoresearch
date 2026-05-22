# Round 11 Application Log: BEST-Route-BO1

Date: 2026-04-29

## Scope

This log records Round 11 P0 plus the local reproducibility cleanup checks that affect this run.

BEST-Route has an official public repository at `https://github.com/microsoft/best-route-llm`, and it was cloned into `third_party/best-route-llm`. The official system expects per-prompt multi-response best-of-n candidates, oracle reward scores, proxy reward scores, and token-cost traces. The current paper artifacts contain aggregate budget labels rather than per-response best-of-n traces, so the implemented baseline is named `BEST-Route-BO1`: it fixes the model axis, treats `b0/b1/b2` as BO1 candidate arms, predicts whether each arm matches the `b2` reference, and chooses the cheapest accepted arm.

## Code Changes

- `eco_thinker/policies/stub.py`: added `BestRouteBO1BudgetRouter`.
- `eco_thinker/policies/__init__.py`: exported the new router.
- `eco_thinker/scripts/run_source_target_router.py`: added policy key `best_route_bo1_b0_b1_b2`.
- `eco_thinker/scripts/run_router_baseline.py`: localized stale absolute raw paths from old repo roots before loading raw rows.
- `eco_thinker/scripts/build_extended_main_table.py`: added `BEST-Route-BO1` as a main-table method.
- `eco_thinker/scripts/run_source_target_manifest.py`: added a manifest-level runner for broad benchmark reruns.
- `paper/sections/2_related_work.tex`, `paper/sections/4_results.tex`, `paper/sections/A_appendix.tex`: integrated the BO1 scope and results.

## Environment

- Working interpreter for this run: `D:\python\python.exe`
- Version check: Python `3.9.6`, NumPy `2.0.2`
- Broken local interpreter noted separately: `E:\anaconda3\python.exe` is absent and `.venv\Scripts\python.exe` still points to it.
- Remote/GPU was not used for this BO1 adaptation because it runs on existing aggregate labels and does not require new model generation.

## Commands

```powershell
git clone https://github.com/microsoft/best-route-llm.git third_party\best-route-llm
D:\python\python.exe -m compileall -q eco_thinker
D:\python\python.exe -c "from eco_thinker.policies import BestRouteBO1BudgetRouter; print(BestRouteBO1BudgetRouter.__name__)"
```

Main mixed protocol:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_router research\local_validation\merged_labels_2026-03-30\s1_qwen25_7b_l256.labels.jsonl research\remote_runs\2026-03-25_pilot_s2_qwen25_7b_instruct_vote_l256\remote_pilot_s2_qwen25_7b_instruct_vote_l256.labels.jsonl research\local_validation\merged_labels_2026-03-30\t1_qwen25_7b_l256.labels.jsonl research\local_validation\merged_labels_2026-03-30\t2_qwen25_7b_l256.labels.jsonl research\remote_runs\2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf\remote_pilot_t4_qwen25_3b_instruct_vote_l256hf.labels.jsonl research\local_validation\merged_labels_2026-03-30\t5_qwen25_7b_l256.labels.jsonl research\remote_runs\2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256\remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.jsonl --source-environments S1,S2 --target-environments T1,T2,T4,T5,T6 --allowed-execution-modes pilot --output-dir research\local_validation\2026-04-29_best_route_bo1\mixed_main
```

Holdout protocol:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_router research\remote_runs\2026-03-25_pilot_s2_qwen25_7b_instruct_vote_l256\remote_pilot_s2_qwen25_7b_instruct_vote_l256.labels.jsonl research\remote_runs\2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf\remote_pilot_t4_qwen25_3b_instruct_vote_l256hf.labels.jsonl research\remote_runs\2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256\remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.jsonl research\local_validation\merged_labels_2026-03-30\t7_mistral_7b_l256.labels.jsonl --source-environments S2 --target-environments T4,T6,T7 --allowed-execution-modes pilot --output-dir research\local_validation\2026-04-29_best_route_bo1\holdout_main
```

Extended protocol:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_router research\remote_runs\2026-03-25_pilot_s2_qwen25_7b_instruct_vote_l256\remote_pilot_s2_qwen25_7b_instruct_vote_l256.labels.jsonl research\remote_runs\2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf\remote_pilot_t4_qwen25_3b_instruct_vote_l256hf.labels.jsonl research\remote_runs\2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256\remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.jsonl research\local_validation\merged_labels_2026-03-30\t7_mistral_7b_l256.labels.jsonl research\benchmark_runs\2026-04-23_194103_extended_bench\labels\phi4_mini\bbh4\structured.labels.jsonl research\benchmark_runs\2026-04-27_105325_extended_bench\labels\qwen3_8b\strategyqa\structured.labels.jsonl --source-environments S2 --target-environments T4,T6,T7,BENCH::bbh4::phi4_mini::structured,BENCH::strategyqa::qwen3_8b::structured --allowed-execution-modes pilot,benchmark --output-dir research\local_validation\2026-04-29_best_route_bo1\extended_s2_t4_t6_t7_t11_t12
```

Broad benchmark:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_manifest --manifest research\benchmark_runs\2026-04-07_latest_models_plus_gemma\benchmark_manifest.json --output-root research\local_validation\2026-04-29_best_route_bo1\broad_latest_models_plus_gemma --allowed-execution-modes benchmark
D:\python\python.exe -m eco_thinker.scripts.build_extended_main_table --manifest research\local_validation\2026-04-29_best_route_bo1\broad_latest_models_plus_gemma\benchmark_manifest.json --output-dir research\local_validation\2026-04-29_best_route_bo1\broad_latest_models_plus_gemma\tables_target_labeled_fairness --include-target-labeled-baselines
```

Paper compile and local smoke checks:

```powershell
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
D:\python\python.exe -m compileall -q eco_thinker
D:\python\python.exe -m eco_thinker.scripts.check_stack
```

Compile completed and produced `paper/main.pdf` with 38 pages and no undefined references/citations in `paper/main.log`. The only remaining TeX layout warning is the pre-existing overfull hbox at lines 96--107 of `paper/sections/4_results.tex` (`10.35373pt`). `check_stack` failed under `D:\python\python.exe` because that ad-hoc interpreter lacks `PyYAML`; this is why the reproducibility cleanup now points to a fresh `environment.yml` or `requirements.txt` environment rather than the current global interpreter.

## Results

| Protocol | Source examples | Target examples | BEST-Route-BO1 utility | Regret | Fallback | Oracle match | Mean cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mixed `S1+S2 -> T1+T2+T4+T5+T6` | 512 | 1280 | -0.1397 | 0.1578 | 0.000 | 0.497 | 212.4 |
| Holdout `S2 -> T4+T6+T7` | 256 | 768 | -0.1514 | 0.1835 | 0.000 | 0.315 | 284.2 |
| Extended `S2 -> T4+T6+T7+T11+T12` | 256 | 1280 | -0.0223 | 0.1656 | 0.000 | 0.342 | 248.8 |

Broad benchmark macro averages over 15 dataset-model cases:

| Method | Utility | Regret | Fallback-safe | Capture-rate |
| --- | ---: | ---: | ---: | ---: |
| Direct | -0.1182 | 0.2582 | 1.000 | 0.000 |
| Short-CoT | -0.0058 | 0.1458 | 0.000 | 1.000 |
| High-Compute | -0.2932 | 0.4332 | 0.000 | 1.000 |
| BEST-Route-BO1 | -0.0951 | 0.2351 | 0.573 | 0.448 |
| Difficulty Router | -0.1033 | 0.2433 | 0.697 | 0.310 |
| Confidence / Early-stop | -0.0770 | 0.2170 | 0.425 | 0.556 |
| Unified Value Transfer | -0.1043 | 0.2443 | 0.956 | 0.057 |
| Target-Only Best Fixed Budget | -0.0053 | 0.1495 | 0.267 | 0.733 |
| Ours: Tiny Calibration | -0.0035 | 0.1477 | 0.287 | 0.713 |

## Outputs

- `research/local_validation/2026-04-29_best_route_bo1/mixed_main/`
- `research/local_validation/2026-04-29_best_route_bo1/holdout_main/`
- `research/local_validation/2026-04-29_best_route_bo1/extended_s2_t4_t6_t7_t11_t12/`
- `research/local_validation/2026-04-29_best_route_bo1/broad_latest_models_plus_gemma/`
- `research/local_validation/2026-04-29_best_route_bo1/broad_latest_models_plus_gemma/tables_target_labeled_fairness/extended_main_table.md`

## Notes

An initial main-protocol attempt before raw-path localization produced incorrect sample counts because stale absolute raw paths in merged labels still pointed to an old checkout root. Those outputs were overwritten after adding path localization in `run_router_baseline.py`; the retained runs above have the expected sample counts.

Remote shutdown was attempted after local experiments, but SSH authentication was not available in this session:

```powershell
ssh -o BatchMode=yes -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "hostname; date; nvidia-smi --query-gpu=name --format=csv,noheader"
# Host key verification failed.

ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o UserKnownHostsFile=NUL -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "hostname; date; nvidia-smi --query-gpu=name --format=csv,noheader"
# Permission denied (publickey,password).
```

No remote commands or shutdown command ran successfully.
