# 结构感知顺序校准 proxy 消融总结

日期：2026-04-13  
本地结果目录：`research/local_validation/structure_aware_sequential_proxy_v2_2026-04-13_remote`  
远端结果目录：`/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/local_validation/structure_aware_sequential_proxy_v2_2026-04-13_remote`  
完整 CSV：`research/local_validation/structure_aware_sequential_proxy_v2_2026-04-13_remote/proxy_ablation_summary.csv`  
补充无标签 prompt-complexity 结果目录：`research/local_validation/structure_aware_prompt_complexity_proxy_2026-04-16_remote`

---

## 1. 实验设置

- 协议 1：`S2 -> T4+T6+T7` holdout，输入 `balanced_explicit/source_target_predictions.jsonl`。
- 协议 2：`S1+S2 -> T1+T2+T4+T5+T6` mixed-target，输入 `balanced/source_target_predictions.jsonl`。
- seeds：`0..49`。
- calibration sizes：`8,16,32`。
- sequential 设置：`min_k=8`, `step=4`, `margin_threshold=0.03`, `confidence_threshold=1.96`。
- proxy：`utility`, `negative_regret`, `accuracy`, `negative_cost`, `budget_agreement`, `best_enabled_budget_correct`, `catastrophic_underthinking`。
- 2026-04-16 补充真正无标签 proxy：`prompt_complexity_agreement`，只使用 prompt tokens、prompt lines、digit ratio，不读取 correctness、utility、regret 或 oracle budget。
- 2026-04-16 补充更强生成侧弱反馈 proxy：`b2_vote_agreement` 与 `b2_vote_margin`，从底层 `.jsonl` 的 `candidate_vote_counts` 回填 `b2` 自一致性，不读取 correctness、utility、regret。

---

## 2. 核心结论

1. `utility` 与 `negative_regret` 完全重合，是当前最强设置；但二者都依赖真实标签、utility 或 regret，因此应写成 labeled upper-bound / label-derived analysis，不能声称为真正无标签部署 proxy。
2. `accuracy` 与 `catastrophic_underthinking` 基本重合；holdout 上只有弱提升，mixed-target 上明显退化，不能作为主方法 proxy。
3. `negative_cost` 是最接近 label-free 的 cost-only proxy，但它倾向于总选 `always_b0`，在 holdout 和 mixed-target 上都损害 regret；这直接支持“主指标不能是 token saving，而必须是 OOD regret”。
4. `prompt_complexity_agreement` 是当前最干净的 no-label proxy，但 holdout 与 mixed-target 都明显退化，不能作为主方法正面结果。
5. 从 `b2` 候选投票回填的 `b2_vote_agreement` 与 `b2_vote_margin` 也失败，且几乎退化成全选 `always_b0`；这说明更强一点的 self-consistency-style 弱反馈在当前设置下仍不足以替代 labeled calibration。
6. `budget_agreement` 不稳定，尤其 regret 变差，不适合主文作为正面结果。
7. `best_enabled_budget_correct` 在 holdout 有弱提升，但 mixed-target 失败，且字段本身仍是 oracle-style 派生信号，只适合 appendix。

---

## 3. k=8 代表性结果

### Holdout：`S2 -> T4+T6+T7`

| Proxy | Utility | Regret | Utility Gain | Regret Reduction | 主要选择行为 |
| --- | ---: | ---: | ---: | ---: | --- |
| `utility` | -0.061 | 0.110 | 0.036 | 0.019 | `always_b1: 68`, `always_b0: 82` |
| `negative_regret` | -0.061 | 0.110 | 0.036 | 0.019 | `always_b1: 68`, `always_b0: 82` |
| `accuracy` | -0.078 | 0.127 | 0.019 | 0.003 | 偏向 `always_b1` |
| `catastrophic_underthinking` | -0.078 | 0.127 | 0.019 | 0.003 | 与 `accuracy` 基本一致 |
| `best_enabled_budget_correct` | -0.075 | 0.123 | 0.023 | 0.006 | 固定 `100/50` 分裂 |
| `budget_agreement` | -0.093 | 0.141 | 0.005 | -0.012 | 过度偏向 `always_b0` |
| `negative_cost` | -0.100 | 0.149 | -0.002 | -0.019 | 全选 `always_b0` |
| `prompt_complexity_agreement` | -0.107 | 0.155 | -0.009 | -0.026 | `always_b0: 112`, `always_b1: 38` |
| `b2_vote_agreement` | -0.100 | 0.149 | -0.002 | -0.019 | 全选 `always_b0` |
| `b2_vote_margin` | -0.100 | 0.149 | -0.002 | -0.019 | 全选 `always_b0` |

### Mixed target：`S1+S2 -> T1+T2+T4+T5+T6`

| Proxy | Utility | Regret | Utility Gain | Regret Reduction | 主要选择行为 |
| --- | ---: | ---: | ---: | ---: | --- |
| `utility` | -0.063 | 0.092 | 0.016 | 0.005 | `always_b0: 170`, `always_b1: 80` |
| `negative_regret` | -0.063 | 0.092 | 0.016 | 0.005 | `always_b0: 170`, `always_b1: 80` |
| `accuracy` | -0.097 | 0.126 | -0.018 | -0.029 | 全选 `always_b1` |
| `catastrophic_underthinking` | -0.097 | 0.126 | -0.018 | -0.029 | 全选 `always_b1` |
| `best_enabled_budget_correct` | -0.097 | 0.126 | -0.018 | -0.029 | 全选 `always_b1` |
| `budget_agreement` | -0.085 | 0.115 | -0.006 | -0.017 | 几乎全选 `always_b0` |
| `negative_cost` | -0.087 | 0.116 | -0.008 | -0.019 | 全选 `always_b0` |
| `prompt_complexity_agreement` | -0.096 | 0.125 | -0.016 | -0.027 | `always_b0: 204`, `always_b1: 46` |
| `b2_vote_agreement` | -0.087 | 0.116 | -0.008 | -0.019 | 全选 `always_b0` |
| `b2_vote_margin` | -0.087 | 0.116 | -0.008 | -0.019 | 全选 `always_b0` |

---

## 4. 写作含义

- 正文可使用 `utility / negative_regret` 结果支撑“少量 target-side evidence 可以修复 mixture penalty”，但必须明确它是 labeled/analysis upper bound。
- Appendix 应展示 proxy 消融，说明当前已有标注产物不足以构成真正强的 deployment-aware proxy；`prompt_complexity_agreement` 与 `b2_vote_*` 都是明确的 no-label/weak-feedback 负结果。
- 如果要把 proxy 做成主文贡献，必须新增模型输出置信度、logprob margin、self-consistency agreement 或 verifier score，而不能只依赖当前 `source_target_predictions.jsonl` 里的 label-derived 字段。
- 当前 proxy 消融不削弱主线，反而强化边界条件：token cost proxy 会失败，所以本文主指标必须是 shift 下的 utility/regret，而不是 token saving。
