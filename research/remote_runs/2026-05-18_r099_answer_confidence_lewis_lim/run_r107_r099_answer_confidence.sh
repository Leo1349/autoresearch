#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
RUN_ROOT=research/remote_runs/2026-05-18_r099_answer_confidence_lewis_lim
PY=/root/miniconda3/bin/python
MODEL_PATH=/root/autodl-tmp/hf_cache/models--Qwen--Qwen3-8B/snapshots/b968826d9c46dd6066d109eabc6255188de91218
if [ ! -d "$MODEL_PATH" ]; then
  MODEL_PATH=/root/autodl-tmp/hf_cache/hub/models--Qwen--Qwen3-8B/snapshots/b968826d9c46dd6066d109eabc6255188de91218
fi
BASE=research/benchmark_runs/2026-04-27_105325_extended_bench
RAW_DIR="$BASE/raw/qwen3_8b/strategyqa"
LABEL_DIR="$RUN_ROOT/labels_enriched/qwen3_8b/strategyqa"
ANALYSIS_DIR="$RUN_ROOT/analysis_enriched/qwen3_8b/strategyqa"
mkdir -p "$RUN_ROOT" "$RUN_ROOT/enriched_raw" "$LABEL_DIR" "$ANALYSIS_DIR"
write_status() {
  local state="$1"; local code="${2:-0}"
  "$PY" - "$RUN_ROOT/status.json" "$state" "$code" <<'PY'
import json, sys, datetime
path, state, code = sys.argv[1], sys.argv[2], int(sys.argv[3])
with open(path, 'w', encoding='utf-8') as f:
    json.dump({'state': state, 'exit_code': code, 'time': datetime.datetime.now().astimezone().isoformat()}, f)
    f.write('\n')
PY
}
trap 'code=$?; if [ $code -ne 0 ]; then write_status FAILED $code; fi' EXIT
write_status RUNNING 0
export HF_HOME=/root/autodl-tmp/hf_cache
export HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache
export TRANSFORMERS_OFFLINE=1
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
printf 'R107 R099 answer-confidence baseline start %s\n' "$(date '+%F %T %z')" > "$RUN_ROOT/RUN_LOG.md"
printf 'model_path=%s\n' "$MODEL_PATH" >> "$RUN_ROOT/RUN_LOG.md"
"$PY" -m py_compile eco_thinker/models/hf_adapter.py eco_thinker/scripts/enrich_answer_confidence.py eco_thinker/policies/stub.py eco_thinker/scripts/run_source_target_router.py eco_thinker/scripts/build_labels.py >> "$RUN_ROOT/RUN_LOG.md" 2>&1
"$PY" -m eco_thinker.scripts.enrich_answer_confidence \
  "$RAW_DIR/direct.jsonl" \
  "$RAW_DIR/short.jsonl" \
  "$RAW_DIR/structured.jsonl" \
  --model-name "$MODEL_PATH" \
  --device cuda \
  --torch-dtype bfloat16 \
  --trust-remote-code \
  --output-dir "$RUN_ROOT/enriched_raw" \
  --summary-path "$RUN_ROOT/enrich_summary.json" \
  --overwrite > "$RUN_ROOT/enrich_stdout.log" 2>&1
for split in direct short structured; do
  "$PY" -m eco_thinker.scripts.build_labels \
    "$RUN_ROOT/enriched_raw/${split}.answer_confidence.jsonl" \
    --output "$LABEL_DIR/${split}.labels.jsonl" \
    --summary-output "$LABEL_DIR/${split}.labels.summary.json" \
    > "$RUN_ROOT/build_labels_${split}.log" 2>&1
done
"$PY" -m eco_thinker.scripts.run_source_target_router \
  "$LABEL_DIR/direct.labels.jsonl" \
  "$LABEL_DIR/short.labels.jsonl" \
  "$LABEL_DIR/structured.labels.jsonl" \
  --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short \
  --target-environments BENCH::strategyqa::qwen3_8b::structured \
  --allowed-execution-modes benchmark \
  --output-dir "$ANALYSIS_DIR" \
  > "$RUN_ROOT/source_target_stdout.log" 2>&1
"$PY" - "$RUN_ROOT" <<'PY'
import json, pathlib, collections, hashlib, sys
root=pathlib.Path(sys.argv[1])
summary=json.loads((root/'analysis_enriched/qwen3_8b/strategyqa/source_target_summary.json').read_text(encoding='utf-8'))
preds=[]
for line in (root/'analysis_enriched/qwen3_8b/strategyqa/source_target_predictions.jsonl').read_text(encoding='utf-8').splitlines():
    if line.strip():
        preds.append(json.loads(line))
rows=[r for r in preds if r.get('policy')=='lewis_lim_confidence_cot_b0_b1']
notes=collections.Counter(str(r.get('note','')).split(':')[-1] for r in rows)
budgets=collections.Counter(str(r.get('selected_budget','')) for r in rows)
ll=summary['overall'].get('lewis_lim_confidence_cot_b0_b1', {})
compact={
 'artifact_root': str(root),
 'target_examples': summary.get('target_example_count'),
 'lewis_lim_answer_confidence': ll,
 'selected_budget_counts': dict(budgets),
 'note_suffix_counts': dict(notes),
 'always_b0': summary['overall'].get('always_b0'),
 'always_b1': summary['overall'].get('always_b1'),
 'always_b2': summary['overall'].get('always_b2'),
 'enrich_summary': json.loads((root/'enrich_summary.json').read_text(encoding='utf-8')),
}
(root/'R107_COMPACT_SUMMARY.json').write_text(json.dumps(compact, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
md=['# R107 R099 Answer-Confidence Lewis-Lim Baseline', '', 'Scope: appendix/boundary baseline on R099/T12 Qwen3-8B StrategyQA n=256 artifacts.', '', '## Target Metrics', '', '| Policy | Utility | Regret | Accuracy | Cost | Fallback |', '| --- | ---: | ---: | ---: | ---: | ---: |']
for name,key in [('Always-B0','always_b0'),('Always-B1','always_b1'),('Always-B2','always_b2'),('Lewis-Lim answer-confidence CoT','lewis_lim_confidence_cot_b0_b1')]:
    m=summary['overall'].get(key,{})
    md.append(f"| {name} | {m.get('mean_utility',0):.3f} | {m.get('mean_regret',0):.3f} | {m.get('mean_accuracy',0):.3f} | {m.get('mean_cost',0):.1f} | {m.get('fallback_rate',0):.3f} |")
md += ['', '## Lewis-Lim Diagnostics', '', f"- selected budgets: `{dict(budgets)}`", f"- note suffix counts: `{dict(notes)}`", '- This is still a Lewis-Lim-style adaptation over closed-option continuation scoring, not an exact reproduction of every original confidence-CoT instrumentation variant.', '']
(root/'R107_SUMMARY.md').write_text('\n'.join(md), encoding='utf-8')
sha_lines=[]
for path in sorted(root.rglob('*')):
    if path.is_file():
        h=hashlib.sha256(path.read_bytes()).hexdigest()
        sha_lines.append(f"{h}  {path.relative_to(root)}")
(root/'sha256.txt').write_text('\n'.join(sha_lines)+'\n', encoding='utf-8')
PY
printf 'completed %s\n' "$(date '+%F %T %z')" >> "$RUN_ROOT/RUN_LOG.md"
write_status DONE 0
trap - EXIT
