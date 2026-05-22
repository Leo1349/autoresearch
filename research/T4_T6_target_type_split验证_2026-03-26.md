# `T4/T6` target-type split 验证

- 日期：2026-03-26
- 目标：把当前最关键的新现象正式钉死：
  - `T4` 和 `T6` 都属于 model shift
  - 但它们对应的最优预算行为完全不同
  - 因此“统一 routing policy”在 shift 下天然脆弱

---

## 1. 为什么这一步关键

到上一阶段为止，项目里已经有两条很强的证据：

1. `S2 -> T4@256` 是稳定的 positive-transfer 链路  
   `b1` 在 `T4` 上持续优于 `b0`，见：
   - [source_target_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-25_source_target_s2only_qwen_l256_t4/source_target_report.md)

2. `T6@128` 已经显示出强烈的 conservative-failure 特征  
   `b0` 对 `Mistral-7B-Instruct-v0.3` 这个 cross-family target 几乎是绝对 oracle，见：
   - [remote_pilot_t6_mistral_7b_instruct_v03_vote_l128.labels.summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/remote_runs/2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l128/remote_pilot_t6_mistral_7b_instruct_v03_vote_l128.labels.summary.json)

单独看这两条，已经说明“不是所有 model shift 都一样”。  
这轮要做的是把它们放到 **matched-scale** 的同一协议里验证，避免被质疑成样本量或噪声。

---

## 2. 数据与协议

### 2.1 Source

- `S2@256`
- 模型族：Qwen
- task：`GSM8K`
- prompt：`Short-CoT`

### 2.2 Target

- `T4@256`
  - Qwen model shift
  - `Direct`
  - 代表 positive-transfer target
- `T6@256`
  - Mistral cross-family model shift
  - `Direct`
  - 代表 conservative-failure target

### 2.3 Formal protocol

- 训练只在 `S2`
- 测试只在 `T4 + T6`
- 使用固定 source-target 协议
- 只比较已经实现好的 `b0/b1` 主线方法和已有 baseline

报告文件：
- [source_target_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware/source_target_report.md)

---

## 3. 先看单独 target，再看 aggregate

### 3.1 `T4@256`：positive-transfer target

最优 policy 排名：

| Policy | Mean Utility | Mean Regret |
| --- | ---: | ---: |
| `delta_threshold_b0_b1` | `0.014` | `0.174` |
| `group_robust_delta_threshold_b0_b1` | `0.014` | `0.174` |
| `always_b1` | `0.014` | `0.175` |
| `always_b0` | `-0.105` | `0.294` |

解释：

- `T4` 明确保留了 `b1` opportunity
- 在这个 target 上，保守回退到 `b0` 会明显丢失 utility
- 这里更像“抓住 `b1` 机会”问题，而不是“防止 overthinking”

### 3.2 `T6@256`：conservative-failure target

先看原始 pilot summary：
- [remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/remote_runs/2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256/remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.labels.summary.json)

关键统计：

- `utility_mean_by_budget`
  - `b0 = -0.0639`
  - `b1 = -0.1190`
  - `b2 = -0.5082`
- `oracle_budget_rate`
  - `b0 = 0.9570`
  - `b1 = 0.0156`
  - `b2 = 0.0273`

再看 formal policy ranking：

| Policy | Mean Utility | Mean Regret |
| --- | ---: | ---: |
| `always_b0` | `-0.064` | `0.029` |
| `prompt_style_rule_b0_b1` | `-0.064` | `0.029` |
| `delta_support_guard_b0_b1` | `-0.091` | `0.056` |
| `delta_threshold_b0_b1` | `-0.118` | `0.083` |
| `always_b1` | `-0.119` | `0.084` |

解释：

- `T6` 几乎是 textbook 式的 `b0`-dominant failure case
- 这里“多想一点”基本不值钱
- 同样叫 model shift，但它需要的是 conservative fallback，而不是 `b1` capture

---

## 4. Aggregate 只作补充，不作主结论

`S2 -> T4+T6@256` aggregate 排名：

| Policy | Mean Utility | Mean Regret |
| --- | ---: | ---: |
| `delta_threshold_b0_b1` | `-0.052` | `0.129` |
| `always_b1` | `-0.053` | `0.129` |
| `delta_support_guard_b0_b1` | `-0.058` | `0.135` |
| `source_composition_two_stage_b0_b1` | `-0.058` | `0.135` |
| `always_b0` | `-0.084` | `0.161` |

这张 aggregate 表的意义只有两个：

1. 说明 `always_b0` 不是普适最优
2. 说明 unified policy 的最优形态，会被 target mixture 直接改写

但它**不能**替代单独 target 的解释，因为：

- `T4` 的最优行为是接近 `always_b1`
- `T6` 的最优行为是接近 `always_b0`
- 把它们平均起来，只会得到“中间数值更好”，却看不见真正的问题结构

---

## 5. 对论文主线的直接含义

这轮结果把主叙事进一步收紧成：

> Not all model shifts are equal: some targets preserve transferable `b1` value (`T4`), while others collapse to conservative `b0` fallback (`T6`). A single unified routing policy is therefore structurally fragile.

这句话比“我们有一个更强 router”更像顶会故事，因为它回答的是：

1. 为什么 compute policy 在 shift 下会失灵
2. 为什么 source composition 决定了 signal 是否可迁移
3. 为什么 target type 本身决定了预算行为应该偏向 capture 还是 fallback

---

## 6. 当前最稳的结论

截至这一步，可以稳定保留的结论有四条：

1. `S2` 是当前唯一稳定提供可迁移 `b1` signal 的 source。
2. `S1` 会稀释这种 signal，因此 source composition 不是附带现象，而是关键变量。
3. `T4` 和 `T6` 虽然都属于 model shift，但最优预算行为方向相反。
4. 因此，统一 learned policy 的失败，不一定代表“方法不够强”，更可能代表“target type 被错误混合”。

---

## 7. 下一步不该做什么

- 不该继续重复扩 `S1/T1/T2`
- 不该马上把方法做得更复杂
- 不该只盯着 aggregate 均值追求“统一 policy 全面赢”

---

## 8. 下一步应该做什么

最合理的是围绕这两条继续：

1. **source composition**
   - 明确区分 `S2-only`、`S1-only`、`S1+S2`
   - 证明 signal 污染来自 source mixture，而不是偶然波动

2. **target type split**
   - 把 `positive-transfer target` 和 `conservative-failure target` 分开报告
   - 后续方法也应按这个结构设计，而不是继续追求单一统一 policy

一句话总结：

> 这轮不是把统一 router 彻底做赢了，而是把“为什么统一 router 很容易失灵”做清楚了。这对顶会论文反而更重要。
