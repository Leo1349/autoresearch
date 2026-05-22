#!/usr/bin/env bash
set -euo pipefail

PY=/root/miniconda3/bin/python
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep

OUT_DIR=research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4
RAW_DIR="$OUT_DIR/raw/qwen3_8b/strategyqa"
LABEL_DIR="$OUT_DIR/labels/qwen3_8b/strategyqa"
ANALYSIS_DIR="$OUT_DIR/analysis/qwen3_8b/strategyqa"
TABLE_DIR="$OUT_DIR/tables"
LOG="$OUT_DIR/qwen3_strategyqa_full64_v4.log"
STATUS="$OUT_DIR/status.json"
SPEC="$OUT_DIR/qwen3_strategyqa_full64_spec.json"
MANIFEST="$OUT_DIR/benchmark_manifest.json"

mkdir -p "$RAW_DIR" "$LABEL_DIR" "$ANALYSIS_DIR" "$TABLE_DIR"
exec > >(tee -a "$LOG") 2>&1

write_status() {
  local state="$1"
  local code="$2"
  printf '{"state":"%s","exit_code":%s,"time":"%s"}\n' "$state" "$code" "$(date -Iseconds)" > "$STATUS"
}

trap 'code=$?; if [ "$code" -ne 0 ]; then echo "ROUND14_FULL_CASE_FAILED code=$code"; write_status FAILED "$code"; fi' EXIT

write_status RUNNING 0
echo "ROUND14_FULL_CASE_START $(date '+%Y-%m-%d %H:%M:%S %z')"
echo "HOSTNAME=$(hostname)"
echo "PWD=$(pwd)"
echo "PYTHON=$($PY --version 2>&1)"
echo "GPU_BEFORE=$(nvidia-smi --query-gpu=name,memory.total,memory.used,utilization.gpu --format=csv,noheader,nounits | tr '\n' ';')"

cat > "$SPEC" <<JSON
{
  "paper_target_model": "Qwen/Qwen3-8B",
  "jobs": [
    {
      "name": "strategyqa_direct",
      "task": "eco_strategyqa_direct",
      "environment": "BENCH::strategyqa::qwen3_8b::direct",
      "limit": 64,
      "offset": 0,
      "output_path": "$RAW_DIR/direct.jsonl",
      "run_note": "round14_full_qwen3_strategyqa_direct"
    },
    {
      "name": "strategyqa_short",
      "task": "eco_strategyqa_short_cot",
      "environment": "BENCH::strategyqa::qwen3_8b::short",
      "limit": 64,
      "offset": 0,
      "output_path": "$RAW_DIR/short.jsonl",
      "run_note": "round14_full_qwen3_strategyqa_short"
    },
    {
      "name": "strategyqa_structured",
      "task": "eco_strategyqa_structured_cot",
      "environment": "BENCH::strategyqa::qwen3_8b::structured",
      "limit": 64,
      "offset": 0,
      "output_path": "$RAW_DIR/structured.jsonl",
      "run_note": "round14_full_qwen3_strategyqa_structured"
    }
  ]
}
JSON

echo "COMMAND_RUN_BUDGET_SUITE=HF_HOME=/root/autodl-tmp/hf_cache HF_HUB_CACHE=/root/autodl-tmp/hf_cache HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache HF_ENDPOINT=https://hf-mirror.com $PY -m eco_thinker.scripts.run_budget_suite --spec $SPEC --model Qwen/Qwen3-8B --device cuda:0 --torch-dtype float16 --execution-mode benchmark --run-note round14-qwen3-strategyqa-full64 --summary-output $OUT_DIR/qwen3_strategyqa_full64_suite_summary.json"
HF_HOME=/root/autodl-tmp/hf_cache \
HF_HUB_CACHE=/root/autodl-tmp/hf_cache \
HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache \
HF_ENDPOINT=https://hf-mirror.com \
"$PY" -m eco_thinker.scripts.run_budget_suite \
  --spec "$SPEC" \
  --model Qwen/Qwen3-8B \
  --device cuda:0 \
  --torch-dtype float16 \
  --execution-mode benchmark \
  --run-note round14-qwen3-strategyqa-full64 \
  --summary-output "$OUT_DIR/qwen3_strategyqa_full64_suite_summary.json"

echo "BUILD_LABELS_START $(date '+%Y-%m-%d %H:%M:%S %z')"
"$PY" -m eco_thinker.scripts.build_labels "$RAW_DIR/direct.jsonl" --output "$LABEL_DIR/direct.labels.jsonl"
"$PY" -m eco_thinker.scripts.build_labels "$RAW_DIR/short.jsonl" --output "$LABEL_DIR/short.labels.jsonl"
"$PY" -m eco_thinker.scripts.build_labels "$RAW_DIR/structured.jsonl" --output "$LABEL_DIR/structured.labels.jsonl"

echo "SOURCE_TARGET_START $(date '+%Y-%m-%d %H:%M:%S %z')"
"$PY" -m eco_thinker.scripts.run_source_target_router \
  "$LABEL_DIR/direct.labels.jsonl" \
  "$LABEL_DIR/short.labels.jsonl" \
  "$LABEL_DIR/structured.labels.jsonl" \
  --source-environments BENCH::strategyqa::qwen3_8b::direct,BENCH::strategyqa::qwen3_8b::short \
  --target-environments BENCH::strategyqa::qwen3_8b::structured \
  --allowed-execution-modes benchmark \
  --output-dir "$ANALYSIS_DIR"

echo "CALIBRATION_START $(date '+%Y-%m-%d %H:%M:%S %z')"
"$PY" -m eco_thinker.scripts.run_structure_aware_calibration \
  "$ANALYSIS_DIR/source_target_predictions.jsonl" \
  --output-dir "$ANALYSIS_DIR/target_calibration" \
  --calibration-sizes 4,8,16,32 \
  --seeds 0,1,2,3,4,5,6,7,8,9 \
  --title "Round 14 Qwen3 StrategyQA Full64 Calibration"

cat > "$MANIFEST" <<JSON
{
  "stamp": "2026-05-03_round14_qwen3_strategyqa_full64",
  "models": ["qwen3_8b"],
  "datasets": ["strategyqa"],
  "cases": [
    {
      "dataset": "strategyqa",
      "model_alias": "qwen3_8b",
      "model_name": "Qwen/Qwen3-8B",
      "model_display_name": "Qwen3-8B",
      "source_environments": [
        "BENCH::strategyqa::qwen3_8b::direct",
        "BENCH::strategyqa::qwen3_8b::short"
      ],
      "target_environments": ["BENCH::strategyqa::qwen3_8b::structured"],
      "label_paths": {
        "direct": "$LABEL_DIR/direct.labels.jsonl",
        "short": "$LABEL_DIR/short.labels.jsonl",
        "structured": "$LABEL_DIR/structured.labels.jsonl"
      },
      "source_target_predictions": "$ANALYSIS_DIR/source_target_predictions.jsonl",
      "source_target_dir": "$ANALYSIS_DIR",
      "calibration_dir": "$ANALYSIS_DIR/target_calibration"
    }
  ]
}
JSON

echo "TABLE_START $(date '+%Y-%m-%d %H:%M:%S %z')"
"$PY" -m eco_thinker.scripts.build_extended_main_table \
  --manifest "$MANIFEST" \
  --output-dir "$TABLE_DIR" \
  --include-target-labeled-baselines

"$PY" -m pip freeze > "$OUT_DIR/pip_freeze.txt" 2> "$OUT_DIR/pip_freeze.stderr.txt" || true
{
  echo "REMOTE_MANIFEST_TIME=$(date '+%Y-%m-%d %H:%M:%S %z')"
  echo "HOSTNAME=$(hostname)"
  echo "PYTHON=$($PY --version 2>&1)"
  echo "GPU=$(nvidia-smi --query-gpu=name,memory.total,memory.used,utilization.gpu --format=csv,noheader,nounits | tr '\n' ';')"
  echo "ARTIFACTS_BEGIN"
  find "$OUT_DIR" -type f -printf '%p\t%s bytes\n' | sort
  echo "ARTIFACTS_END"
  echo "SHA256_BEGIN"
  find "$OUT_DIR" -type f \( -name '*.jsonl' -o -name '*.json' -o -name '*.log' -o -name '*.md' -o -name '*.csv' -o -name '*.txt' -o -name '*.sh' \) -print0 | sort -z | xargs -0 sha256sum
  echo "SHA256_END"
} > "$OUT_DIR/remote_manifest.txt"

echo "ROUND14_FULL_CASE_DONE $(date '+%Y-%m-%d %H:%M:%S %z')"
write_status DONE 0
