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
{
  echo status=running
  echo start=$(date -Is)
  /root/miniconda3/bin/python -m eco_thinker.scripts.enrich_answer_confidence \
    research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/direct.jsonl \
    research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/short.jsonl \
    research/remote_runs/2026-05-03_round14_full_remote_experiment/qwen3_strategyqa_full64_v4/raw/qwen3_8b/strategyqa/structured.jsonl \
    --model-name $MODEL_PATH \
    --device cuda \
    --torch-dtype bfloat16 \
    --trust-remote-code \
    --output-dir $RUN_ROOT/enriched_raw \
    --summary-path $RUN_ROOT/enrich_summary.json \
    --overwrite
  sha256sum $RUN_ROOT/enriched_raw/*.jsonl $RUN_ROOT/enrich_summary.json > $RUN_ROOT/enriched_sha256.txt
  echo end=$(date -Is)
  echo status=done
} > $RUN_ROOT/enrich_full.log 2>&1
