# 2026-04-23 Assessment-Driven Paper Improvement Execution

Date: 2026-04-23
Scope: execute `PAPER_OVERVIEW_2026-04-23.md` and `WORK_ASSESSMENT_2026-04-23.md`.

## Objectives

1. Apply the local paper-writing fixes that do not require new GPU evidence.
2. Check whether existing local broad benchmark artifacts can close the P1 "second b1-capture" gap.
3. Compile the paper locally and record verification results.
4. Prepare the remote T11 command if new paper-grade evidence is still required.

## Files Modified

- `paper/sections/2_related_work.tex`
- `paper/sections/3_problem_setup.tex`
- `paper/sections/4_results.tex`
- `paper/sections/A_appendix.tex`
- `tools/run_remote_benchmark_suite.py`
- `AGENTS.md`

## Paper Changes

### P2: label-free proxy reframing

`paper/sections/4_results.tex` now states that proxy ablations are a structured negative result, not a solved label-free deployment method. Accuracy and `best_enabled_budget_correct` are described as labeled upper bounds. Disagreement and log-probability are explicitly presented as natural label-free candidates that fail for structural reasons.

### P3: related-work taxonomy

`paper/sections/2_related_work.tex` now separates:

- adaptive test-time compute and learned allocation
- difficulty prediction and confidence gates
- query-level routing and cascaded deployment

This addresses the blurred-baseline concern in `WORK_ASSESSMENT_2026-04-23.md`.

### P4: log-probability entropy derivation

`paper/sections/A_appendix.tex` now defines the budget-level entropy
`\mathcal{H}_b(e)=\E_{x\sim e}\bar H_b(x)` and states the proposition under an explicit entropy-gap condition:

`\mathcal{H}_{b_0}(e)-\mathcal{H}_{b_1}(e)>C\varepsilon`.

The proof sketch derives:

`\tilde\Delta_e^{\log}=\mathcal{H}_{b_0}(e)-\mathcal{H}_{b_1}(e)+\E[\bar\xi_{b_1}-\bar\xi_{b_0}]`.

### P5: richer-policy limitation

`paper/sections/3_problem_setup.tex` and `paper/sections/A_appendix.tex` now make the formal source-collapse statement specific to the two-policy pool. The richer-policy discussion is phrased as a diagnostic under additional monotone-loss/class-imbalance assumptions, not as an unconditional theorem.

## Tooling Changes

`tools/run_remote_benchmark_suite.py` was updated so the T11 remote pilot can be launched with the current `AGENTS.md` SSH/key setup:

- `--password` is now optional.
- Paramiko now tries SSH agent/key files when no password is provided.
- Added `--limit-override` for single-task datasets.
- Added `--bbh-limit-override` for BBH-4 per-subtask sample count.

`AGENTS.md` TODO values were reduced:

- `python`: `E:\anaconda3\python.exe`
- `wandb_project`: `not_applicable`
- `wandb_entity`: `not_applicable`

## Commands Run

### Inspect local config and paper sections

```powershell
Get-ChildItem -Force AGENTS.md; Get-Content AGENTS.md -TotalCount 120
$c=Get-Content paper\sections\2_related_work.tex; $c[0..40]
$c=Get-Content paper\sections\4_results.tex; $c[158..200]
$c=Get-Content paper\sections\3_problem_setup.tex; $c[84..98]
$c=Get-Content paper\sections\A_appendix.tex; $c[158..185]; '---'; $c[392..408]
```

Result: relevant P2-P5 paper locations were identified.

### Local broad benchmark P1 feasibility check

```powershell
@'
import json
from pathlib import Path
m=json.loads(Path('research/benchmark_runs/2026-04-07_latest_models_plus_gemma/benchmark_manifest.json').read_text(encoding='utf-8'))
rows=[]
for c in m['cases']:
    path=Path(c['source_target_predictions'])
    bypol={}
    for line in path.read_text(encoding='utf-8').splitlines():
        r=json.loads(line)
        if r['environment'] in c['target_environments'] and r['policy'] in ('always_b0','always_b1'):
            bypol.setdefault(r['policy'], []).append(r)
    b0=bypol['always_b0']; b1=bypol['always_b1']
    n0=len(b0); n1=len(b1)
    u0=sum(r['utility'] for r in b0)/n0; u1=sum(r['utility'] for r in b1)/n1
    a0=sum(r['accuracy'] for r in b0)/n0; a1=sum(r['accuracy'] for r in b1)/n1
    c0=sum(r['cost'] for r in b0)/n0; c1=sum(r['cost'] for r in b1)/n1
    rows.append((u1-u0,a1-a0,a0,n0,c['model_alias'],c['dataset'],c1-c0,u0,u1))
for du,da,a0,n,model,ds,dc,u0,u1 in sorted(rows, reverse=True):
    label='b1-capture' if du>0 else 'b0-fallback'
    print(f'{model:11s} {ds:14s} n={n:2d} alpha0={a0:.3f} d_alpha={da:+.3f} d_cost={dc:.1f} d_u={du:+.3f} {label}')
print('Summary capture count', sum(du>0 for du,*_ in rows), '/', len(rows))
'@ | python -
```

Result summary:

- broad benchmark has `10/15` b1-capture cases.
- strongest local candidates include:
  - `qwen3_8b/bbh4`: `n=64`, `alpha0=0.047`, `Delta u=+0.341`
  - `gemma3_4b/strategyqa`: `n=64`, `alpha0=0.000`, `Delta u=+0.310`
  - `phi4_mini/bbh4`: `n=64`, `alpha0=0.031`, `Delta u=+0.189`
- P1 is not fully closed locally because these are 64-record broad-benchmark target-policy rows, not a 256-example main-protocol-like validation block.

Conclusion: local artifacts support candidate selection, but a remote T11 pilot is still recommended for paper-grade P1 evidence.

### Static code checks

```powershell
python -m py_compile tools\run_remote_benchmark_suite.py eco_thinker\scripts\run_budget_suite.py tools\run_e2b_remote_probe.py
python tools\run_remote_benchmark_suite.py --help | Select-String "password|limit-override|bbh-limit-override|shutdown-after"
```

Result: syntax checks passed. Help output confirms optional password, limit overrides, and `--shutdown-after`.

### Local paper compile

```powershell
$env:PATH='C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64;'+$env:PATH
Push-Location paper
& pdflatex -interaction=nonstopmode -halt-on-error main.tex
& bibtex main
& pdflatex -interaction=nonstopmode -halt-on-error main.tex
& pdflatex -interaction=nonstopmode -halt-on-error main.tex
Pop-Location
```

Result:

- `pdflatex1=0`
- `bibtex=0`
- `pdflatex2=0`
- `pdflatex3=0`
- output: `paper/main.pdf`

### PDF checks

```powershell
rg -n "undefined|Citation.*undefined|Label\(s\) may have changed|Rerun|VERIFY|LaTeX Error|Emergency stop" paper\main.log paper\main.blg paper\main.aux
$env:PATH='C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64;'+$env:PATH
& pdfinfo paper\main.pdf | Select-String '^Pages|^File size|^PDF version'
& pdffonts paper\main.pdf
Get-ChildItem paper\main.pdf | Select-Object FullName,Length,LastWriteTime | Format-List
```

Result:

- no final undefined-reference or undefined-citation warnings found in `main.log`
- pages: `32`
- file size: `749096` bytes
- PDF version: `1.5`
- all listed fonts have `emb=yes`
- residual note: one embedded Type 3 `DejaVuSans` font appears from figure rendering; not a compile blocker, but strict submission checks may prefer regenerating the affected figure later.

### Remote preflight

```powershell
ssh -p 35435 -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@connect.cqa1.seetacloud.com "nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv,noheader"
ssh -p 35435 -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@connect.cqa1.seetacloud.com "test -d /root/autodl-tmp/Auto-claude-code-research-in-sleep && echo code_dir_ok || echo code_dir_missing; python --version; /root/miniconda3/bin/conda --version"
```

Result:

- both attempts returned `banner exchange: Connection to UNKNOWN port -1: Connection refused`
- no remote experiment was launched
- no remote shutdown command was sent because the host was not reachable

## Recommended Remote T11 Command

When port `35435` is reachable, run:

```powershell
python tools\run_remote_benchmark_suite.py `
  --host connect.cqa1.seetacloud.com `
  --port 35435 `
  --user root `
  --models phi4_mini `
  --datasets bbh4 `
  --bbh-limit-override 64 `
  --poll-seconds 60 `
  --shutdown-after
```

This launches Phi-4-mini on BBH-4 with 4 subtasks x 64 examples per prompt style. It is intended to turn the local `phi4_mini/bbh4` broad-benchmark signal (`Delta u=+0.189`, `alpha0=0.031`) into a stronger 256-level paper-grade P1 check. The `--shutdown-after` flag is included so the remote server shuts down after the run finishes.

## Current Assessment

P2-P5 are locally addressed and compiled. P1 is partially supported by broad benchmark evidence but still benefits from the remote T11 pilot because the local broad data are too small and low-accuracy-regime-specific to fully replace a second main-protocol-like b1-capture validation point.

## Remote T11 Launch: 2026-04-23 Evening

### Preflight after user reopened remote

```powershell
ssh -p 35435 -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=15 root@connect.cqa1.seetacloud.com "echo remote_ok; nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv,noheader"
ssh -p 35435 -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=15 root@connect.cqa1.seetacloud.com "test -d /root/autodl-tmp/Auto-claude-code-research-in-sleep && echo code_dir_ok || echo code_dir_missing; /root/miniconda3/bin/python --version; /root/miniconda3/bin/conda --version; screen -ls || true"
```

Result:

- SSH reachable.
- GPU: `0, NVIDIA GeForce RTX 4090, 1 MiB, 24564 MiB`.
- remote code directory exists.
- remote Python: `Python 3.10.8`.
- conda: `22.11.1`.
- no old screen sessions.
- Paramiko key-based login also passed with `paramiko_ok`.

### First launch attempt

```powershell
python tools\run_remote_benchmark_suite.py --host connect.cqa1.seetacloud.com --port 35435 --user root --models phi4_mini --datasets bbh4 --bbh-limit-override 64 --poll-seconds 60 --shutdown-after
```

Result: failed before remote launch while creating the local sync tarball:

`OSError: [Errno 28] No space left on device`

Diagnosis: Python used the default temp drive (`C:`), which had `0` free bytes.

Fix applied:

- `tools/run_remote_benchmark_suite.py` now creates the sync bundle under the repository drive.
- `research/paper_improvement` is excluded from remote sync to avoid uploading large local paper-improvement artifacts.

Validation:

```powershell
python -m py_compile tools\run_remote_benchmark_suite.py
Get-PSDrive -Name C,E | Select-Object Name,Free,Used | Format-Table -AutoSize
```

Result: syntax passed; `E:` had about `89.9 GB` free.

### Second launch attempt: running

Command launched in a local background orchestrator:

```powershell
python tools\run_remote_benchmark_suite.py --host connect.cqa1.seetacloud.com --port 35435 --user root --models phi4_mini --datasets bbh4 --bbh-limit-override 64 --poll-seconds 60 --shutdown-after
```

Local monitor artifacts:

- stdout: `research/paper_improvement/2026-04-23_t11_remote_phi4_bbh4_orchestrator_attempt2.out.log`
- stderr: `research/paper_improvement/2026-04-23_t11_remote_phi4_bbh4_orchestrator_attempt2.err.log`
- pid file: `research/paper_improvement/2026-04-23_t11_remote_phi4_bbh4_orchestrator_attempt2.pid`
- local orchestrator PID at launch: `22928`

Remote run state:

- screen: `1512.bench_2026-04-23_194103_extended_bench_phi4_mini`
- remote output directory: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-23_194103_extended_bench`
- remote log: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-23_194103_extended_bench/logs/phi4_mini.log`
- remote command: `/root/miniconda3/bin/python -m eco_thinker.scripts.run_budget_suite --spec .../phi4_mini.spec.json --model microsoft/Phi-4-mini-instruct --device cuda:0 --torch-dtype float16 --execution-mode benchmark --summary-output .../phi4_mini.suite_summary.json`

Latest observed remote log:

```text
This model config has set a `rope_parameters['original_max_position_embeddings']` field...
`torch_dtype` is deprecated! Use `dtype` instead!
Fetching 2 files: 0%| | 0/2 [00:00<?, ?it/s]
```

Latest observed remote resources:

- `/root/autodl-tmp`: `50G` total, `40G` free.
- HF cache: `1.9G`.
- GPU at observation: `4 MiB / 24564 MiB`, likely still in model download/load stage.

The run includes `--shutdown-after`; the local orchestrator must remain alive until completion for automatic remote shutdown.

### Progress check: inference confirmed

After model download and load:

- remote log shows `Fetching 2 files: 100%` and `Loading weights: 100%`.
- GPU: `8465 MiB / 24564 MiB`, utilization about `47%`.
- first raw result appeared:
  - `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-23_194103_extended_bench/raw/phi4_mini/bbh4/boolean_expressions__direct.jsonl`
  - size at observation: `333433` bytes.

### Remote shutdown fail-safe

Because automatic shutdown is normally executed by the local orchestrator after it observes the remote screen ending, I also installed a remote fail-safe watchdog in case the local monitor process dies unexpectedly:

```powershell
# remote script written to /tmp/t11_shutdown_watch_194103.sh and launched via screen
screen -dmS t11_shutdown_watch_194103 bash /tmp/t11_shutdown_watch_194103.sh
```

Remote watchdog state:

- screen: `2623.t11_shutdown_watch_194103`
- log: `/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-23_194103_extended_bench/shutdown_watch.log`
- behavior: wait until `bench_2026-04-23_194103_extended_bench_phi4_mini` disappears, delay `2700s`, then run `shutdown -h now`.

The normal path remains the local orchestrator with `--shutdown-after`; the watchdog is only a delayed fallback.

### Local progress monitor

Started a local monitor to append status every 10 minutes:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File research\paper_improvement\monitor_t11_remote_2026-04-23.ps1
```

Monitor artifacts:

- script: `research/paper_improvement/monitor_t11_remote_2026-04-23.ps1`
- monitor PID: `16056`
- monitor log: `research/paper_improvement/2026-04-23_t11_remote_monitor.md`
- stdout: `research/paper_improvement/monitor_t11_remote_2026-04-23.out.log`
- stderr: `research/paper_improvement/monitor_t11_remote_2026-04-23.err.log`

First monitor entry confirmed:

- local orchestrator PID `22928` alive.
- remote benchmark screen and shutdown-watch screen both present.
- first raw file listed.

## Remote T11 Final Result

Status: complete.

Completion evidence:

- local orchestrator PID `22928` exited.
- local monitor PID `16056` exited after observing orchestrator completion.
- remote SSH now returns `Connection refused`, consistent with `--shutdown-after` / watchdog shutdown.
- local results were downloaded to `research/benchmark_runs/2026-04-23_194103_extended_bench`.

Artifacts:

- raw results: `research/benchmark_runs/2026-04-23_194103_extended_bench/raw/phi4_mini/bbh4/`
- labels: `research/benchmark_runs/2026-04-23_194103_extended_bench/labels/phi4_mini/bbh4/`
- source-target analysis: `research/benchmark_runs/2026-04-23_194103_extended_bench/analysis/phi4_mini/bbh4/source_target_report.md`
- calibration report: `research/benchmark_runs/2026-04-23_194103_extended_bench/analysis/phi4_mini/bbh4/target_calibration/target_calibration_report.md`
- tables: `research/benchmark_runs/2026-04-23_194103_extended_bench/tables/`

Run completeness:

- BBH-4 jobs completed: `12/12`
- raw JSONL files: `12`
- label files: `3`
- raw rows: `2304`
- target examples: `256`
- source examples: `512`

### Main T11 b1-capture numbers

Target environment: `BENCH::bbh4::phi4_mini::structured`.

| Policy | n | Utility | Regret | Accuracy | Cost | Oracle Match |
|---|---:|---:|---:|---:|---:|---:|
| `always_b0` | 256 | -0.1015 | 0.3272 | 0.0313 | 132.7 | 0.6211 |
| `always_b1` | 256 | 0.1128 | 0.1129 | 0.3086 | 195.8 | 0.2813 |
| `always_b2` | 256 | -0.2422 | 0.4680 | 0.3242 | 566.4 | 0.0977 |

Derived quantities:

- `Delta u(b1-b0) = +0.2143`
- `Delta alpha = +0.2773`
- `Delta cost = 63.0469`
- `lambda Delta cost = 0.0630`
- P1 success criterion: `Delta u > 0.02` and `alpha(b0)<0.90` is satisfied.

Conclusion: T11 provides the requested second strong b1-capture evidence point. It is stronger than the earlier local broad estimate for `phi4_mini/bbh4` (`Delta u=+0.189`) and now uses the 256-target-example protocol.

### Calibration interpretation

Best unified within the two-policy pool is already `always_b1`:

- `best_unified`: utility `0.113`, regret `0.113`.
- `k=8` tiny calibration: utility `0.090 +/- 0.065`, regret `0.136 +/- 0.066`.
- `k=16` tiny calibration: utility `0.110 +/- 0.008`, regret `0.114 +/- 0.002`.

This is not a failure of the T11 evidence. It means this target is a clean b1-capture regime, so the best target-agnostic constant policy for this isolated target is already `always_b1`. The value of T11 is to close P1 by showing a second paper-grade b1-capture environment; it should not be written as a new calibration-gain win.
