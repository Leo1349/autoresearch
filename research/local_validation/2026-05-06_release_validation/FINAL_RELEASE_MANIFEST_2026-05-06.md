# Final Release Manifest 2026-05-06

This manifest records the final claim-set decision, validation commands, paper
build, R106 artifact hashes, and git split plan for the current release pass.

## Claim Set

- Main T12 evidence: R099 only.
  - Artifact root: `research/benchmark_runs/2026-04-27_105325_extended_bench/`.
  - Paper-grade claim: Qwen3-8B / StrategyQA at n=256 is the third independent
    `b1`-capture environment.
  - Main numbers: Always-B0 utility/accuracy `-0.086 / 0.020`; Always-B1
    `0.224 / 0.426`; `Delta u = +0.310`; tiny calibration at `k=8` reaches
    utility `0.224` with std `0.006`.
- R104 is current-code reproducibility evidence only.
  - Artifact root:
    `research/remote_runs/2026-05-03_round14_full_remote_experiment/`.
  - It validates the current remote stack/path and does not replace R099.
- R106 is appendix-only baseline-boundary evidence.
  - Artifact root:
    `research/remote_runs/2026-05-05_answer_confidence_lewis_lim/`.
  - It is now summarized in `paper/sections/A_appendix.tex` as an appendix-only
    answer-confidence Lewis-Lim check and is not used in the main table.

Claim-freeze document:
`research/FINAL_CLAIM_SET_2026-05-06.md`.

## Environment Validation

Requested full environment:

```powershell
conda env create -n eco-thinker-release-20260506 -f environment.yml
```

Result: blocked by conda channel/network errors while downloading NVIDIA CUDA
packages from `conda.anaconda.org`. A retry with `CONDA_SSL_VERIFY=false` hit
the same SSL EOF class. A mirror-channel retry could not complete because the
available Chinese Anaconda mirrors do not expose the `nvidia` cloud channel for
Windows. Logs:

- `conda_env_create.log`
- `conda_env_create_retry_ssl_off.log`
- `conda_env_create_retry_mirror_channels.log`
- `conda_env_create_retry_mirror_yml.log`

Fresh fallback validation environment:

- Env name: `eco-thinker-release-pip-20260506`
- Env path: `C:\Users\Administrator\.conda\envs\eco-thinker-release-pip-20260506`
- Python: `3.10.20`
- Torch: `2.11.0+cpu`
- CUDA available: `False`
- Dependency install log: `pip_install_requirements_direct_fallback.log`
- Full package snapshot: `pip_freeze_fallback.txt`

Key packages:

- `numpy==1.26.4`
- `scipy==1.11.4`
- `pandas==2.2.2`
- `PyYAML==6.0.2`
- `transformers==4.41.2`
- `datasets==2.19.2`
- `accelerate==0.30.1`
- `lm_eval==0.4.3`
- `torch==2.11.0`
- `pytest==8.2.2`

## Validation Results

| Check | Command / Tool | Result | Log |
| --- | --- | --- | --- |
| Python syntax | `python -m compileall -q eco_thinker` | PASS, exit 0 | `compileall_fallback.log` |
| Stack check | `python -m eco_thinker.scripts.check_stack` | FAIL, exit 1 | `check_stack_fallback.log` |
| Smoke imports | import core modules and new R105/R106 scripts | PASS, exit 0 | `smoke_imports_fallback.log` |
| Paper build with MiKTeX | `pdflatex` from system MiKTeX | FAIL, exit `-1073741515` before log output | `paper_build_step_1_pdflatex.log` |
| Paper build with Tectonic | external `tectonic.exe main.tex --keep-logs --keep-intermediates` | PASS, exit 0 | `paper_build_tectonic.log` |

`check_stack` failed for two environmental reasons, not for Python syntax:

- `third_party/lm-eval` checkout is absent in this checkout.
- The fallback environment uses CPU torch, so CUDA is unavailable locally.

The installed `lm_eval` package is importable in the fallback environment. GPU
paper pilots should still use the remote CUDA 11.8 stack or a successfully
created `environment.yml` environment.

## Paper Build Artifact

Paper build path:

```powershell
E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep\tools\tectonic\tectonic.exe main.tex --keep-logs --keep-intermediates
```

Executed from `paper/`. The current `paper/main.pdf` was written at
2026-05-06 16:52 local time.

Known warnings:

- Underfull/overfull box warnings.
- Float placement changes from `[h]` to `[ht]`.
- Tectonic reports invalid UTF-8 bytes in bundled `algorithm.sty` and
  `algorithmic.sty`, replacing them with U+FFFD.
- No final fatal TeX error was reported; PDF was produced.

Selected SHA256:

```text
73C35C09BF26F1B6493773F4862BFBE7578365BE9C5F8C906DEE2532EAA1036B  paper/main.pdf
B8CC875007E0595ABB8A90DBF179299CF3C871615B173FD5455B5E6F7F1F6EB8  paper/sections/A_appendix.tex
8AB71549EA48BEF62B4733BBE9E6CC1C7656B9F8C4DC68DA4226CC82167A69DB  research/FINAL_CLAIM_SET_2026-05-06.md
B650D970EA9C1A0673F4FF7A092534090C4B4CB381C2A4FD9D98D85102216863  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enrich_summary.json
79C71EEEB5E55C629973997000881E7510ECB5423F6E26E83F408AFD7671FC32  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/analysis_enriched/qwen3_8b/strategyqa/source_target_summary.json
```

The same selected hash list is recorded in `selected_sha256.txt`.

## R106 Artifact Hashes

Remote enriched raw hashes:

```text
a06fe94fa1c7f66d49f8b43b395cb3582dcd52f54d188f0816a439d300837a23  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enriched_raw/direct.answer_confidence.jsonl
71d67a6d4cf29d90b579ce4ad3b48509629dbd0d43976614275ea478fd178930  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enriched_raw/short.answer_confidence.jsonl
b489d10e4e1891a049c7a7dca3369dd8ea6ef82da3cb6b523a42afb9f8f14f01  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enriched_raw/structured.answer_confidence.jsonl
b650d970ea9c1a0673f4ff7a092534090c4b4cb381c2a4fd9d98d85102216863  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enrich_summary.json
```

Remote labels and analysis hashes:

```text
7e7698aa3de8994ce4d7f26b6b5ad032f45c40493950dfdd7a10bd8022e8ffb2  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/labels_enriched/qwen3_8b/strategyqa/direct.labels.jsonl
cbb2554a271c72803573abe665fb612adca249133e522921e0b92d64d1738e7e  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/labels_enriched/qwen3_8b/strategyqa/direct.labels.summary.json
ad00ecbca171baa234349f4c3c435876bba604094406fb9f27604b32d5e3f2a0  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/labels_enriched/qwen3_8b/strategyqa/short.labels.jsonl
916ed0f4d774bfa02a6bc95f4878f4480affb5e3ae3c120ce622dd3ac45e9472  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/labels_enriched/qwen3_8b/strategyqa/short.labels.summary.json
7bde2a443e34f08fcfe9747d57f16233c40c84bb946e7fd2017c1fa88c10e48b  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/labels_enriched/qwen3_8b/strategyqa/structured.labels.jsonl
7d914486aa153d931cbc2137c440eff5ee2bd5a6eac3c40aa2c7b2173cdca28c  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/labels_enriched/qwen3_8b/strategyqa/structured.labels.summary.json
5147e1a9615cee0cd497e5da4cc2848f96eafdd0fe7b4f3fa4f6339617f5d815  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/analysis_enriched/qwen3_8b/strategyqa/source_target_predictions.jsonl
c98901fa8a68da2cf2560811d315f4b8512c2dfdd7cb574b4ccf829ffceb0c87  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/analysis_enriched/qwen3_8b/strategyqa/source_target_report.md
79c71eeeb5e55c629973997000881e7510ecb5423f6e26e83f408afd7671fc32  research/remote_runs/2026-05-05_answer_confidence_lewis_lim/analysis_enriched/qwen3_8b/strategyqa/source_target_summary.json
```

## Git Split Plan

Generated split lists:

- Research code / paper / experiment artifacts:
  `git_release_research_paths.txt`
- Repository governance / README / skills / templates / tools:
  `git_repo_governance_paths.txt`
- Other / manual decision:
  `git_other_paths.txt` if present
- Human-readable plan:
  `GIT_SPLIT_PLAN.md`

No files were reverted or committed during this release pass. The intended
commit separation is:

1. Research code, paper tex/PDF, experiment artifacts, release validation, and
   final claim set.
2. README, skills, templates, tools, and other repository-governance changes.

## Final Status

The claim set is frozen, R106 is appendix-only, Python syntax and smoke imports
pass in a fresh Python 3.10 fallback environment, and the paper builds with
Tectonic. The only unresolved validation gap is full local CUDA `environment.yml`
creation/check-stack readiness on this Windows machine; the failure is caused
by channel/network availability for NVIDIA packages plus the absent
`third_party/lm-eval` checkout, and should be rechecked on the known remote
CUDA 11.8 environment before packaging a public artifact release.
