# Release Manifest 2026-05-04

This manifest records the exact artifacts checked during the 2026-05-04
baseline/reproducibility pass.

## Environment

- Local interpreter used for analysis checks: `D:\python\python.exe`
- Python version: `3.9.6`
- Local torch availability: `None`
- Full local package snapshot:
  `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/local_pip_freeze_D_python.txt`
- Local status:
  `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/local_python_status.txt`

Release note: final artifact validation should still be repeated inside a fresh
`environment.yml` environment because `D:\python` is not the pinned release
environment and lacks PyYAML/torch.

## New Baseline Artifacts

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/broad_with_lewis_lim/benchmark_manifest.json` | 25591 | `79e59f3c8ac3c4948cd3dd013af595973e7bf9343412874f5b54f419e86de0f7` |
| `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/broad_with_lewis_lim/tables_target_labeled_fairness/extended_main_table.json` | 30320 | `a94a4376a207f10b4540d1273dad52705dacb694ef650ab24ef67e43281d8fbd` |
| `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/lewis_lim_round14_full64/source_target_summary.json` | 16545 | `bc212286b1d69756477b7de8463f11e68e79ff39d1e2e59462989cb90d01b4fd` |
| `research/remote_runs/2026-05-03_round14_full_remote_experiment/ROUND14_ANALYSIS.md` | 1881 | `13130106e2502427a481788815af2c236641f691c12e8d1eb322d27a2d5b775e` |

## DiffAdapt-Style Probe Artifacts

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_summary.json` | 1648 | `ea6f1f0396697fca26792edd7824d4b0c49af86d5189c4f97eeff4b754312763` |
| `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_predictions.jsonl` | 38362 | `1b73adf8608154ba5976a47f83eb38133b9437fc038bab2e10faebf47699cd01` |
| `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_features.npz` | 1863513 | `2a3ea5f1b58a0eb8ce1b6b3a5b89b003aea81c80fe9f6d987b84ee86aaac7584` |
| `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_report.md` | 738 | `ce25c1336bd498317a5be36d1c43fff1d973f09d6846912fddc05833125e51d3` |
| `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/status.json` | 66 | `66ee8779a2292f5b7193f424ffa7a1fcd8800288e632e3f634cac2ee02309bf8` |

## Paper Build

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| `paper/main.pdf` | 664100 | `f447c5ec4dcada4552c5b0539230f5235bf9efdd8958fb8c6d3fbc44cfaaa4f5` |

Build command sequence from `paper/`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Result: passed; no undefined reference/citation warnings found in
`paper/main.log`.

## Paper Figures Referenced By Current TeX

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_source_composition.pdf` | 34820 | `a6abdc09aad475bcd3ff20e40e52ba338e3a46dc66d0a526626b403275242a40` |
| `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_target_taxonomy.pdf` | 33204 | `4d54cf6667fc24dada73e5364dc06ca14bd0806eb5e64dde1192d89d675678b0` |
| `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_mixture_penalty.pdf` | 34781 | `6b9a9fc02c367f01b3561c5086513bc24c7606deb22413c197e18d047dcb1754` |
| `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_kshot_calibration_sweep.pdf` | 39784 | `1b2fd86f696894510970b433c03f3ed09c6713480460ea53210afc39aea65175` |
| `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_selection_behavior.pdf` | 38016 | `a240e24a5f3fa5c1c61c61a746dbd59b4be78a495324e887f4a4300f1d263cc4` |
| `figures/paper_structure_aware_sequential_v2_2026-04-13/fig_logprob_scatter.pdf` | 42159 | `6bc2e311b8ab5896d73c5c455cff2cbddb58bf668da960d9f67da0e9534b98d8` |

## Primary Evidence Boundary

- R099 remains the main paper-grade T12 evidence.
- R104/Round14 is a current-code stack/path reproduction and should not replace
  R099's n=256 result.
- Lewis-Lim is reproduced as a confidence-gated CoT baseline using the current
  artifact's available B0 mean log-prob proxy. Exact P(True), margin, or
  answer-probability variants require new raw generation fields.
- DiffAdapt is implemented and run as a source-only hidden-state probe, not as
  an official DiffAdapt reproduction.

## Remote Closure

- Remote DiffAdapt-style probe completed at `2026-05-04T23:48:12+08:00`.
- `shutdown -h now` was sent after artifact pull and remote temp cleanup.
- Two post-shutdown SSH probes returned `Connection reset`; shutdown confirmed.
