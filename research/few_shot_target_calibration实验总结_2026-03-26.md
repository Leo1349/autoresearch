# `few-shot target calibration` 实验总结

- 日期：2026-03-26
- 目标：沿着当前最合理的最终方向，验证一个非常小但可行动的方法命题：

> 当 unified policy 因 target mixture 而失灵时，少量 target calibration 能否显著降低 `mixture penalty`？

---

## 1. 为什么做这一步

截至这一步之前，项目已经有两条非常硬的结构性结论：

1. `T4` 和 `T6` 虽然都属于 model shift，但最优预算行为相反
   - `T4` 更接近 `b1` capture
   - `T6` 更接近 `b0` fallback

2. 统一 policy 在 target mixture 下会付出可量化代价
   - `T4/T6@256` 上，`mixture penalty = 0.027 utility / 0.027 regret`
   - 五环境 mixed-target 上，`mixture penalty = 0.023 / 0.023`

这说明真正的问题不再是：

> 能不能再造一个统一 router，让它略微更强一点。

而是：

> 当一个新 target 到来时，能否用很小的 target calibration 预算，快速逼近该 target 真正需要的预算行为？

---

## 2. 方法设定

这轮没有直接训练新大模型，也没有引入更复杂的三档结构，而是做了一个最小、最干净的方法版本：

## 2.1 方法名

**few-shot target calibration over a small b0/b1 policy pool**

## 2.2 策略池

只允许在一个小的、可解释的策略池里选择：

- `always_b0`
- `always_b1`
- `delta_threshold_b0_b1`
- `delta_support_guard_b0_b1`
- `source_composition_two_stage_b0_b1`

这一步故意不放大量 policy，也不搞复杂搜索，原因是：

- 避免“方法只是穷举作弊”的质疑
- 把实验重点集中在 `target calibration` 本身
- 保持和当前主线一致，即 `b0/b1` 二档主线

## 2.3 协议

对每个 target：

1. 抽取很小的 calibration set
2. 在 calibration set 上从策略池中选 utility 最好的 policy
3. 在剩余 evaluation set 上冻结评测

calibration size sweep：

- `k = 4, 8, 16, 32`

并使用多 seed 重采样，避免小样本偶然性。

---

## 3. 实验入口

新增脚本：

- [analyze_target_calibration.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/analyze_target_calibration.py)

脚本作用：

- 读取 `source_target_predictions.jsonl`
- 自动计算：
  - best unified policy
  - full target-wise oracle split
  - calibration 后的 mean utility / regret
  - 相比 unified-best 的增益
  - 距离 oracle split 还差多少
  - 多 seed 的均值与标准差

---

## 4. 结果一：`S2 -> T4@256 + T6@256`

输入：

- [source_target_predictions.jsonl](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware/source_target_predictions.jsonl)

输出：

- [target_calibration_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/target_calibration_t4_t6_smallpool_2026-03-26/target_calibration_report.md)

## 4.1 baseline

- best unified policy: `delta_threshold_b0_b1`
- utility: `-0.052`
- regret: `0.129`

target-wise oracle split：

- utility: `-0.025`
- regret: `0.102`

## 4.2 calibration sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `4`  | `-0.049` | `0.023` | `0.125` | `0.024` | `0.003` | `0.003` |
| `8`  | `-0.038` | `0.012` | `0.114` | `0.012` | `0.014` | `0.015` |
| `16` | `-0.039` | `0.014` | `0.116` | `0.013` | `0.013` | `0.013` |
| `32` | `-0.034` | `0.013` | `0.109` | `0.012` | `0.018` | `0.020` |

## 4.3 解释

这组结果很重要，因为它说明：

1. 很小的 calibration 就已经有明显作用
   - `k=8` 就开始稳定优于 unified-best

2. calibration 预算继续增大时，结果继续靠近 oracle split
   - `k=32` 时：
     - utility 从 `-0.052` 提高到 `-0.034`
     - regret 从 `0.129` 降到 `0.109`

3. 剩余 gap 已经明显缩小
   - 相比 oracle split 的剩余 gap：
     - utility 只剩 `0.009`
     - regret 只剩 `0.007`

换句话说：

> 只用很小的 target calibration，就能回收 unified policy 在 `T4/T6` 上大部分的 mixture penalty。

---

## 5. 结果二：五环境 mixed-target

输入：

- [source_target_predictions.jsonl](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware/source_target_predictions.jsonl)

输出：

- [target_calibration_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/target_calibration_mixed_targets_smallpool_2026-03-26/target_calibration_report.md)

## 5.1 baseline

- best unified policy: `source_composition_two_stage_b0_b1`
- utility: `-0.069`
- regret: `0.099`

target-wise oracle split：

- utility: `-0.046`
- regret: `0.076`

## 5.2 calibration sweep

| K | Mean Utility | Std Utility | Mean Regret | Std Regret | Utility Gain vs Unified | Regret Reduction vs Unified |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `4`  | `-0.065` | `0.013` | `0.095` | `0.013` | `0.004` | `0.003` |
| `8`  | `-0.055` | `0.010` | `0.086` | `0.010` | `0.014` | `0.013` |
| `16` | `-0.055` | `0.010` | `0.086` | `0.010` | `0.014` | `0.012` |
| `32` | `-0.049` | `0.008` | `0.081` | `0.005` | `0.019` | `0.018` |

## 5.3 解释

这组结果更有价值，因为它说明 calibration 并不只在 `T4/T6` 这种“干净二元 split”上有效。

在更真实的五环境 mixed-target setting 里：

- `k=8` 就已经稳定优于 unified-best
- `k=32` 时：
  - utility 从 `-0.069` 提高到 `-0.049`
  - regret 从 `0.099` 降到 `0.081`

相对于 oracle split：

- utility gap 从 `0.023` 压到 `0.004`
- regret gap 从 `0.023` 压到 `0.005`

这说明：

> 即使 target mixture 更复杂，小规模 calibration 也能回收大部分统一 policy 的结构性损失。

---

## 6. 这轮结果为什么算“不错的结果”

这轮实验已经满足了三个重要条件。

### 6.1 有明确正增益

不是模糊的“趋势好一点”，而是：

- `T4/T6` 上有稳定的 utility / regret 改善
- 五环境 mixed-target 上也有稳定的 utility / regret 改善

### 6.2 有稳定性

这轮不是单 seed 结果，而是多 seed 平均，并且标准差不大：

- `T4/T6, k=8`: `utility std = 0.012`, `regret std = 0.012`
- mixed-target, `k=32`: `utility std = 0.008`, `regret std = 0.005`

### 6.3 和当前主线完全一致

它没有偏离你已经挖出来的问题结构，反而正好补上了“下一步方法该怎么做”的空缺：

- 先承认 unified policy 会失灵
- 再展示少量 target calibration 足以缓解这种失灵

---

## 7. 当前方法的边界

虽然结果不错，但也要诚实写清楚边界。

### 7.1 这不是 zero-shot routing

它必须明确写成：

- `few-shot target calibration`
- `small target adaptation`

不能写成：

- 完全 unseen target 上 zero-shot 最优 routing

### 7.2 现在的方法味道还偏轻

当前版本本质上是：

- 在小策略池里做 per-target selection

这比“统一 heuristic”已经前进了一大步，但还不是最终的、最强的方法形态。

### 7.3 仍需后续方法化

后续最自然的方向不是继续扩大策略池，而是：

- 把 calibration 做成更明确的阈值校准 / fallback 校准
- 或把它写成 split-aware 的轻量适配框架

---

## 8. 对最终论文方向的影响

这轮结果意味着，当前项目已经不只是“诊断论文”了。

它现在有了一条初步的方法线：

> When a unified compute policy is structurally fragile under shift, a tiny amount of target-specific calibration can recover most of the lost utility and regret.

这条线和你已经完成的三部分证据能自然接起来：

1. `source composition matters`
2. `target type split matters`
3. `few-shot target calibration reduces the resulting mixture penalty`

这已经非常接近一篇完整论文的主干结构。

---

## 9. 当前最合理的最终方向

基于到目前为止的所有工作，我认为最终方向应该收敛为：

> 统一 compute policy 在 shift 下会因为 `source composition` 和 `target type` 的异质性而失灵；但这种失灵并非不可修复，只需很小的 target-specific calibration，就能显著降低 mixture penalty。

换成更论文式的表达，就是：

> **Unified compute policies are structurally fragile under shift, but their mixture penalty can be substantially reduced via tiny target-specific calibration.**

---

## 10. 下一步建议

如果继续往前推，我建议顺序是：

1. 把当前 calibration 结果固化成正式主结果块
2. 补一个更“方法化”的轻量校准版本
   - 例如 threshold calibration / fallback calibration
3. 最后再决定是否需要补新的 target 或 seeds

一句话总结：

> 这轮实验已经拿到了真正“可写进论文”的正结果，而且方向和现有故事线高度一致。后面要做的不是换方向，而是把这条 calibration 线再方法化、再打磨。 
