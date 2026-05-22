set -euo pipefail
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
export HF_ENDPOINT=https://hf-mirror.com
export HF_HOME=/root/autodl-tmp/hf_cache
export HUGGINGFACE_HUB_CACHE=/root/autodl-tmp/hf_cache
export TRANSFORMERS_CACHE=/root/autodl-tmp/hf_cache
export HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache
export CUDA_VISIBLE_DEVICES=0
PYTHON_BIN=/root/miniconda3/bin/python

run_env() {
  local env_name="$1"
  local model_name="$2"
  local slug="$3"
  local run_note="$4"
  local out_dir="research/remote_runs/${slug}"
  local raw_path="${out_dir}/remote_${slug}.jsonl"
  local label_path="${out_dir}/remote_${slug}.labels.jsonl"
  mkdir -p "${out_dir}"
  echo "[$(date '+%F %T')] START ${env_name} -> ${slug}"
  "${PYTHON_BIN}" -m eco_thinker.scripts.run_smoke \
    --environment "${env_name}" \
    --model "${model_name}" \
    --device cuda:0 \
    --torch-dtype float16 \
    --limit 256 \
    --execution-mode pilot \
    --run-note "${run_note}" \
    --output-path "${raw_path}"
  "${PYTHON_BIN}" -m eco_thinker.scripts.build_labels \
    "${raw_path}" \
    --output "${label_path}"
  echo "[$(date '+%F %T')] DONE ${env_name} -> ${slug}"
}

run_env "T8" "Qwen/Qwen2.5-1.5B-Instruct" "2026-04-21_pilot_t8_qwen25_15b_instruct_vote_l256paperimprove" "paper improvement phase2 T8 full pilot"
run_env "S2" "Qwen/Qwen2.5-7B-Instruct" "2026-04-21_pilot_s2_qwen25_7b_instruct_vote_l256logprob" "paper improvement phase3 logprob refresh source"
run_env "T4" "Qwen/Qwen2.5-3B-Instruct" "2026-04-21_pilot_t4_qwen25_3b_instruct_vote_l256logprob" "paper improvement phase3 logprob refresh target T4"
run_env "T6" "mistralai/Mistral-7B-Instruct-v0.3" "2026-04-21_pilot_t6_mistral_7b_instruct_v03_vote_l256logprob" "paper improvement phase3 logprob refresh target T6"
run_env "T7" "mistralai/Mistral-7B-Instruct-v0.3" "2026-04-21_pilot_t7_mistral_7b_instruct_v03_vote_l256logprob" "paper improvement phase3 logprob refresh target T7"

echo "[$(date '+%F %T')] ALL_DONE"