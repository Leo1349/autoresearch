# Answer Confidence Lewis-Lim Execution Log

Date: 2026-05-05

Scope: local code/tooling update. No remote command was executed in this
continuation, and no credentials were recorded.

## Code Changes

- Added fixed-continuation scoring to `eco_thinker/models/hf_adapter.py` via
  `HFCausalLMAdapter.score_continuations()`.
- Added `eco_thinker/scripts/enrich_answer_confidence.py`.
  - Reads existing raw budget-suite JSONL artifacts.
  - Uses existing `candidate_answer_keys` when present, with parsed
    `candidate_texts` as a fallback.
  - Scores answer option continuations under the same HF causal LM.
  - Writes `answer_probability`, `answer_margin`, `answer_score`,
    `answer_top_key`, `answer_confidence_options`, and compact continuation
    scores at both top level and under `metadata`.
  - Does not rerun generation.
- Extended `RouterExample` with `answer_confidence_by_budget` and
  `answer_margin_by_budget`.
- Updated router artifact loading to recover those fields from raw rows.
- Updated `LewisLimConfidenceCoTRouter` to prefer:
  1. `answer_probability`
  2. `answer_margin`
  3. legacy `log_prob`
- Updated prediction rows to carry selected-budget `answer_probability` and
  `answer_margin` diagnostics.

## Commands Run

Inspection:

```powershell
Get-Location
git status --short eco_thinker research paper environment.yml requirements.txt AGENTS.md REPRODUCIBILITY_NOTES.md
rg -n "answer_probability|P\(True\)|margin|candidate_log_probs|log_prob_by_budget|selected_answer_key" .\eco_thinker
Get-Content -Path .\eco_thinker\scripts\run_budget_suite.py -TotalCount 260
Get-Content -Path .\eco_thinker\scripts\run_smoke.py -TotalCount 90
Get-Content -Path .\eco_thinker\budgets\base.py -TotalCount 220
Get-Content -Path .\eco_thinker\models\base.py -TotalCount 80
Get-Content -Path .\eco_thinker\models\hf_adapter.py -TotalCount 260
Get-Content -Path .\eco_thinker\policies\stub.py -TotalCount 760
Get-Content -Path .\eco_thinker\scripts\run_router_baseline.py -TotalCount 260
Get-Content -Path .\eco_thinker\scripts\run_router_baseline.py | Select-Object -Skip 220 -First 180
Get-Content -Path .\eco_thinker\policies\stub.py | Select-Object -Skip 700 -First 120
Get-Content -Path .\eco_thinker\scripts\run_source_target_router.py -TotalCount 380
Get-Content -Path .\eco_thinker\parsers\numeric.py -TotalCount 240
rg -n "LewisLimConfidenceCoTRouter\(|confidence_kind|answer_confidence_by_budget|answer_probability" .\eco_thinker
Get-ChildItem -Path .\research\remote_runs -Recurse -Filter *.labels.jsonl | Select-Object -First 20 -ExpandProperty FullName
Get-ChildItem -Path .\research\remote_runs\2026-05-03_round14_full_remote_experiment -Recurse -Filter *.labels.jsonl | Select-Object -ExpandProperty FullName
Get-Content -Path .\research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\raw\qwen3_8b\strategyqa\direct.jsonl -TotalCount 1
Get-Content -Path .\research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\raw\qwen3_8b\strategyqa\structured.jsonl -TotalCount 1
Get-Content -Path .\research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\RESULTS_AND_NEXT_PLAN.md -TotalCount 220
Get-Content -Path .\research\EXPERIMENT_TRACKER.md -Tail 80
rg -n "labels|build.*label|label" .\eco_thinker\scripts | Select-Object -First 120
Get-Content -Path .\eco_thinker\scripts\build_labels.py -TotalCount 220
```

Validation:

```powershell
D:\python\python.exe -m py_compile .\eco_thinker\models\hf_adapter.py .\eco_thinker\policies\stub.py .\eco_thinker\scripts\run_router_baseline.py .\eco_thinker\scripts\run_source_target_router.py .\eco_thinker\scripts\enrich_answer_confidence.py
```

Result: passed.

```powershell
@'
from eco_thinker.budgets import BudgetLevel
from eco_thinker.features import build_prompt_features
from eco_thinker.policies import LewisLimConfidenceCoTRouter, RouterExample

def ex(i, p, u0, u1):
    return RouterExample(
        example_id=str(i), environment='E', task='t', model='m',
        features=build_prompt_features(example_id=str(i), environment='E', task='t', model='m', prompt='Q? Answer:', prompt_tokens=3),
        utility_by_budget={BudgetLevel.B0:u0, BudgetLevel.B1:u1},
        accuracy_by_budget={BudgetLevel.B0:1.0 if u0 > 0 else 0.0, BudgetLevel.B1:1.0 if u1 > 0 else 0.0},
        cost_by_budget={BudgetLevel.B0:1.0, BudgetLevel.B1:2.0},
        oracle_budget=BudgetLevel.B0 if u0 >= u1 else BudgetLevel.B1,
        answer_confidence_by_budget={BudgetLevel.B0:p},
        log_prob_by_budget={BudgetLevel.B0:-10.0},
    )
router = LewisLimConfidenceCoTRouter.fit([ex(1,0.9,1.0,0.5), ex(2,0.1,0.0,1.0)])
print(router.confidence_kind, round(router.threshold, 3), router.route_example(ex(3,0.8,1.0,0.5)).note)
'@ | D:\python\python.exe -
```

Result:

```text
answer_probability 0.9 lewis_lim_confidence_cot:b1:b0_answer_probability=0.800:threshold=0.900
```

```powershell
D:\python\python.exe -m eco_thinker.scripts.enrich_answer_confidence --help
```

Result: CLI help printed successfully.

After adding `candidate_answer_keys` support, `py_compile` and the direct
`--help` command above were rerun and passed.

Bookkeeping:

```powershell
git diff -- .\eco_thinker\models\hf_adapter.py .\eco_thinker\policies\stub.py .\eco_thinker\scripts\run_router_baseline.py .\eco_thinker\scripts\run_source_target_router.py .\eco_thinker\scripts\enrich_answer_confidence.py
git status --short .\eco_thinker\models\hf_adapter.py .\eco_thinker\policies\stub.py .\eco_thinker\scripts\run_router_baseline.py .\eco_thinker\scripts\run_source_target_router.py .\eco_thinker\scripts\enrich_answer_confidence.py .\research\local_validation\2026-05-05_answer_confidence_lewis_lim .\research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\RESULTS_AND_NEXT_PLAN.md .\research\EXPERIMENT_TRACKER.md
Get-ChildItem -Path .\research\local_validation\2026-05-05_answer_confidence_lewis_lim -Recurse | Select-Object FullName,Length,LastWriteTime
git status --short | Select-String -Pattern '__pycache__|\.pyc' | Select-Object -First 20
rg -n "score_continuations|class HFCausalLMAdapter" .\eco_thinker\models\hf_adapter.py
rg -n "class LewisLimConfidenceCoTRouter|answer_confidence_by_budget|confidence_kind" .\eco_thinker\policies\stub.py
rg -n "answer_probability|answer_margin|_coerce_optional_float" .\eco_thinker\scripts\run_router_baseline.py .\eco_thinker\scripts\run_source_target_router.py .\eco_thinker\scripts\enrich_answer_confidence.py
rg -n "Answer-confidence|R106|Answer Confidence" .\research\local_validation\2026-05-05_answer_confidence_lewis_lim\EXECUTION_LOG.md .\research\EXPERIMENT_TRACKER.md .\research\local_validation\2026-05-04_lewis_lim_diffadapt_repro\RESULTS_AND_NEXT_PLAN.md
git status --short | Select-Object -First 120
```

Result: no generated `__pycache__` or `.pyc` files were left in git status.
The checked paths are still untracked in this repository, matching the existing
checkout state.

Backward-compatibility router run on old raw artifacts:

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_router .\research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\labels\qwen3_8b\strategyqa\*.labels.jsonl --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short --target-environments BENCH::strategyqa::qwen3_8b::structured --allowed-execution-modes pilot --output-dir .\research\local_validation\2026-05-05_answer_confidence_lewis_lim\round14_old_raw_fallback
```

Result: failed as expected with `No examples remained after filtering` because
Round14 raw rows use `metadata.execution_mode=benchmark`, not `pilot`.

```powershell
D:\python\python.exe -m eco_thinker.scripts.run_source_target_router .\research\remote_runs\2026-05-03_round14_full_remote_experiment\qwen3_strategyqa_full64_v4\labels\qwen3_8b\strategyqa\*.labels.jsonl --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short --target-environments BENCH::strategyqa::qwen3_8b::structured --allowed-execution-modes benchmark --output-dir .\research\local_validation\2026-05-05_answer_confidence_lewis_lim\round14_old_raw_fallback
```

Result: completed. Output root:
`research/local_validation/2026-05-05_answer_confidence_lewis_lim/round14_old_raw_fallback`.

Key target metrics on old raw artifacts:

| Policy | Utility | Regret | Accuracy | Cost | Note |
| --- | ---: | ---: | ---: | ---: | --- |
| always_b1 | 0.157 | 0.183 | 0.359 | 201.9 | best fixed B0/B1 budget on this target |
| lewis_lim_confidence_cot_b0_b1 | -0.106 | 0.447 | 0.000 | 106.0 | correctly fell back to legacy `b0_log_prob` confidence |
| always_b0 | -0.106 | 0.447 | 0.000 | 106.0 | same utility as log-prob Lewis-Lim on old raw |
| always_b2 | -0.055 | 0.395 | 0.531 | 586.0 | higher accuracy but high cost |

Example Lewis-Lim prediction note:

```text
lewis_lim_confidence_cot:b0:b0_log_prob=-0.186:threshold=-0.713
```

The new diagnostic fields are present in prediction JSON as
`answer_probability: null` and `answer_margin: null` for old raw artifacts.

## Current Status

- Local compatibility is verified.
- The old Round14 raw artifacts still reproduce the log-prob proxy path.
- A more faithful Lewis-Lim run now requires a remote enrichment pass over raw
  JSONL files, then label rebuild or raw-path substitution so source-target
  evaluation reads the enriched raw rows.

## Next Remote Command Draft

Use after the remote is reopened and code is synced:

```bash
python -m eco_thinker.scripts.enrich_answer_confidence \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/direct.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/short.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/structured.jsonl \
  --model-name Qwen/Qwen3-8B \
  --device cuda \
  --trust-remote-code \
  --output-dir research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enriched_raw \
  --summary-path research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enrich_summary.json
```

Then rebuild labels against the enriched raw files and rerun the
`direct,short -> structured` source-target router table.

## Remote Continuation

Date: 2026-05-05

The remote was reopened by the user. SSH authentication used an ephemeral
`SSH_ASKPASS` file which was deleted after each command. The password was not
written to this repository.

### Remote Probe And Sync

Commands:

```powershell
ssh -p 35435 root@connect.cqa1.seetacloud.com "set -e; hostname; pwd; test -d /root/autodl-tmp/Auto-claude-code-research-in-sleep && echo CODE_DIR_OK; nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader"
scp eco_thinker/models/hf_adapter.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/eco_thinker/models/hf_adapter.py
scp eco_thinker/policies/stub.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/eco_thinker/policies/stub.py
scp eco_thinker/scripts/run_router_baseline.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_router_baseline.py
scp eco_thinker/scripts/run_source_target_router.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_source_target_router.py
scp eco_thinker/scripts/enrich_answer_confidence.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/eco_thinker/scripts/enrich_answer_confidence.py
ssh -p 35435 root@connect.cqa1.seetacloud.com "cd /root/autodl-tmp/Auto-claude-code-research-in-sleep; sha256sum eco_thinker/models/hf_adapter.py eco_thinker/policies/stub.py eco_thinker/scripts/run_router_baseline.py eco_thinker/scripts/run_source_target_router.py eco_thinker/scripts/enrich_answer_confidence.py"
```

Result:

```text
hostname=autodl-container-de4e40b80a-91f69644
CODE_DIR_OK
GPU=NVIDIA GeForce RTX 4090, 24564 MiB total, 24092 MiB free
d3d9d2ac5a62767c6b7eeea86c9eeb851527bd35fed5c6f4649274e9d8e2b3cd  eco_thinker/models/hf_adapter.py
fde3108ec2b59ce2f437e95f726c3f5030acf31cbf9f6f2f68c714783ce59642  eco_thinker/policies/stub.py
0c3237645a2eee1f6449221171c5b301a1cb457b8eb370bab46ae53e31213ceb  eco_thinker/scripts/run_router_baseline.py
15bdc53847d26715b71b3a0f99bd87da9cd6426eafff24305b8bb75a23def90c  eco_thinker/scripts/run_source_target_router.py
75f25800927b27f26bff059fa9f4eabd49e6cbac54e834675cdf1bcefe4b4c7e  eco_thinker/scripts/enrich_answer_confidence.py
```

### Preflight And First Failed Enrichment Attempt

Commands:

```powershell
# This local PowerShell command failed before reaching the intended remote bash
# because `$()` was interpolated locally.
ssh -p 35435 root@connect.cqa1.seetacloud.com "cd /root/autodl-tmp/Auto-claude-code-research-in-sleep; eval \"$(/root/miniconda3/bin/conda shell.bash hook)\"; conda activate base; python -m py_compile ..."

# Retried with remote quoting; conda hook ran but `conda activate` was not
# available in the non-interactive shell.
ssh -p 35435 root@connect.cqa1.seetacloud.com 'cd /root/autodl-tmp/Auto-claude-code-research-in-sleep; eval "$(/root/miniconda3/bin/conda shell.bash hook)"; conda activate base; python -m py_compile ...'

# Switched to direct interpreter.
ssh -p 35435 root@connect.cqa1.seetacloud.com 'cd /root/autodl-tmp/Auto-claude-code-research-in-sleep; /root/miniconda3/bin/python --version; /root/miniconda3/bin/python -m py_compile eco_thinker/models/hf_adapter.py eco_thinker/policies/stub.py eco_thinker/scripts/run_router_baseline.py eco_thinker/scripts/run_source_target_router.py eco_thinker/scripts/enrich_answer_confidence.py; /root/miniconda3/bin/python -m eco_thinker.scripts.enrich_answer_confidence --help >/tmp/enrich_answer_confidence_help.txt; wc -l /tmp/enrich_answer_confidence_help.txt; wc -l research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/*.jsonl'
```

Results:

```text
first failed command: /root/miniconda3/bin/conda was interpreted by local PowerShell
second failed command: bash: line 1: conda: command not found
Python 3.10.8
33 /tmp/enrich_answer_confidence_help.txt
192 direct.jsonl
192 short.jsonl
192 structured.jsonl
576 total
```

First full enrichment command:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
RUN_ROOT=research/remote_runs/2026-05-05_answer_confidence_lewis_lim
export HF_HOME=/root/autodl-tmp/hf_cache
export TRANSFORMERS_CACHE=/root/autodl-tmp/hf_cache
export HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache
export HF_ENDPOINT=https://hf-mirror.com
export TOKENIZERS_PARALLELISM=false
/root/miniconda3/bin/python -m eco_thinker.scripts.enrich_answer_confidence \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/direct.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/short.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/structured.jsonl \
  --model-name Qwen/Qwen3-8B \
  --device cuda \
  --torch-dtype bfloat16 \
  --trust-remote-code \
  --output-dir "$RUN_ROOT/enriched_raw" \
  --summary-path "$RUN_ROOT/enrich_summary.json" \
  --overwrite
```

Result: failed. Transformers 5 tried to use
`/root/autodl-tmp/hf_cache/hub`, hit Hugging Face Xet shard downloads, timed
out, and the SSH session closed. No completed enriched files were produced.

### Cache Diagnosis And Smoke

Commands:

```bash
ssh -p 35435 root@connect.cqa1.seetacloud.com '
hostname
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
tail -n 40 research/remote_runs/2026-05-05_answer_confidence_lewis_lim/enrich_remote.log
find /root/autodl-tmp/hf_cache /root/.cache/huggingface -maxdepth 5 \( -iname "*Qwen3*" -o -iname "*qwen3*" -o -path "*models--Qwen--Qwen3-8B*" \) -print | head -80
/root/miniconda3/bin/python - <<PY
import torch, transformers
print(torch.__version__, torch.cuda.is_available())
print(transformers.__version__)
PY'
```

Result:

```text
GPU=NVIDIA GeForce RTX 4090, 24564 MiB total, 24092 MiB free
complete model snapshot found at:
/root/autodl-tmp/hf_cache/models--Qwen--Qwen3-8B/snapshots/b968826d9c46dd6066d109eabc6255188de91218
torch 2.10.0+cu128 cuda True
transformers 5.3.0
```

Smoke command:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
RUN_ROOT=research/remote_runs/2026-05-05_answer_confidence_lewis_lim
MODEL_PATH=/root/autodl-tmp/hf_cache/models--Qwen--Qwen3-8B/snapshots/b968826d9c46dd6066d109eabc6255188de91218
export HF_HOME=/root/autodl-tmp/hf_cache
export HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache
export TRANSFORMERS_OFFLINE=1
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
/root/miniconda3/bin/python -m eco_thinker.scripts.enrich_answer_confidence \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/direct.jsonl \
  --model-name "$MODEL_PATH" \
  --device cuda \
  --torch-dtype bfloat16 \
  --trust-remote-code \
  --output-dir "$RUN_ROOT/smoke_enriched_raw" \
  --summary-path "$RUN_ROOT/smoke_enrich_summary.json" \
  --max-rows 2 \
  --overwrite
```

Result:

```text
rows=2
scored_rows=2
answer_probability_rows=2
eco_strategyqa_direct:0 answer_probability=0.9841394028147379 answer_margin=4.1279296875 options=['yes','no']
```

### Full Enrichment

Command:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
RUN_ROOT=research/remote_runs/2026-05-05_answer_confidence_lewis_lim
cat > "$RUN_ROOT/run_enrich_full.sh" <<'BASH'
#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
RUN_ROOT=research/remote_runs/2026-05-05_answer_confidence_lewis_lim
MODEL_PATH=/root/autodl-tmp/hf_cache/models--Qwen--Qwen3-8B/snapshots/b968826d9c46dd6066d109eabc6255188de91218
export HF_HOME=/root/autodl-tmp/hf_cache
export HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache
export TRANSFORMERS_OFFLINE=1
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
/root/miniconda3/bin/python -m eco_thinker.scripts.enrich_answer_confidence \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/direct.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/short.jsonl \
  research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/structured.jsonl \
  --model-name "$MODEL_PATH" \
  --device cuda \
  --torch-dtype bfloat16 \
  --trust-remote-code \
  --output-dir "$RUN_ROOT/enriched_raw" \
  --summary-path "$RUN_ROOT/enrich_summary.json" \
  --overwrite
sha256sum "$RUN_ROOT"/enriched_raw/*.jsonl "$RUN_ROOT"/enrich_summary.json > "$RUN_ROOT/enriched_sha256.txt"
BASH
nohup bash "$RUN_ROOT/run_enrich_full.sh" >/dev/null 2>&1 &
```

Initial result before closed-option fix:

```text
direct: 191/192 scored
short: 179/192 scored
structured: 129/192 scored
```

Validation showed that structured CoT rows sometimes placed long parsed text
inside the yes/no softmax option set. The script was fixed locally and synced:

```powershell
D:\python\python.exe -m py_compile .\eco_thinker\scripts\enrich_answer_confidence.py
D:\python\python.exe -m eco_thinker.scripts.enrich_answer_confidence --help
scp eco_thinker/scripts/enrich_answer_confidence.py root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/eco_thinker/scripts/enrich_answer_confidence.py
ssh -p 35435 root@connect.cqa1.seetacloud.com "cd /root/autodl-tmp/Auto-claude-code-research-in-sleep; /root/miniconda3/bin/python -m py_compile eco_thinker/scripts/enrich_answer_confidence.py; sha256sum eco_thinker/scripts/enrich_answer_confidence.py"
```

Result:

```text
f03b2e9e1c6109cb2d481f6bd049a1e30d36e133cf1f847d0d4eb2d6b925b954  eco_thinker/scripts/enrich_answer_confidence.py
```

Rerun command:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
bash research/remote_runs/2026-05-05_answer_confidence_lewis_lim/run_enrich_full.sh
```

Final enrichment result:

```text
direct.answer_confidence.jsonl: rows=192, scored=141, missing=51
short.answer_confidence.jsonl: rows=192, scored=103, missing=89
structured.answer_confidence.jsonl: rows=192, scored=93, missing=99

direct B0/B1/B2 scored: 54/64, 45/64, 42/64
short B0/B1/B2 scored: 32/64, 25/64, 46/64
structured B0/B1/B2 scored: 2/64, 37/64, 54/64

a06fe94fa1c7f66d49f8b43b395cb3582dcd52f54d188f0816a439d300837a23  direct.answer_confidence.jsonl
71d67a6d4cf29d90b579ce4ad3b48509629dbd0d43976614275ea478fd178930  short.answer_confidence.jsonl
b489d10e4e1891a049c7a7dca3369dd8ea6ef82da3cb6b523a42afb9f8f14f01  structured.answer_confidence.jsonl
b650d970ea9c1a0673f4ff7a092534090c4b4cb381c2a4fd9d98d85102216863  enrich_summary.json
```

### Label Rebuild And Source-Target Rerun

Commands:

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
RUN_ROOT=research/remote_runs/2026-05-05_answer_confidence_lewis_lim
LABEL_DIR="$RUN_ROOT/labels_enriched/qwen3_8b/strategyqa"
ANALYSIS_DIR="$RUN_ROOT/analysis_enriched/qwen3_8b/strategyqa"
/root/miniconda3/bin/python -m eco_thinker.scripts.build_labels "$RUN_ROOT/enriched_raw/direct.answer_confidence.jsonl" --output "$LABEL_DIR/direct.labels.jsonl" --summary-output "$LABEL_DIR/direct.labels.summary.json"
/root/miniconda3/bin/python -m eco_thinker.scripts.build_labels "$RUN_ROOT/enriched_raw/short.answer_confidence.jsonl" --output "$LABEL_DIR/short.labels.jsonl" --summary-output "$LABEL_DIR/short.labels.summary.json"
/root/miniconda3/bin/python -m eco_thinker.scripts.build_labels "$RUN_ROOT/enriched_raw/structured.answer_confidence.jsonl" --output "$LABEL_DIR/structured.labels.jsonl" --summary-output "$LABEL_DIR/structured.labels.summary.json"
/root/miniconda3/bin/python -m eco_thinker.scripts.run_source_target_router "$LABEL_DIR"/*.labels.jsonl \
  --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short \
  --target-environments BENCH::strategyqa::qwen3_8b::structured \
  --allowed-execution-modes benchmark \
  --output-dir "$ANALYSIS_DIR"
sha256sum "$LABEL_DIR"/* "$ANALYSIS_DIR"/* > "$RUN_ROOT/labels_analysis_sha256.txt"
```

Results:

```text
labels: direct=64 groups, short=64 groups, structured=64 groups
source-target train_examples=128, target_examples=64

Lewis-Lim answer-confidence CoT:
utility=0.157453125
regret=0.18325000000000002
accuracy=0.359375
cost=201.921875
oracle_match=0.359375
fallback_rate=0.96875
high_regret_rate=0.234375
selected budgets: b1=64
fallback notes: missing_b0_answer_probability=62, below-threshold answer_probability=2

Always B0: utility=-0.106046875, regret=0.44675, accuracy=0.0, cost=106.046875
Always B1: utility=0.157453125, regret=0.18325, accuracy=0.359375, cost=201.921875
Always B2: utility=-0.054796875, regret=0.3955, accuracy=0.53125, cost=586.046875
```

Artifacts were pulled locally with:

```powershell
scp -r root@connect.cqa1.seetacloud.com:/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/remote_runs/2026-05-05_answer_confidence_lewis_lim .\research\remote_runs\
```

Result: `26` files pulled.

### Shutdown

Commands:

```powershell
ssh -p 35435 root@connect.cqa1.seetacloud.com "sync; shutdown -h now"
Start-Sleep -Seconds 25
ssh -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "echo still_up"
Start-Sleep -Seconds 20
ssh -o ConnectTimeout=10 -p 35435 root@connect.cqa1.seetacloud.com "echo still_up"
```

Result:

```text
shutdown_command_sent_exit=0
probe1_exit=255
probe2_exit=255
kex_exchange_identification: read: Connection reset
Connection reset by 198.18.0.104 port 35435
```

Interpretation: remote shutdown was confirmed by two failed SSH probes after
the shutdown command.
