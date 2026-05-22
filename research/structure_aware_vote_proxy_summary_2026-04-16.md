# Structure-Aware vote proxy 补充实验总结

日期：2026-04-16

## 1. 目的

在 `prompt_complexity_agreement` 明确失败之后，继续测试一个更强、但仍尽量接近 test-time 可用的弱反馈 proxy：

- 从底层原始 `.jsonl` 回填 `b2` 的 `candidate_vote_counts`
- 构造两个无标签 proxy：
  - `b2_vote_agreement`
  - `b2_vote_margin`

它们都不读取 correctness、utility、regret，只利用高预算 `b2` 的自一致性强弱。

## 2. 实现

- 新脚本：
  - `eco_thinker/scripts/enrich_structure_aware_vote_features.py`
- 新增字段：
  - `b2_vote_agreement`
  - `b2_vote_margin`
  - `b2_vote_unique_answers`
  - `b2_candidate_count`
- 新增 calibration proxy：
  - `b2_vote_agreement`
  - `b2_vote_margin`

## 3. 远端命令

远端 enrich：

```bash
/root/miniconda3/bin/python -m eco_thinker.scripts.enrich_structure_aware_vote_features \
  research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl \
  --output research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/holdout_enriched.jsonl

/root/miniconda3/bin/python -m eco_thinker.scripts.enrich_structure_aware_vote_features \
  research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl \
  --output research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/mixed_enriched.jsonl
```

远端 calibration：

```bash
/root/miniconda3/bin/python -m eco_thinker.scripts.run_structure_aware_calibration \
  research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/holdout_enriched.jsonl \
  --output-dir research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/holdout_b2_vote_agreement \
  --calibration-sizes 8,16,32 --seeds 0..49 --mode sequential \
  --proxy-name b2_vote_agreement --min-k 8 --step 4 \
  --margin-threshold 0.03 --confidence-threshold 1.96

/root/miniconda3/bin/python -m eco_thinker.scripts.run_structure_aware_calibration \
  research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/mixed_enriched.jsonl \
  --output-dir research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/mixed_b2_vote_agreement \
  --calibration-sizes 8,16,32 --seeds 0..49 --mode sequential \
  --proxy-name b2_vote_agreement --min-k 8 --step 4 \
  --margin-threshold 0.03 --confidence-threshold 1.96

/root/miniconda3/bin/python -m eco_thinker.scripts.run_structure_aware_calibration \
  research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/holdout_enriched.jsonl \
  --output-dir research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/holdout_b2_vote_margin \
  --calibration-sizes 8,16,32 --seeds 0..49 --mode sequential \
  --proxy-name b2_vote_margin --min-k 8 --step 4 \
  --margin-threshold 0.03 --confidence-threshold 1.96

/root/miniconda3/bin/python -m eco_thinker.scripts.run_structure_aware_calibration \
  research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/mixed_enriched.jsonl \
  --output-dir research/local_validation/structure_aware_vote_proxy_2026-04-16_remote/mixed_b2_vote_margin \
  --calibration-sizes 8,16,32 --seeds 0..49 --mode sequential \
  --proxy-name b2_vote_margin --min-k 8 --step 4 \
  --margin-threshold 0.03 --confidence-threshold 1.96
```

## 4. 结果

### Holdout：`S2 -> T4+T6+T7`

| Proxy | k | Utility | Regret | Utility gain | Regret reduction | 选择行为 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `b2_vote_agreement` | 8 | -0.100 | 0.149 | -0.002 | -0.019 | 全选 `always_b0` |
| `b2_vote_agreement` | 16 | -0.099 | 0.149 | -0.002 | -0.020 | 全选 `always_b0` |
| `b2_vote_agreement` | 32 | -0.099 | 0.150 | -0.001 | -0.020 | 全选 `always_b0` |
| `b2_vote_margin` | 8 | -0.100 | 0.149 | -0.002 | -0.019 | 全选 `always_b0` |
| `b2_vote_margin` | 16 | -0.099 | 0.149 | -0.002 | -0.020 | 全选 `always_b0` |
| `b2_vote_margin` | 32 | -0.099 | 0.150 | -0.001 | -0.020 | 全选 `always_b0` |

### Mixed：`S1+S2 -> T1+T2+T4+T5+T6`

| Proxy | k | Utility | Regret | Utility gain | Regret reduction | 选择行为 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `b2_vote_agreement` | 8 | -0.087 | 0.116 | -0.008 | -0.019 | 全选 `always_b0` |
| `b2_vote_agreement` | 16 | -0.087 | 0.118 | -0.008 | -0.020 | 全选 `always_b0` |
| `b2_vote_agreement` | 32 | -0.087 | 0.120 | -0.007 | -0.022 | 全选 `always_b0` |
| `b2_vote_margin` | 8 | -0.087 | 0.116 | -0.008 | -0.019 | 全选 `always_b0` |
| `b2_vote_margin` | 16 | -0.087 | 0.118 | -0.008 | -0.020 | 全选 `always_b0` |
| `b2_vote_margin` | 32 | -0.087 | 0.120 | -0.007 | -0.022 | 全选 `always_b0` |

## 5. 结论

1. `b2` 自一致性比 prompt complexity 更接近“生成侧弱反馈”，但在当前任务上依然失败。
2. 两个 proxy 都塌缩为 `always_b0`，说明简单 vote concentration 不能可靠识别 `b1-capture` target。
3. 这个负结果比 `prompt_complexity_agreement` 更强，因为它排除了“只是表层 prompt 特征太弱”的解释。
4. 论文里可以更明确地写：
   - labeled calibration 成立；
   - prompt-side no-label proxy 失败；
   - generation-side self-consistency weak feedback 也失败；
   - 因此真正可部署的 label-free calibration 仍是开放问题。
