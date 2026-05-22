set -euo pipefail
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep
MAIN_LOG="research/run_logs/paper_improvement_2026-04-21.log"
POST_LOG="research/run_logs/paper_improvement_post_2026-04-21.log"
ANALYSIS_DIR="research/paper_improvement/2026-04-21_phase23_analysis"
mkdir -p "$(dirname "$POST_LOG")" "$(dirname "$ANALYSIS_DIR")"
export HF_ENDPOINT=https://hf-mirror.com
export HF_HOME=/root/autodl-tmp/hf_cache
export HUGGINGFACE_HUB_CACHE=/root/autodl-tmp/hf_cache
export TRANSFORMERS_CACHE=/root/autodl-tmp/hf_cache
export HF_DATASETS_CACHE=/root/autodl-tmp/dataset_cache
export CUDA_VISIBLE_DEVICES=0
PYTHON_BIN=/root/miniconda3/bin/python

timestamp() {
  date '+%F %T'
}

echo "[$(timestamp)] WAIT main batch" >> "$POST_LOG"
while true; do
  if grep -q 'ALL_DONE' "$MAIN_LOG" 2>/dev/null; then
    echo "[$(timestamp)] DETECTED ALL_DONE" >> "$POST_LOG"
    break
  fi
  if ! screen -ls | grep -q 'paper_improve_20260421'; then
    echo "[$(timestamp)] ERROR main batch screen exited before ALL_DONE" >> "$POST_LOG"
    exit 1
  fi
  sleep 60
done

"${PYTHON_BIN}" -m eco_thinker.scripts.run_logprob_proxy_holdout \
  --source-input "S2=research/remote_runs/2026-04-21_pilot_s2_qwen25_7b_instruct_vote_l256logprob/remote_2026-04-21_pilot_s2_qwen25_7b_instruct_vote_l256logprob.jsonl" \
  --target-input "T4=research/remote_runs/2026-04-21_pilot_t4_qwen25_3b_instruct_vote_l256logprob/remote_2026-04-21_pilot_t4_qwen25_3b_instruct_vote_l256logprob.jsonl" \
  --target-input "T6=research/remote_runs/2026-04-21_pilot_t6_mistral_7b_instruct_v03_vote_l256logprob/remote_2026-04-21_pilot_t6_mistral_7b_instruct_v03_vote_l256logprob.jsonl" \
  --target-input "T7=research/remote_runs/2026-04-21_pilot_t7_mistral_7b_instruct_v03_vote_l256logprob/remote_2026-04-21_pilot_t7_mistral_7b_instruct_v03_vote_l256logprob.jsonl" \
  --target-input "T8=research/remote_runs/2026-04-21_pilot_t8_qwen25_15b_instruct_vote_l256paperimprove/remote_2026-04-21_pilot_t8_qwen25_15b_instruct_vote_l256paperimprove.jsonl" \
  --source-environments S2 \
  --target-environments T4,T6,T7,T8 \
  --output-dir "${ANALYSIS_DIR}" \
  --allowed-execution-modes pilot \
  --title-prefix "Paper Improvement Holdout Refresh" \
  >> "$POST_LOG" 2>&1

"${PYTHON_BIN}" -m eco_thinker.scripts.analyze_target_taxonomy \
  ${ANALYSIS_DIR}/labels/*.summary.json \
  --output-dir "${ANALYSIS_DIR}/target_taxonomy" \
  --environments "S2,T4,T6,T7,T8" \
  >> "$POST_LOG" 2>&1

"${PYTHON_BIN}" - <<'PY' >> "$POST_LOG" 2>&1
import json
from collections import defaultdict
from pathlib import Path


def mean(values):
    return float(sum(values) / len(values)) if values else 0.0

analysis_dir = Path('/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/paper_improvement/2026-04-21_phase23_analysis')
labels_dir = analysis_dir / 'labels'

# T8 screening summary
summary = json.loads((labels_dir / 't8.labels.summary.json').read_text(encoding='utf-8'))
utility = summary.get('utility_mean_by_budget', {})
accuracy = summary.get('accuracy_mean_by_budget', {})
cost = summary.get('cost_mean_by_budget', {})
oracle = summary.get('oracle_budget_rate', {})
alpha_b0 = float(accuracy.get('b0', 0.0))
alpha_b1 = float(accuracy.get('b1', 0.0))
delta_u = float(utility.get('b1', 0.0)) - float(utility.get('b0', 0.0))
delta_c = float(cost.get('b1', 0.0)) - float(cost.get('b0', 0.0))
cost_weight = float(summary.get('cost_weight', 0.001))
alpha_star = 1.0 - (cost_weight * delta_c)
ceiling_distance = alpha_star - alpha_b0
observed_type = 'b1_capture' if delta_u > 0 else 'b0_fallback'
ceiling_prediction = 'b1_candidate_below_ceiling' if alpha_b0 < alpha_star else 'b0_fallback'
t8_payload = {
    'environment': 'T8',
    'alpha_b0': alpha_b0,
    'alpha_b1': alpha_b1,
    'oracle_b1_rate': float(oracle.get('b1', 0.0)),
    'delta_u_b1_minus_b0': delta_u,
    'delta_c_b1_minus_b0': delta_c,
    'alpha_star': alpha_star,
    'ceiling_distance': ceiling_distance,
    'ceiling_prediction': ceiling_prediction,
    'observed_type': observed_type,
    'sign_consistent_with_ceiling': bool((alpha_b0 < alpha_star and delta_u > 0) or (alpha_b0 >= alpha_star and delta_u <= 0)),
}
(analysis_dir / 't8_screening_summary.json').write_text(json.dumps(t8_payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
(analysis_dir / 't8_screening_report.md').write_text(
    '\n'.join([
        '# T8 Screening Summary',
        '',
        '| Metric | Value |',
        '| --- | ---: |',
        f"| alpha(b0) | {alpha_b0:.4f} |",
        f"| alpha(b1) | {alpha_b1:.4f} |",
        f"| oracle b1 rate | {float(oracle.get('b1', 0.0)):.4f} |",
        f"| delta u (b1-b0) | {delta_u:+.4f} |",
        f"| delta c (b1-b0) | {delta_c:.2f} |",
        f"| alpha* | {alpha_star:.4f} |",
        f"| ceiling distance | {ceiling_distance:+.4f} |",
        f"| ceiling prediction | {ceiling_prediction} |",
        f"| observed type | {observed_type} |",
        f"| consistent | {str(t8_payload['sign_consistent_with_ceiling']).lower()} |",
    ]) + '\n',
    encoding='utf-8',
)
print(f"T8 alpha(b0)={alpha_b0:.4f}, delta_u={delta_u:+.4f}, alpha*={alpha_star:.4f}, d={ceiling_distance:+.4f}, type={observed_type}")

# Refreshed mixture penalty over S2 -> T4+T6+T7+T8 in the pool2 view.
pred_path = analysis_dir / 'source_target_holdout' / 'source_target_predictions.jsonl'
rows = []
with pred_path.open('r', encoding='utf-8') as handle:
    for line in handle:
        text = line.strip()
        if text:
            rows.append(json.loads(text))

envs = ['T4', 'T6', 'T7', 'T8']
policy_rows = defaultdict(list)
for row in rows:
    policy = str(row.get('policy', ''))
    environment = str(row.get('environment', ''))
    if policy in {'always_b0', 'always_b1'} and environment in envs:
        policy_rows[(policy, environment)].append(row)

env_stats = {}
b1_capture_envs = []
for environment in envs:
    b0_rows = policy_rows[('always_b0', environment)]
    b1_rows = policy_rows[('always_b1', environment)]
    b0_u = mean([float(row['utility']) for row in b0_rows])
    b1_u = mean([float(row['utility']) for row in b1_rows])
    b0_r = mean([float(row['regret']) for row in b0_rows])
    b1_r = mean([float(row['regret']) for row in b1_rows])
    delta = b1_u - b0_u
    oracle_policy = 'always_b1' if b1_u > b0_u else 'always_b0'
    env_stats[environment] = {
        'always_b0_utility': b0_u,
        'always_b1_utility': b1_u,
        'always_b0_regret': b0_r,
        'always_b1_regret': b1_r,
        'delta_u_b1_minus_b0': delta,
        'oracle_policy': oracle_policy,
    }
    if delta > 0:
        b1_capture_envs.append(environment)

p = len(b1_capture_envs) / len(envs)
b0_macro_u = mean([env_stats[environment]['always_b0_utility'] for environment in envs])
b1_macro_u = mean([env_stats[environment]['always_b1_utility'] for environment in envs])
b0_macro_r = mean([env_stats[environment]['always_b0_regret'] for environment in envs])
b1_macro_r = mean([env_stats[environment]['always_b1_regret'] for environment in envs])
if b0_macro_u >= b1_macro_u:
    best_unified_policy = 'always_b0'
    best_unified_utility = b0_macro_u
    best_unified_regret = b0_macro_r
else:
    best_unified_policy = 'always_b1'
    best_unified_utility = b1_macro_u
    best_unified_regret = b1_macro_r
oracle_utility = mean([
    max(env_stats[environment]['always_b0_utility'], env_stats[environment]['always_b1_utility'])
    for environment in envs
])
oracle_regret = mean([
    min(env_stats[environment]['always_b0_regret'], env_stats[environment]['always_b1_regret'])
    for environment in envs
])
mixture_penalty_utility = oracle_utility - best_unified_utility
mixture_penalty_regret = best_unified_regret - oracle_regret
capture_deltas = [env_stats[environment]['delta_u_b1_minus_b0'] for environment in envs if env_stats[environment]['delta_u_b1_minus_b0'] > 0]
fallback_deltas = [-env_stats[environment]['delta_u_b1_minus_b0'] for environment in envs if env_stats[environment]['delta_u_b1_minus_b0'] <= 0]
delta_c_min = min(capture_deltas) if capture_deltas else 0.0
delta_f_min = min(fallback_deltas) if fallback_deltas else 0.0
if best_unified_policy == 'always_b0':
    lower_bound = p * max(0.0, delta_c_min)
    bound_formula = f"p*delta_c = {p:.3f}*{delta_c_min:.4f}"
else:
    lower_bound = (1.0 - p) * max(0.0, delta_f_min)
    bound_formula = f"(1-p)*delta_f = {1.0-p:.3f}*{delta_f_min:.4f}"
mp_payload = {
    'protocol': 'S2 -> T4+T6+T7+T8',
    'target_environments': envs,
    'b1_capture_environments': b1_capture_envs,
    'p_b1_capture': p,
    'best_unified_policy': best_unified_policy,
    'best_unified_utility': best_unified_utility,
    'best_unified_regret': best_unified_regret,
    'oracle_split_utility': oracle_utility,
    'oracle_split_regret': oracle_regret,
    'mixture_penalty_utility': mixture_penalty_utility,
    'mixture_penalty_regret': mixture_penalty_regret,
    'delta_c_min': delta_c_min,
    'delta_f_min': delta_f_min,
    'lower_bound': lower_bound,
    'bound_formula': bound_formula,
    'bound_tightness_ratio': mixture_penalty_utility / max(lower_bound, 1e-9),
    'per_environment': env_stats,
}
(analysis_dir / 'mixture_penalty_refresh.json').write_text(json.dumps(mp_payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
lines = [
    '# Refreshed Mixture Penalty Summary',
    '',
    '| Metric | Value |',
    '| --- | ---: |',
    f"| Protocol | S2 -> T4+T6+T7+T8 |",
    f"| b1-capture envs | {', '.join(b1_capture_envs) if b1_capture_envs else '-'} |",
    f"| p | {p:.3f} |",
    f"| Best unified policy | {best_unified_policy} |",
    f"| Best unified utility | {best_unified_utility:.4f} |",
    f"| Oracle split utility | {oracle_utility:.4f} |",
    f"| Mixture penalty (utility) | {mixture_penalty_utility:.4f} |",
    f"| Best unified regret | {best_unified_regret:.4f} |",
    f"| Oracle split regret | {oracle_regret:.4f} |",
    f"| Mixture penalty (regret) | {mixture_penalty_regret:.4f} |",
    f"| Lower bound | {lower_bound:.4f} |",
    f"| Bound formula | {bound_formula} |",
    f"| Tightness ratio | {mp_payload['bound_tightness_ratio']:.3f}x |",
    '',
    '| Env | b0 utility | b1 utility | delta(b1-b0) | Oracle |',
    '| --- | ---: | ---: | ---: | --- |',
]
for environment in envs:
    item = env_stats[environment]
    lines.append(
        f"| {environment} | {item['always_b0_utility']:.4f} | {item['always_b1_utility']:.4f} | {item['delta_u_b1_minus_b0']:+.4f} | {item['oracle_policy']} |"
    )
(analysis_dir / 'mixture_penalty_refresh.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(f"Mixture penalty refresh: utility={mixture_penalty_utility:.4f}, regret={mixture_penalty_regret:.4f}, best_unified={best_unified_policy}, p={p:.3f}")
PY

echo "[$(timestamp)] POST_DONE" >> "$POST_LOG"