# `source_composition_two_stage_b0_b1` 实验总结

- 日期：2026-03-26
- 目标：把当前“`S2` 才提供可迁移 `b1` signal，`S1` 会污染它”这一发现，显式做成一个最小 `b0/b1` 两阶段 router，并检查它能否比现有 `delta_support_guard_b0_b1` 更贴近论文主线。

---

## 1. 方法动机

截至上一阶段，最重要的结论已经很清楚：

1. `S2` 是唯一稳定提供正 routing signal 的 source。
2. `S1` 更像 `b0`-dominant control source。
3. `S1+S2` 混合训练会稀释 `S2` 提供的可迁移 `b1` signal。
4. `delta_support_guard_b0_b1` 在 mixed-target 上最稳，但在正迁移 target 上可能过于保守。

这意味着当前最合理的下一步，不是继续增加三档 `value/risk` 复杂度，而是做一个更贴合 source composition 现象的最小方法：

> **只让真正的 positive source 负责学习 `b1` 机会，再用一个保守 gate 去守住 fallback。**

---

## 2. 方法定义

实现位置：

- [stub.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/stub.py)
- [__init__.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/__init__.py)
- [run_source_target_router.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_source_target_router.py)

方法名：

- `source_composition_two_stage_b0_b1`

逻辑分两步：

1. **找 positive source**
   - 对每个 source environment 计算平均 `delta_u = u(b1) - u(b0)`
   - 只保留 `delta_u > 0` 的 source 环境作为 positive source
   - 在当前数据里，这一步会把 `S2` 保留下来，把 `S1` 排除掉

2. **学 b1 expert + support gate**
   - 只用 positive-source examples 拟合 `DeltaThresholdRouter`
   - 用 positive-source 的 support 域定义 gate
   - 只有当：
     - `predicted_delta > delta_threshold`
     - 且样本在 positive-source support 内
     时才选 `b1`
   - 否则全部回退到 `b0`

一句话解释就是：

> **让 `S2` 负责告诉我们“什么时候值得 `b1`”，让 gate 负责防止把这种偏好错误外推到所有 target。**

---

## 3. 主结果

### 3.1 主协议：`S1+S2 -> T1+T2+T4+T5 @128`

结果目录：

- [2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_sourceaware](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_sourceaware/source_target_report.md)

关键结果：

| Policy | Mean Utility | Mean Regret | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: |
| `source_composition_two_stage_b0_b1` | `-0.065` | `0.109` | `181.8` | `0.475` |
| `always_b0` | `-0.072` | `0.117` | `132.7` | `0.836` |
| `delta_support_guard_b0_b1` | `-0.072` | `0.117` | `132.7` | `0.836` |
| `delta_threshold_b0_b1` | `-0.103` | `0.147` | `182.9` | `0.391` |

判断：

1. 这是当前主协议里最好的 learned router。
2. 它第一次把“利用 source composition”的思想直接变成了 formal protocol 下的正结果。
3. 它不只是优于旧 learned router，也优于 `always_b0`。

### 3.2 `S2-only -> T1+T2+T4+T5 @128`

结果目录：

- [2026-03-26_source_target_s2only_qwen_l128_t1_t2_t4_t5_sourceaware](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_s2only_qwen_l128_t1_t2_t4_t5_sourceaware/source_target_report.md)

关键结果：

| Policy | Mean Utility | Mean Regret |
| --- | ---: | ---: |
| `source_composition_two_stage_b0_b1` | `-0.065` | `0.109` |
| `delta_support_guard_b0_b1` | `-0.065` | `0.109` |
| `always_b0` | `-0.072` | `0.117` |

判断：

- 在 `S2-only` 条件下，它和 `delta_support_guard_b0_b1` 基本等价。
- 这符合设计预期，因为 `S2-only` 本身就是纯 positive source，不存在 source contamination。

### 3.3 `S1-only -> T1+T2+T4+T5 @128`

结果目录：

- [2026-03-26_source_target_s1only_qwen_l128_t1_t2_t4_t5_sourceaware](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_s1only_qwen_l128_t1_t2_t4_t5_sourceaware/source_target_report.md)

关键结果：

| Policy | Mean Utility | Mean Regret |
| --- | ---: | ---: |
| `always_b0` | `-0.072` | `0.117` |
| `source_composition_two_stage_b0_b1` | `-0.072` | `0.117` |
| `delta_support_guard_b0_b1` | `-0.073` | `0.117` |

判断：

- `S1` 中没有 positive source，因此新方法会安全退化到 `b0`。
- 这是一个很好的“安全性检查”：
  - 它证明新方法不是盲目激进
  - 也证明它确实在显式利用 source composition

---

## 4. 分环境解读

### `T1/T5`

- 新方法比 `always_b0` 和 `delta_support_guard_b0_b1` 略差
- 原因是它没有像 `support_guard` 那样在这两个 failure case 上完全退回 `b0`

这说明：

> 纯粹利用 positive source 的 `b1` expert，会在 prompt/compositional failure case 上付出一些额外成本。

### `T2`

- 新方法优于 `always_b1` 和 `delta_threshold`
- 但仍不如 `always_b0`

这说明：

> 在 domain-shift control 上，它还不够保守。

### `T4`

- 这是新方法最大的收益来源
- 它明显优于 `always_b0` 和 `delta_support_guard_b0_b1`

这说明：

> 只要不让 `S1` 污染 `S2` 的 `b1` 信号，正迁移 target 上的机会捕捉会立刻改善。

---

## 5. 方法含义

这轮结果最重要的不是“又多了一个更强 router”，而是下面这句话第一次在 formal 协议里站住了：

> **source composition 不是事后解释，而是 budget policy 可迁移性的因果变量之一。**

也就是说：

- 旧方法失败，不只是因为模型不够强
- 而是因为把 `S1` 和 `S2` 混在一起学一个单一 policy，会主动污染 `b1` signal

这让论文主线进一步收敛成：

1. compute policy 会在 shift 下 drift
2. source composition 决定可迁移 signal 的质量
3. mixed-target fallback 与 positive-transfer capture 需要不同逻辑

---

## 6. 一个被否决的变体

同一轮里还试了一个更保守的变体：

- support gate 用 **全部 source** 校准，而不是只用 positive source

结果目录：

- [2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_sourceaware_v2](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_sourceaware_v2/source_target_report.md)

关键结果：

- `source_composition_two_stage_b0_b1`: `utility=-0.070`, `regret=0.114`

判断：

- 它仍然优于 `always_b0`
- 但不如第一版 `-0.065 / 0.109`
- 主要原因是 gate 更紧，导致 `T4` 上的改善被吃掉了一部分

因此：

> 当前默认保留第一版，把这条更保守的 gate 当作一个已验证但更弱的消融。

---

## 7. 当前结论

这轮最重要的结论有四条：

1. `source_composition_two_stage_b0_b1` 已经在主 formal protocol 上超过了 `always_b0`。
2. 它的提升主要来自：显式剥离 `S1` 对 `S2` 的污染。
3. `S1-only` 上它会安全退化成 `b0`，说明方法行为是可解释的。
4. 当前最真实的 tradeoff 是：
   - 它更会抓 `T4` 这类正迁移 target
   - 但在 `T1/T5` 这种 failure case 上还不如极端保守的 `support_guard`

---

## 8. 下一步

最合理的下一步有两条：

1. 补更硬的 cross-family model-shift target，检验这种“去污染后的 `b1` signal”是否还能站住。
2. 做一个更明确的 mixed-target / positive-target 拆分分析，而不是继续追求统一单策略在所有 target 上同时最优。

一句话说：

> **这轮已经把“source composition matters”从现象推进成了方法结果，下一步要做的是把这个结果放到更硬的 model-shift 证据上。**
