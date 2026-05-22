# `mixture penalty` 分析

- 日期：2026-03-26
- 目标：把“统一 policy 在 target mixture 下会失灵”量化成一个可直接写进论文的数字。

---

## 1. 定义

这里的 `mixture penalty` 指：

- **utility 版本**
  - `target-wise oracle split utility - best unified policy utility`
- **regret 版本**
  - `best unified policy regret - target-wise oracle split regret`

其中：

- `best unified policy`
  - 指在整组 target 上只能选一个统一 policy 时，整体最好的那个 policy
- `target-wise oracle split`
  - 指如果允许每个 target 单独选最优 policy，能达到的加权平均结果

它的作用不是构造 deployable 方法，而是量化：

> 如果不同 target type 的最优预算行为不同，那么统一 policy 会为这种“错误混合”付出多大代价。

---

## 2. 分析脚本

本轮新增脚本：

- [analyze_mixture_penalty.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/analyze_mixture_penalty.py)

这个脚本会读取一个 `source_target_predictions.jsonl`，自动输出：

- best unified policy
- target-wise oracle split
- mixture penalty
- per-environment best policy 表

---

## 3. `T4/T6` matched-scale split

输入：

- [source_target_predictions.jsonl](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware/source_target_predictions.jsonl)

输出：

- [mixture_penalty_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/mixture_penalty_t4_t6_2026-03-26/mixture_penalty_report.md)
- [mixture_penalty_summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/mixture_penalty_t4_t6_2026-03-26/mixture_penalty_summary.json)

结果：

| Setting | Best Policy | Mean Utility | Mean Regret |
| --- | --- | ---: | ---: |
| `T4@256` only | `delta_threshold_b0_b1` | `0.014` | `0.174` |
| `T6@256` only | `always_b0` | `-0.064` | `0.029` |
| `T4+T6@256` unified-best | `delta_threshold_b0_b1` | `-0.052` | `0.129` |
| `T4+T6@256` target-wise oracle split | `delta_threshold` on `T4`, `always_b0` on `T6` | `-0.025` | `0.102` |

因此：

- `mixture penalty (utility) = 0.027`
- `mixture penalty (regret) = 0.027`

解释：

- `T4` 需要更接近 `b1` capture 的策略
- `T6` 需要更接近 `b0` fallback 的策略
- 把两者强行用一个统一 policy 处理，会损失 `0.027` 的 utility，同时多付出 `0.027` 的 regret

这说明：

> `T4` 和 `T6` 虽然都叫 model shift，但它们并不属于同一类预算行为问题。

---

## 4. 五环境 mixed-target 协议

输入：

- [source_target_predictions.jsonl](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware/source_target_predictions.jsonl)

输出：

- [mixture_penalty_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/mixture_penalty_mixed_targets_2026-03-26/mixture_penalty_report.md)
- [mixture_penalty_summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/mixture_penalty_mixed_targets_2026-03-26/mixture_penalty_summary.json)

结果：

| Setting | Best Policy | Mean Utility | Mean Regret |
| --- | --- | ---: | ---: |
| mixed-target unified-best | `source_composition_two_stage_b0_b1` | `-0.069` | `0.099` |
| mixed-target oracle split | env-wise best mix | `-0.046` | `0.076` |

因此：

- `mixture penalty (utility) = 0.023`
- `mixture penalty (regret) = 0.023`

对应的 env-wise best 结构是：

- `T1 -> always_b0`
- `T2 -> always_b0`
- `T4 -> always_b1`
- `T5 -> always_b0`
- `T6 -> always_b0`

这意味着：

1. mixed-target 里真正的异类不是很多个，而是 `T4`
2. 除了 `T4` 以外，其它 target 更像 conservative-fallback family
3. 统一 policy 的困难，本质上来自“少数 positive-transfer target”和“大量 fallback target”被混在了一起

---

## 5. 对论文主线的意义

这轮分析把主张从“看起来 T4/T6 很不一样”推进成了：

> A single unified routing policy incurs a measurable mixture penalty because positive-transfer targets and conservative-failure targets demand different budget behavior.

这比单纯列 leaderboard 更重要，因为它回答了：

- 为什么 unified-best 不是最终答案
- 为什么 policy 失灵不是单纯因为模型不够强
- 为什么 `source composition` 之外，还必须考虑 `target type split`

---

## 6. 现在最合理的下一步

从实验角度，后面最值得推进的不是继续堆更多 target，而是：

1. 把 `positive-transfer target` 和 `conservative-failure target` 分桶报告成正式主结果
2. 基于这个 split 设计方法，而不是继续追求一个统一 policy 在所有 target 上同时最优
3. 后续如果再补 target，也优先看它更像 `T4` 还是更像 `T6`

一句话总结：

> `mixture penalty` 把“统一 policy 的结构性脆弱”变成了一个明确、可复用、可写进论文主文的数字。
