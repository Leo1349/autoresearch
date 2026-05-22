# Round 13 Full Remote Experiment Log

Date: 2026-04-29

## Scope

- Run a full remote experiment, not just a smoke test.
- Preserve commands, stdout/stderr summaries, artifact paths, result metrics, and shutdown status.
- Do not record SSH credentials in this file.

## Initial Assumption

The previous Round 12 remote validation confirmed that the remote stack, CUDA, cached `Qwen/Qwen3-8B`, task wiring, JSONL output, label building, and artifact pullback worked. This round upgrades from `limit=1` smoke to a complete benchmark-style run if the remote endpoint is available after the prior shutdown.

## Remote Availability

### 2026-04-29 22:20 +08:00 - SSH probe after Round 12 shutdown

Command:

```powershell
ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o UserKnownHostsFile=$env:TEMP\codex_known_hosts_round13 -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "echo REMOTE_REACHABLE; hostname; date"
```

Exit code: `255`

Output:

```text
kex_exchange_identification: read: Connection reset
Connection reset by 198.18.0.103 port 35435
```

Interpretation: the remote endpoint resets SSH during key exchange, before authentication. This is consistent with the Round 12 shutdown having made the container unavailable; it is not a password failure.

### 2026-04-29 22:20 +08:00 - TCP port probe

Command:

```powershell
Test-NetConnection -ComputerName connect.cqa1.seetacloud.com -Port 35435 -InformationLevel Detailed
```

Exit code: `0`

Key output:

```text
RemoteAddress: 198.18.0.103
RemotePort: 35435
TcpTestSucceeded: True
```

Interpretation: the provider forwarding endpoint still accepts TCP, but SSH handshakes reset. A full new GPU generation run cannot be launched from this session unless the provider restarts the container.

## Local Environment Check

### 2026-04-29 22:20 +08:00 - `C:\Python314` stack check

Command:

```powershell
python -m eco_thinker.scripts.check_stack
```

Exit code: `1`

Result: failed while importing `torch` because the Python 3.14 environment sees an incompatible/broken NumPy install:

```text
ImportError: Error importing numpy
Original error was: No module named 'numpy._core._multiarray_umath'
```

### 2026-04-29 22:20 +08:00 - `D:\python` stack check

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.check_stack
```

Exit code: `1`

Result: failed because this ad-hoc interpreter lacks `PyYAML`:

```text
ModuleNotFoundError: No module named 'yaml'
```

### 2026-04-29 22:20 +08:00 - `D:\python` dependency probe

Command:

```powershell
D:\python\python.exe -c "import importlib.util; mods=['yaml','numpy','sklearn','torch','transformers','datasets','lm_eval']; print({m: importlib.util.find_spec(m) is not None for m in mods})"
```

Exit code: `0`

Output:

```text
{'yaml': False, 'numpy': True, 'sklearn': False, 'torch': False, 'transformers': True, 'datasets': False, 'lm_eval': False}
```

Interpretation: the local machine cannot run a fresh full model-generation experiment or source-target router refit in the current Python environments. It can run stdlib-only table reconstruction from existing full prediction artifacts.

## Offline Full Broad-Benchmark Reconstruction

Because the remote container is unavailable, this round ran the complete 15-case broad-benchmark table reconstruction from the already materialized Round 11 prediction artifacts. This does not generate new model outputs; it verifies the full benchmark aggregation layer and reproduces the current paper-facing broad table, including BEST-Route-BO1.

### 2026-04-29 22:22 +08:00 - Localize old manifest paths

The original 2026-04-07 manifest uses historical absolute paths under `E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep`. A first rewrite attempt used PowerShell `Set-Content`, which wrote UTF-8 with BOM and did not replace JSON-escaped backslash paths. That generated an unusable localized manifest and was superseded by the corrected command below.

Corrected command:

```powershell
$src = 'research\benchmark_runs\2026-04-07_latest_models_plus_gemma\benchmark_manifest.json'
$dst = 'research\remote_runs\2026-04-29_round13_full_experiment\benchmark_manifest.localized.json'
$old = 'E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep'
$new = (Get-Location).Path
$text = [System.IO.File]::ReadAllText((Resolve-Path $src))
$text = $text.Replace($old.Replace('\','\\'), $new.Replace('\','\\'))
$text = $text.Replace($old, $new)
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText((Join-Path (Get-Location).Path $dst), $text, $utf8NoBom)
rg -n "E:\\Users\\Administrator\\Desktop" $dst
```

Exit code: `0`

Output:

```text
WROTE=research\remote_runs\2026-04-29_round13_full_experiment\benchmark_manifest.localized.json
```

No stale old-root paths were found by `rg`.

### 2026-04-29 22:24 +08:00 - Rebuild broad table from the old 2026-04-07 manifest

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.build_extended_main_table \
  --manifest research\remote_runs\2026-04-29_round13_full_experiment\benchmark_manifest.localized.json \
  --output-dir research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_table \
  --include-target-labeled-baselines \
  > research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_table.log 2>&1
```

Exit code: `0`

Output:

```text
wrote main table to E:\Auto-claude-code-research-in-sleep\research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_table
```

Note: this old manifest predates the Round 11 BEST-Route-BO1 broad predictions, so this output is retained only as a compatibility reconstruction, not the current complete table.

### 2026-04-29 22:24 +08:00 - Rebuild current complete broad table with BEST-Route-BO1

Command:

```powershell
D:\python\python.exe -m eco_thinker.scripts.build_extended_main_table \
  --manifest research\local_validation\2026-04-29_best_route_bo1\broad_latest_models_plus_gemma\benchmark_manifest.json \
  --output-dir research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_table_best_route \
  --include-target-labeled-baselines \
  > research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_table_best_route.log 2>&1
```

Exit code: `0`

Output:

```text
wrote main table to E:\Auto-claude-code-research-in-sleep\research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_table_best_route
```

Artifacts:

- `offline_full_broad_table_best_route/extended_main_table.md`
- `offline_full_broad_table_best_route/extended_main_table.csv`
- `offline_full_broad_table_best_route/extended_main_table.json`
- `offline_full_broad_table_best_route/extended_appendix_table.md`
- `offline_full_broad_table_best_route/extended_appendix_table.csv`
- `offline_full_broad_table_best_route.log`

### 2026-04-29 22:25 +08:00 - Macro summary from complete broad table

Command:

```powershell
@'
import json, pathlib, statistics
p = pathlib.Path('research/remote_runs/2026-04-29_round13_full_experiment/offline_full_broad_table_best_route/extended_main_table.json')
data = json.loads(p.read_text(encoding='utf-8'))
methods = {}
for case, md in data['cases'].items():
    for method, metrics in md.items():
        bucket = methods.setdefault(method, {'utility': [], 'regret': [], 'fallback_safe': [], 'capture_rate': []})
        for k in bucket:
            bucket[k].append(metrics[k])
for method in methods:
    print(f"{method}\t{statistics.mean(methods[method]['utility']):.4f}\t{statistics.mean(methods[method]['regret']):.4f}\t{statistics.mean(methods[method]['fallback_safe']):.4f}\t{statistics.mean(methods[method]['capture_rate']):.4f}")
'@ | D:\python\python.exe - > research\remote_runs\2026-04-29_round13_full_experiment\offline_full_broad_macro_summary.tsv
```

Exit code: `0`

Macro output columns: `method`, `utility`, `regret`, `fallback_safe`, `capture_rate`.

```text
Direct	-0.1182	0.2582	1.0000	0.0000
Short-CoT	-0.0058	0.1458	0.0000	1.0000
High-Compute	-0.2932	0.4332	0.0000	1.0000
BEST-Route-BO1	-0.0951	0.2351	0.5726	0.4477
Difficulty Router	-0.1033	0.2433	0.6970	0.3095
Confidence / Early-stop	-0.0770	0.2170	0.4250	0.5563
Unified Value Transfer	-0.1043	0.2443	0.9562	0.0575
Target-Only Best Fixed Budget	-0.0053	0.1495	0.2667	0.7333
Ours: Tiny Calibration	-0.0035	0.1477	0.2867	0.7133
```

Interpretation: the complete broad table reconstruction matches the Round 11 macro-level conclusions: tiny calibration has the best macro utility, Short-CoT has the lowest macro regret, and BEST-Route-BO1 improves over Direct but remains below the target-labeled calibration methods.

## Final Remote Recheck

### 2026-04-29 22:25 +08:00 - SSH probe after local full reconstruction

Command:

```powershell
ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o UserKnownHostsFile=$env:TEMP\codex_known_hosts_round13 -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "echo REMOTE_REACHABLE_AFTER_OFFLINE; hostname; date"
```

Exit code: `255`

Output:

```text
kex_exchange_identification: read: Connection reset
Connection reset by 198.18.0.103 port 35435
```

Final status: full new remote GPU generation could not be launched because the remote container remained unavailable after Round 12 shutdown. The complete available experiment for this round is the 15-case full broad-benchmark reconstruction from existing Round 11 artifacts.
