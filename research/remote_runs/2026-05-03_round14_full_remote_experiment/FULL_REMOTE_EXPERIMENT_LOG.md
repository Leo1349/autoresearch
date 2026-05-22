# Round 14 Full Remote Experiment Log

Date: 2026-05-03

## Scope

- Continue the full experiment after the remote machine was restarted.
- Run remote preflight before launching generation.
- Record commands, logs, artifact paths, metrics, and shutdown status.
- Do not record SSH credentials in this file.

## Planned Flow

1. Confirm SSH access and remote GPU availability.
2. Inspect remote code/tooling and sync the current `eco_thinker` code if needed.
3. Launch a full benchmark-style experiment, not a one-example smoke.
4. Build labels/tables or run the appropriate post-processing.
5. Pull artifacts back to this local run directory.
6. Shut down the remote and verify SSH is no longer reachable.

## Remote Preflight

### 2026-05-03 17:46 +08:00 - SSH/GPU/tooling check

Command:

```bash
ssh -p 35435 root@connect.cqa1.seetacloud.com '<preflight: date, hostname, whoami, nvidia-smi, df, conda, python, code-dir, tools inventory>'
```

Exit code: `0`

Key output:

```text
REMOTE_TIME=2026-05-03 17:46:38 +0800
HOSTNAME=autodl-container-de4e40b80a-91f69644
WHOAMI=root
GPU=NVIDIA GeForce RTX 4090, 24564 MiB total, 1 MiB used, 0% util
DISK=/root 23G free; /root/autodl-tmp 27G free
CONDA=conda 22.11.1
PYTHON=Python 3.10.8
CODE_DIR=present
REMOTE_GIT=no-git
REMOTE_TOOLS includes tools/run_remote_benchmark_suite.py, tools/run_remote_pilot_bundle.py, tools/monitor_remote_run.py
```

Interpretation: the remote machine is back online, the GPU is idle, and the historical remote orchestration tools are present on the remote checkout.

### 2026-05-03 17:47 +08:00 - Tooling and stack inspection

Commands:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
/root/miniconda3/bin/python tools/run_remote_benchmark_suite.py --help
find tools -maxdepth 1 -type f -name '*benchmark*' -o -name '*remote*' | sort
/root/miniconda3/bin/python -m eco_thinker.scripts.check_stack
find /root/autodl-tmp/hf_cache -maxdepth 3 -type d -name 'models--*' | sort | head -80
```

Results:

- `check_stack` exited `0` and reported `cuda_available: True`.
- The cached Hugging Face model inventory includes `models--Qwen--Qwen3-8B`.
- `tools/run_remote_benchmark_suite.py` is a local orchestrator that imports `paramiko`; running it directly on the remote exits with `ModuleNotFoundError: No module named 'paramiko'`. For this SSH-driven continuation, the remote experiment will call the lower-level `eco_thinker.scripts.run_budget_suite` directly.

### 2026-05-03 17:47 +08:00 - Code sync

Commands:

```powershell
tar --exclude='*/__pycache__' --exclude='*.pyc' -czf research\remote_runs\2026-05-03_round14_full_remote_experiment\round14_code_sync.tar.gz eco_thinker environment.yml requirements.txt AGENTS.md
Get-FileHash research\remote_runs\2026-05-03_round14_full_remote_experiment\round14_code_sync.tar.gz -Algorithm SHA256
scp -P 35435 research\remote_runs\2026-05-03_round14_full_remote_experiment\round14_code_sync.tar.gz root@connect.cqa1.seetacloud.com:/root/autodl-tmp/round14_full_remote_experiment/round14_code_sync.tar.gz
```

Remote commands:

```bash
cd /root/autodl-tmp/round14_full_remote_experiment
sha256sum round14_code_sync.tar.gz
tar -xzf round14_code_sync.tar.gz -C /root/autodl-tmp/Auto-claude-code-research-in-sleep
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
/root/miniconda3/bin/python -m compileall -q eco_thinker
/root/miniconda3/bin/python -m eco_thinker.scripts.check_stack
```

Exit code: `0`

Archive:

```text
round14_code_sync.tar.gz
size: 110097 bytes
sha256: 81798b90aa5d261f850baedd4d7a6f33068fcc81a9e91a8af48f1ac73786a167
```

Key output:

```text
ROUND14_SYNC_AND_STACK_OK
```

Interpretation: current local experiment code is synced to the remote without touching the remote-only `tools/` directory, syntax compilation passes, and the CUDA stack remains available.

## Experiment Choice

This round will run a full benchmark case rather than the previous one-example smoke:

- Model: `Qwen/Qwen3-8B`
- Dataset: `StrategyQA`
- Prompt environments: direct, short-CoT, structured-CoT
- Limit: `64` examples per prompt environment
- Budget tiers per example: `b0`, `b1`, `b2`
- Post-processing: build labels for each prompt environment, then run source-target routing with direct+short as source and structured as target.

Rationale: this is the complete broad-benchmark case protocol for one cached model/dataset pair. It avoids uncontrolled multi-model downloads while still exercising full generation, label building, and router evaluation.

## Launch

### 2026-05-03 17:48 +08:00 - Start full benchmark case

Remote script:

```text
research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64/run_qwen3_strategyqa_full64.sh
```

Launch command shape:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
nohup bash research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64/run_qwen3_strategyqa_full64.sh >/dev/null 2>&1 &
echo $! > research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64/pid.txt
```

Exit code: `0`

Output:

```text
STARTED_PID=1639
```

The script writes:

- `qwen3_strategyqa_full64.log`
- `status.json`
- `raw/qwen3_8b/strategyqa/{direct,short,structured}.jsonl`
- `labels/qwen3_8b/strategyqa/*.labels.jsonl`
- `analysis/qwen3_8b/strategyqa/source_target_*`
- `analysis/qwen3_8b/strategyqa/target_calibration/*`
- `tables/*`
- `remote_manifest.txt`

### 2026-05-03 17:49 +08:00 - First launch failed before generation

Poll command:

```bash
cat status.json
ps -p "$(cat pid.txt)" -o pid,stat,etime,cmd
nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv,noheader,nounits
tail -80 qwen3_strategyqa_full64.log
```

Result: the first background script exited before any model generation.

Failure causes:

- `write_status` used bare `python`, but the remote shell PATH did not contain `python`; the working interpreter is `/root/miniconda3/bin/python`.
- The JSON spec/manifest here-docs were written with escaped quotes inside a shell single-quoted heredoc, producing invalid JSON.
- The script did not stop immediately on the first Python command failure, so subsequent label/router/calibration/table commands failed because raw outputs did not exist.

Key log excerpts:

```text
run_qwen3_strategyqa_full64.sh: line 18: python: command not found
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes
No input JSONL files matched the provided paths.
No label files found.
run_structure_aware_calibration.py: error: unrecognized arguments: 14 Qwen3 StrategyQA Full64 Calibration
ROUND14_FULL_CASE_FAILED code=127
```

No raw JSONL output was produced, and the GPU returned to idle. This failed launch is retained in the log as an implementation error, not an experiment result.

### 2026-05-03 17:50 +08:00 - Relaunch fixed script

Fixes:

- Use `/root/miniconda3/bin/python` everywhere, including `write_status`.
- Generate `spec.json` and `benchmark_manifest.json` through Python `json.dumps` instead of shell JSON heredocs.
- Enable `set -euo pipefail` so failures stop the pipeline.
- Write to a clean output directory: `qwen3_strategyqa_full64_v2`.

Launch command shape:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
nohup bash research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v2/run_qwen3_strategyqa_full64_v2.sh >/dev/null 2>&1 &
echo $! > research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v2/pid.txt
```

Exit code: `0`

Output:

```text
STARTED_PID=1949
```

### 2026-05-03 17:50 +08:00 - Second launch failed before generation

Poll result:

```text
run_qwen3_strategyqa_full64_v2.sh: line 32: trap: %H:%M:%S: invalid signal specification
run_qwen3_strategyqa_full64_v2.sh: line 32: trap: %z); write_status FAILED $code; fi: invalid signal specification
exit trap: unexpected EOF while looking for matching `)'
```

Cause: the fixed script used a `trap` command with nested `date '+%Y-%m-%d %H:%M:%S %z'` quoting. Bash parsed the spaces in the trap body incorrectly. No model generation started; GPU stayed idle.

### 2026-05-03 17:51 +08:00 - Relaunch v3

Fixes:

- Removed the complex `trap` line.
- Kept `set -euo pipefail`.
- Continued to generate all JSON files via Python.
- Wrote to clean output directory: `qwen3_strategyqa_full64_v3`.

Launch output:

```text
STARTED_PID=2015
```

### 2026-05-03 17:51 +08:00 - Third launch failed before generation

Poll result:

```text
SyntaxError: unexpected character after line continuation character
```

Cause: another nested heredoc/PowerShell/SSH quoting issue corrupted the inline Python status writer before generation started. No raw JSONL output was produced. The next launch uses a local script file uploaded by `scp` instead of constructing the full script inside an SSH command string.

### 2026-05-03 17:52 +08:00 - Relaunch v4 from uploaded local script

Local script:

```text
research/remote_runs/2026-05-03_round14_full_remote_experiment/run_qwen3_strategyqa_full64_v4.sh
```

Upload/launch command shape:

```powershell
scp -P 35435 research\remote_runs\2026-05-03_round14_full_remote_experiment\run_qwen3_strategyqa_full64_v4.sh root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/run_qwen3_strategyqa_full64_v4.sh
```

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
OUT=research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4
chmod +x "$OUT/run_qwen3_strategyqa_full64_v4.sh"
bash -n "$OUT/run_qwen3_strategyqa_full64_v4.sh"
nohup bash "$OUT/run_qwen3_strategyqa_full64_v4.sh" >/dev/null 2>&1 &
echo $! > "$OUT/pid.txt"
```

Exit code: `0`

Output:

```text
STARTED_PID=2119
```

## Monitoring

The repeated polling command shape was:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
OUT=research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4
cat "$OUT/status.json"
ps -eo pid,ppid,stat,etime,pcpu,pmem,cmd | grep -E 'run_qwen3_strategyqa|eco_thinker.scripts.run_budget_suite|run_source_target|build_labels|run_structure_aware|build_extended'
nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv,noheader,nounits
find "$OUT/raw" -maxdepth 5 -type f -name '*.jsonl' -printf '%p ' -exec wc -l {} \;
find "$OUT/labels" -maxdepth 5 -type f -name '*.jsonl' -printf '%p ' -exec wc -l {} \;
tail -100 "$OUT/qwen3_strategyqa_full64_v4.log"
```

Selected polls:

```text
2026-05-03 18:17:11 +0800
status: RUNNING
process: /root/miniconda3/bin/python -m eco_thinker.scripts.run_budget_suite ...
gpu: NVIDIA GeForce RTX 4090, 16751 MiB used, 95% util
raw: direct.jsonl 192 rows; short.jsonl 192 rows

2026-05-03 18:22:25 +0800
status: RUNNING
gpu: NVIDIA GeForce RTX 4090, 16751 MiB used, 91% util
raw: direct.jsonl 192 rows; short.jsonl 192 rows

2026-05-03 18:26:40 +0800
status: RUNNING
gpu: NVIDIA GeForce RTX 4090, 16751 MiB used, 96% util
raw: direct.jsonl 192 rows; short.jsonl 192 rows

2026-05-03 18:31:55 +0800
status: DONE at 2026-05-03T18:27:53+08:00
gpu: NVIDIA GeForce RTX 4090, 1 MiB used, 0% util
raw: direct.jsonl 192 rows; short.jsonl 192 rows; structured.jsonl 192 rows
labels: direct.labels.jsonl 64 rows; short.labels.jsonl 64 rows; structured.labels.jsonl 64 rows
```

Interpretation: v4 ran the full generation and post-processing pipeline successfully. The benchmark started at `2026-05-03 17:52:28 +0800` and finished at `2026-05-03 18:27:53 +0800`, for about `35m25s` wall time.

## Completion Results

Status:

```json
{"state":"DONE","exit_code":0,"time":"2026-05-03T18:27:53+08:00"}
```

Suite summary:

```text
model: Qwen/Qwen3-8B
device: cuda:0
torch_dtype: float16
execution_mode: benchmark
job_count: 3
row_count: 576

strategyqa_direct:     rows=192, examples=64, mean_utility=0.2145, mean_regret=0.3068
strategyqa_short:      rows=192, examples=64, mean_utility=0.0635, mean_regret=0.3296
strategyqa_structured: rows=192, examples=64, mean_utility=-0.0011, mean_regret=0.3418
```

Label summaries:

```text
direct:
  complete budget coverage: 64/64 groups
  utility by budget: b0=0.4686, b1=0.2960, b2=-0.1212
  accuracy by budget: b0=0.5313, b1=0.4531, b2=0.4219
  oracle budget rate: b0=0.9219, b1=0.0313, b2=0.0469

short:
  complete budget coverage: 64/64 groups
  utility by budget: b0=0.2451, b1=0.0397, b2=-0.0943
  accuracy by budget: b0=0.3281, b1=0.2188, b2=0.4688
  oracle budget rate: b0=0.7500, b1=0.0469, b2=0.2031

structured:
  complete budget coverage: 64/64 groups
  utility by budget: b0=-0.1060, b1=0.1575, b2=-0.0548
  accuracy by budget: b0=0.0000, b1=0.3594, b2=0.5313
  oracle budget rate: b0=0.4063, b1=0.3594, b2=0.2344
```

Source-target router protocol:

```text
train_envs: BENCH::strategyqa::qwen3_8b::direct, BENCH::strategyqa::qwen3_8b::short
target_envs: BENCH::strategyqa::qwen3_8b::structured
train_examples: 128
target_examples: 64
```

Top target policies:

```text
always_b1:                         utility=0.157, regret=0.183, accuracy=0.359, cost=201.9, oracle_match=0.359
prompt_style_rule_b0_b1:           utility=0.157, regret=0.183, accuracy=0.359, cost=201.9, oracle_match=0.359
group_robust_delta_threshold_b0_b1: utility=0.025, regret=0.315, accuracy=0.172, cost=146.5, oracle_match=0.453
always_b2:                         utility=-0.055, regret=0.395, accuracy=0.531, cost=586.0, oracle_match=0.234
always_b0:                         utility=-0.106, regret=0.447, accuracy=0.000, cost=106.0, oracle_match=0.406
BEST-Route-BO1:                    utility=-0.106, regret=0.447, accuracy=0.000, cost=106.0, oracle_match=0.406
```

Calibration summary:

```text
Best unified policy: always_b1, utility=0.157, regret=0.183, accuracy=0.359, cost=201.9
Target-wise oracle split: always_b1, utility=0.157, regret=0.183, accuracy=0.359, cost=201.9

k=4:  utility=0.134, regret=0.208, selected always_b1 in 9/10 seeds
k=8:  utility=0.170, regret=0.182, selected always_b1 in 10/10 seeds
k=16: utility=0.173, regret=0.184, selected always_b1 in 10/10 seeds
k=32: utility=0.180, regret=0.181, selected always_b1 in 10/10 seeds
```

Extended main table:

```text
StrategyQA / Qwen3-8B
Direct:                        -0.106 / 0.447 / 1.000 / 0.000
Short-CoT:                      0.157 / 0.183 / 0.000 / 1.000
High-Compute:                  -0.055 / 0.395 / 0.000 / 1.000
BEST-Route-BO1:                -0.106 / 0.447 / 1.000 / 0.000
Difficulty Router:             -0.106 / 0.447 / 1.000 / 0.000
Confidence / Early-stop:       -0.106 / 0.447 / 1.000 / 0.000
Unified Value Transfer:        -0.106 / 0.447 / 1.000 / 0.000
Target-Only Best Fixed Budget:  0.170 / 0.182 / 0.000 / 1.000
Ours: Tiny Calibration:         0.170 / 0.182 / 0.000 / 1.000
```

Interpretation: on this full remote case, Qwen3-8B/StrategyQA/structured is a `b1`-capture target under the utility objective. Direct and most source-learned routers collapse to `b0` and fail under the target shift, while tiny target calibration recovers the `b1` policy by `k=8`.

## Pulled Artifacts

Pull command:

```powershell
scp -P 35435 -r root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/* research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4
```

Local artifact root:

```text
research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4
```

Key files:

```text
qwen3_strategyqa_full64_suite_summary.json
raw/qwen3_8b/strategyqa/direct.jsonl
raw/qwen3_8b/strategyqa/short.jsonl
raw/qwen3_8b/strategyqa/structured.jsonl
labels/qwen3_8b/strategyqa/direct.labels.jsonl
labels/qwen3_8b/strategyqa/short.labels.jsonl
labels/qwen3_8b/strategyqa/structured.labels.jsonl
analysis/qwen3_8b/strategyqa/source_target_report.md
analysis/qwen3_8b/strategyqa/source_target_summary.json
analysis/qwen3_8b/strategyqa/target_calibration/structure_aware_calibration_report.md
analysis/qwen3_8b/strategyqa/target_calibration/structure_aware_calibration_summary.json
tables/extended_main_table.md
tables/extended_appendix_table.md
remote_manifest.txt
pip_freeze.txt
```

Selected artifact hashes from `remote_manifest.txt`:

```text
qwen3_strategyqa_full64_suite_summary.json sha256=61d723ff3de7fdce2b39271c0559d7b7dfd633fa0c8bdbdec37e51271671f038
raw/qwen3_8b/strategyqa/direct.jsonl     sha256=cf6d32d6ca346d0fac08c8b34facfd0f689b1fe959f045a73c2caa02ccd81b9e
raw/qwen3_8b/strategyqa/short.jsonl      sha256=2cb08400b60fda0b87a6229f254c56adabffa8374e442854db7189c4ee98d949
raw/qwen3_8b/strategyqa/structured.jsonl sha256=dcacbed23ff3fd315e9c34793d00f86659114c595f62734770ecc71e4cf99c5d
source_target_summary.json               sha256=f165e5397938c627b025761b8810b6b99fe262a358f3eff97d51f3ced890d074
structure_aware_calibration_summary.json sha256=60a61eb6f14d27d3c9410b043581053533349529313a46614c8fc57d3b12d325
tables/extended_main_table.md            sha256=49e4aa20bc928233a59414c5da06f1f4abd79bb6059eb652778ef4d849a1c0b2
```

## Shutdown

### 2026-05-03 18:33 +08:00 - Shutdown requested

Command:

```bash
ssh -p 35435 root@connect.cqa1.seetacloud.com 'echo SHUTDOWN_REQUEST_START; date; sync; (shutdown -h now || poweroff || halt)'
```

Exit code: `0`

Output:

```text
SHUTDOWN_REQUEST_START
2026-05-03 18:33:33 +0800
```

### Post-shutdown probes

Probe command shape:

```bash
ssh -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com 'echo SSH_STILL_UP; date'
```

Results:

```text
2026-05-03 18:33:55 +0800
PROBE1_EXIT_CODE=255
kex_exchange_identification: read: Connection reset
Connection reset by 198.18.0.75 port 35435

2026-05-03 18:34:37 +0800
PROBE2_EXIT_CODE=255
kex_exchange_identification: read: Connection reset
Connection reset by 198.18.0.75 port 35435
```

Interpretation: shutdown was requested successfully and subsequent SSH authentication did not proceed. The remote is no longer reachable through the provided SSH endpoint.
