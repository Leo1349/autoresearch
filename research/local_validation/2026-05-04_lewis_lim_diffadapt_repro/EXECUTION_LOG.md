# 2026-05-04 Lewis-Lim / DiffAdapt / Repro Execution Log

This log records commands, code changes, operations, and experiment results for the
2026-05-04 release-gap pass. Credentials are intentionally omitted.

## Scope

- Reproduce a Lewis-Lim 2025 confidence-gated CoT baseline within the current
  source-target router protocol.
- Run a DiffAdapt-style hidden-state probe if the remote GPU can be used.
- Clarify BEST-Route-BO1 boundaries and Round14 positioning.
- Run pre-release reproducibility checks.
- Shut down the remote after remote experiments.

## External Method Sources Checked

- Lewis-Lim et al. 2025, "Can Confidence Estimates Decide When Chain-of-Thought
  Is Necessary for LLMs?", arXiv/OpenReview.
  - Key implementation boundary: direct answer first; if direct confidence is
    below a threshold, re-run with CoT.
  - Methods include perplexity, P(True), margin, and verbalised confidence.
- Liu et al. 2025/2026, "DiffAdapt: Difficulty-Adaptive Reasoning for
  Token-Efficient LLM Inference", arXiv.
  - Key implementation boundary: a small probe classifies the model final hidden
    state to select Easy/Normal/Hard inference strategies.
- Ding et al. 2025, "BEST-Route: Adaptive LLM Routing with Test-Time Optimal
  Compute", arXiv/GitHub.
  - Key implementation boundary: official BEST-Route selects model and
    best-of-n sample count using per-response reward traces.

## Initial Local Inspection

Command:

```powershell
git status --short
```

Result:

- Repository is dirty with many pre-existing modified/untracked files.
- This run will not revert unrelated changes.

Command:

```powershell
Get-ChildItem -Recurse -File | Sort-Object LastWriteTime -Descending | Select-Object -First 40 FullName,LastWriteTime,Length
```

Result:

- Latest local artifacts are the Round14 full remote experiment files under
  `research/remote_runs/2026-05-03_round14_full_remote_experiment/`.
- `research/EXPERIMENT_TRACKER.md` is also among the most recently modified
  files and needs release-state cleanup.

Command:

```powershell
rg -n "R099|R104|Round14|Round 14|Lewis|DiffAdapt|BEST-Route|BO1|REPRODUCIBILITY|pending|TODO" research eco_thinker AGENTS.md README.md -S
```

Result:

- Existing router and table code include `Confidence / Early-stop` and
  `BEST-Route-BO1`.
- Existing artifacts include b0/b1/b2 `log_prob` in raw JSONL rows, but not a
  direct `confidence` or answer-probability field.

## Remote Preflight

Command:

```powershell
ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "hostname && pwd && nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv,noheader"
```

Result:

- Remote host is reachable.
- Non-interactive SSH key auth is not configured: `Permission denied
  (publickey,password)`.
- Subsequent password-based remote commands must be run without recording or
  echoing credentials; command records will use redacted placeholders.

## Code Changes

Files changed or added:

- `eco_thinker/policies/stub.py`
  - Added `LewisLimConfidenceCoTRouter`.
  - Uses B0 mean generated-token `log_prob` as the available direct-answer
    confidence/perplexity proxy.
  - Source-tunes one threshold: `b0_log_prob >= threshold -> b0`, otherwise
    `b1`.
- `eco_thinker/policies/__init__.py`
  - Exported `LewisLimConfidenceCoTRouter`.
- `eco_thinker/scripts/run_source_target_router.py`
  - Added policy key `lewis_lim_confidence_cot_b0_b1`.
  - Evaluation now calls `route_example()` when a policy needs full
    `RouterExample` fields such as `log_prob_by_budget`.
- `eco_thinker/scripts/build_extended_main_table.py`
  - Added display row `Lewis-Lim Confidence-CoT`.
- `eco_thinker/scripts/run_hidden_state_probe.py`
  - Added a DiffAdapt-style runner that loads existing raw prompts, runs
    `HFCausalLMAdapter.prefill()`, trains a source-only dual-ridge hidden-state
    probe for `delta_u(b1)-delta_u(b0)`, and evaluates B0/B1 routing on target.

Command:

```powershell
D:\python\python.exe -m py_compile eco_thinker\policies\stub.py eco_thinker\policies\__init__.py eco_thinker\scripts\run_source_target_router.py eco_thinker\scripts\build_extended_main_table.py eco_thinker\scripts\run_hidden_state_probe.py
```

Result:

- Passed.

## Lewis-Lim Round14 Full64 Check

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_router research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\labels\qwen3_8b\strategyqa\direct.labels.jsonl research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\labels\qwen3_8b\strategyqa\short.labels.jsonl research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\labels\qwen3_8b\strategyqa\structured.labels.jsonl --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short --target-environments BENCH::strategyqa::qwen3_8b::structured --allowed-execution-modes benchmark --output-dir research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\lewis_lim_round14_full64
```

Result:

- Train examples: 128.
- Target examples: 64.
- New policy: `lewis_lim_confidence_cot_b0_b1`.
- Source-tuned threshold: `b0_log_prob >= -0.713 -> b0`, otherwise `b1`.
- Target selections: 64/64 B0, 0/64 B1.
- Target metrics:
  - mean utility: `-0.1060`
  - mean regret: `0.4467`
  - mean accuracy: `0.0000`
  - mean cost: `106.0`
- Interpretation: the available mean log-prob proxy does not separate
  structured StrategyQA cases needing CoT under this source-target shift.

## Lewis-Lim Broad 15-Case Run

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_manifest --manifest research\local_validation\2026-04-29_best_route_bo1\broad_latest_models_plus_gemma\benchmark_manifest.json --output-root research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\broad_with_lewis_lim --allowed-execution-modes benchmark
```

Result:

- Completed all 15 dataset/model cases.
- Updated manifest:
  `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/broad_with_lewis_lim/benchmark_manifest.json`.

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.build_extended_main_table --manifest research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\broad_with_lewis_lim\benchmark_manifest.json --output-dir research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\broad_with_lewis_lim\tables_target_labeled_fairness --include-target-labeled-baselines
```

Result:

- Wrote:
  `research/local_validation/2026-05-04_lewis_lim_diffadapt_repro/broad_with_lewis_lim/tables_target_labeled_fairness/extended_main_table.md`.
- Lewis-Lim broad total selections: 576 B1, 384 B0.
- Lewis-Lim broad macro metrics across 15 cells:
  - utility: `-0.0562`
  - regret: `0.1961`
  - accuracy: `0.1333`
  - cost: `189.49`
  - B0 rate: `0.400`
  - B1 rate: `0.600`
- Main macro utility/regret comparison from the rebuilt table:
  - Direct: `-0.1183 / 0.2582`
  - Short-CoT: `-0.0058 / 0.1458`
  - High-Compute: `-0.2932 / 0.4333`
  - BEST-Route-BO1: `-0.0951 / 0.2351`
  - Lewis-Lim Confidence-CoT: `-0.0561 / 0.1961`
  - Difficulty Router: `-0.1033 / 0.2432`
  - Confidence / Early-stop: `-0.0769 / 0.2170`
  - Unified Value Transfer: `-0.1043 / 0.2442`
  - Target-Only Best Fixed Budget: `-0.0051 / 0.1496`
  - Ours: Tiny Calibration: `-0.0033 / 0.1477`

Interpretation:

- The Lewis-Lim-style log-prob gate is a meaningful stronger baseline than the
  prior source-only confidence/early-stop proxy on this table.
- It still trails always Short-CoT and target-side tiny calibration.
- This is consistent with Lewis-Lim's reported instability of individual
  confidence measures and with this paper's existing log-prob failure analysis.

## DiffAdapt-Style Hidden Probe Status

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_hidden_state_probe --help
```

Result:

- CLI imports and prints help successfully.

Prepared remote command, not executed because non-interactive SSH password-safe
execution is unavailable in this local shell:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
HF_HOME=/root/autodl-tmp/hf_cache \
HF_HUB_CACHE=/root/autodl-tmp/hf_cache \
HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache \
HF_ENDPOINT=https://hf-mirror.com \
/root/miniconda3/bin/python -m eco_thinker.scripts.run_hidden_state_probe \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/labels/qwen3_8b/strategyqa/direct.labels.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/labels/qwen3_8b/strategyqa/short.labels.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/labels/qwen3_8b/strategyqa/structured.labels.jsonl \
  --model Qwen/Qwen3-8B \
  --device cuda:0 \
  --torch-dtype float16 \
  --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short \
  --target-environments BENCH::strategyqa::qwen3_8b::structured \
  --allowed-execution-modes benchmark \
  --batch-size 2 \
  --ridge-alpha 10.0 \
  --output-dir research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64
```

Boundary:

- This is a DiffAdapt-style hidden-state probe, not official DiffAdapt.
- It uses final-layer last-prompt-token hidden states from `prefill()` and a
  source-only ridge probe over `delta_u(b1)-delta_u(b0)`.
- It does not implement DiffAdapt's full Easy/Normal/Hard strategy set,
  reasoning-trace entropy analysis, layer search, or generation-time dynamic
  control.

## Release Reproducibility Checks

Command:

```powershell
D:\python\python.exe -m compileall -q eco_thinker
```

Result: passed.

Command:

```powershell
D:\python\python.exe -c "import eco_thinker.records, eco_thinker.selection, eco_thinker.parsers.numeric, eco_thinker.policies.structure_aware, eco_thinker.policies.stub; print('smoke imports ok')"
```

Result: `smoke imports ok`.

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.check_stack
```

Result:

- Failed in current local `D:\python` because `yaml`/PyYAML is missing.
- This confirms the existing `REPRODUCIBILITY_NOTES.md` warning that final
  release validation needs a fresh `environment.yml` environment.

Command:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Working directory: `paper/`.

Result:

- Passed.
- `paper/main.pdf`: 38 pages, 664100 bytes.
- No undefined reference/citation warnings were found in `paper/main.log`.

Command:

```powershell
D:\python\python.exe -m pip freeze | Set-Content -Encoding UTF8 research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\local_pip_freeze_D_python.txt
D:\python\python.exe -c "import sys, os, importlib.util; print('executable='+sys.executable); print('version='+sys.version.replace(chr(10),' ')); print('cwd='+os.getcwd()); print('torch_spec='+str(importlib.util.find_spec('torch')));" | Set-Content -Encoding UTF8 research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\local_python_status.txt
```

Result:

- Python executable: `D:\python\python.exe`.
- Python version: `3.9.6`.
- `torch_spec=None`; local machine is not a GPU validation target.
- `local_pip_freeze_D_python.txt` contains 371 lines.

## Artifact Hashes

Command:

```powershell
D:\python\python.exe -c "import pathlib,hashlib; paths=[...]; ..."
```

Result:

- `broad_with_lewis_lim/benchmark_manifest.json`: 25591 bytes,
  `79e59f3c8ac3c4948cd3dd013af595973e7bf9343412874f5b54f419e86de0f7`
- `broad_with_lewis_lim/tables_target_labeled_fairness/extended_main_table.json`:
  30320 bytes,
  `a94a4376a207f10b4540d1273dad52705dacb694ef650ab24ef67e43281d8fbd`
- `lewis_lim_round14_full64/source_target_summary.json`: 16545 bytes,
  `bc212286b1d69756477b7de8463f11e68e79ff39d1e2e59462989cb90d01b4fd`
- `research/remote_runs/2026-05-03_round14_full_remote_experiment/ROUND14_ANALYSIS.md`:
  1881 bytes,
  `13130106e2502427a481788815af2c236641f691c12e8d1eb322d27a2d5b775e`

## Final Remote Status

Command:

```powershell
ssh -o BatchMode=yes -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "true"
```

Result:

- Remote host is reachable but non-interactive authentication is unavailable:
  `Permission denied (publickey,password)`.
- No new remote experiment was launched from this shell in this run.
- Shutdown was therefore not sent from this shell. To finish the remote-side
  DiffAdapt probe, configure key-based SSH or run the prepared command inside an
  authenticated remote session, then shut down with `shutdown -h now` and verify
  with two SSH probes.

## Remote Continuation After User Reopened Server

The user reopened the remote and provided SSH credentials again. Password-based
automation used a temporary `SSH_ASKPASS` helper in the system temp directory;
the helper was deleted after every command. No credential was written to the
repository or experiment logs.

Preflight command shape:

```powershell
ssh -p 35435 root@connect.cqa1.seetacloud.com "cd /root/autodl-tmp/Auto-claude-code-research-in-sleep && hostname && pwd && nvidia-smi ... && python stack check"
```

Result:

- Host: `autodl-container-de4e40b80a-91f69644`
- Remote repo: `/root/autodl-tmp/Auto-claude-code-research-in-sleep`
- GPU: `NVIDIA GeForce RTX 4090`, 24564 MiB, initially 1 MiB used.
- Python: `3.10.8`
- `torch=2.10.0+cu128`
- `cuda=True`
- `transformers=5.3.0`
- `numpy=1.24.1`

Code sync command shape:

```powershell
scp -P 35435 eco_thinker\policies\stub.py eco_thinker\policies\__init__.py eco_thinker\scripts\run_source_target_router.py eco_thinker\scripts\build_extended_main_table.py eco_thinker\scripts\run_hidden_state_probe.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/_codex_sync_tmp/
ssh -p 35435 root@connect.cqa1.seetacloud.com "cp _codex_sync_tmp/... eco_thinker/... && python -m py_compile ..."
```

Result:

- Synced the five modified/new code files.
- Remote `py_compile` passed for the synced files.

Remote DiffAdapt-style probe command:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
OUT=research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64
HF_HOME=/root/autodl-tmp/hf_cache \
HF_HUB_CACHE=/root/autodl-tmp/hf_cache \
HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache \
HF_ENDPOINT=https://hf-mirror.com \
/root/miniconda3/bin/python -m eco_thinker.scripts.run_hidden_state_probe \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/labels/qwen3_8b/strategyqa/direct.labels.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/labels/qwen3_8b/strategyqa/short.labels.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/labels/qwen3_8b/strategyqa/structured.labels.jsonl \
  --model Qwen/Qwen3-8B \
  --device cuda:0 \
  --torch-dtype float16 \
  --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short \
  --target-environments BENCH::strategyqa::qwen3_8b::structured \
  --allowed-execution-modes benchmark \
  --batch-size 1 \
  --ridge-alpha 10.0 \
  --output-dir "$OUT"
```

Result:

- Status: `DONE`
- Runtime: about 60 seconds wall-clock.
- Source examples: 128.
- Target examples: 64.
- Threshold: `-0.086175`.
- Target summary:
  - utility: `0.0052`
  - regret: `0.3355`
  - accuracy: `0.1563`
  - cost: `151.0`
  - oracle match: `0.3594`
  - best-enabled accuracy: `0.4844`
  - B1 rate: `0.4688`
- Selection breakdown:
  - selected budgets: 34 B0, 30 B1.
  - target best-enabled budgets: 41 B0, 23 B1.
  - selected vs best-enabled:
    - B0/B0: 21
    - B0/B1: 13
    - B1/B0: 20
    - B1/B1: 10

Interpretation:

- The hidden-state probe improves over the Lewis-Lim Round14 log-prob gate,
  which selected B0 for all 64 target cases and had utility `-0.1060`.
- It remains below always Short-CoT (`0.157 / 0.183`) and tiny calibration
  (`0.170 / 0.182`) on the same Round14 target.
- This supports the current boundary: a source-only hidden-state probe gives a
  useful signal, but the current minimal DiffAdapt-style approximation is not a
  replacement for target-side calibration.

Pull command shape:

```powershell
scp -r -P 35435 root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64 research\remote_runs\2026-05-04_diffadapt_probe\
```

Pulled artifacts:

- `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_summary.json`
- `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_predictions.jsonl`
- `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_features.npz`
- `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_report.md`
- `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/hidden_state_probe_remote.log`
- `research/remote_runs/2026-05-04_diffadapt_probe/qwen3_strategyqa_full64/status.json`

Remote shutdown:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
rm -rf _codex_sync_tmp
shutdown -h now
```

Result:

- Remote cleanup completed at `2026-05-04T23:50:23+08:00`.
- Shutdown command was sent successfully.

Post-shutdown probes:

```powershell
ssh -o BatchMode=yes -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "true"
```

Results:

- Probe 1 after 20 seconds: `Connection reset`.
- Probe 2 after another 30 seconds: `Connection reset`.
- Remote shutdown confirmed.
