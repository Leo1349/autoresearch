# Closest Work Comparison

- 日期：2026-03-23
- 主题：本课题与最近邻工作之间的本质差异，以及为什么主指标必须是 `OOD regret`
- 适用场景：
  - 论文引言中的 positioning 段
  - related work 中的差异化说明
  - 实验章节中对主指标设计的正当性解释

---

## 0. 核心结论

本课题与最近邻工作的差异，不应被表述为：

- “我们也用了 hidden states，但 loss 不一样”
- “我们也做 adaptive reasoning，但设置不同”

这样的区分太弱，不足以支撑 novelty。

更准确的表述应该是：

1. **相对 `The LLM Already Knows`**
   - 对方研究的是 `difficulty estimation for efficient inference`
   - 我们研究的是 `shift-aware value-of-compute estimation for robust budget decisions`

2. **相对 `Thought Calibration`**
   - 对方研究的是 `reasoning-time dynamic stopping`
   - 我们研究的是 `prefill-time robust budget allocation`

3. **相对效率主线论文**
   - 对方通常把 `token saving` / `latency reduction` 当主结果
   - 我们必须把 `OOD regret` 当主指标，因为我们研究的问题是：**预算策略在分布偏移下是否仍然可靠**

---

## 1. 与 The LLM Already Knows 的本质差异

参考论文：

- Zhu et al., *The LLM Already Knows: Estimating LLM-Perceived Question Difficulty via Hidden Representations*, EMNLP 2025  
  https://aclanthology.org/2025.emnlp-main.61/

### 1.1 对方的核心问题

根据论文标题与摘要，对方的主问题是：

> 从 hidden representations 估计 `LLM-perceived question difficulty`，并据此提高推理阶段的效率。

其摘要明确强调了两点：

1. 估计的是 **question difficulty**
2. 目标之一是 **higher inference efficiency with fewer generated tokens**

因此，这篇工作的主命题是：

> 模型在较早阶段已经“知道”一道题有多难，因此可以更高效地决定后续推理预算。

### 1.2 我们的核心问题

我们的问题不是：

- 题目难不难
- 或者模型主观上觉得它难不难

我们的问题是：

> 在当前环境下，额外的 test-time compute 是否值得其成本；更进一步，这个预算判断在分布偏移下是否仍然可靠。

因此，我们的研究对象有两个层次：

1. `value-of-compute`
   - 额外预算能不能带来值得的边际收益

2. `budget-decision reliability`
   - 当前这个预算判断在 shift 下是否容易失灵

### 1.3 关键差异维度

#### 差异 A：预测对象不同

- `The LLM Already Knows`
  - 预测：`difficulty`

- 我们
  - 预测：`compute utility` 与 `budget reliability`

这不是术语替换，而是研究对象的根本变化。

`difficulty` 问的是：

> 题目有多难？

`value-of-compute` 问的是：

> 多花预算到底值不值？

后者天然包含成本项，也更贴近最终 policy 决策。

#### 差异 B：监督目标不同

`difficulty estimation` 更接近：

- correctness proxy
- complexity proxy
- 题目级静态属性

而我们定义的是：

```math
u_b(x,e) = y_b(x,e) - \lambda c_b(x,e)
```

再进一步比较：

```math
\Delta_{01}(x,e) = u_{B1}(x,e) - u_{B0}(x,e)
```

```math
\Delta_{12}(x,e) = u_{B2}(x,e) - u_{B1}(x,e)
```

因此我们的 supervision 不是“题目难度标签”，而是：

> **不同预算之间的边际收益标签**

#### 差异 C：论文主命题不同

对方可以自然地把论文写成：

> hidden representations encode difficulty, which can be used for more efficient adaptive inference

而我们的论文必须写成：

> 即使 hidden representations 在 source setting 下能预测 compute value，这种预算判断在分布偏移下仍然可能失真，因此必须显式建模 budget-decision reliability

这意味着我们论文真正要回答的是：

- 哪种预算判断是可迁移的？
- 哪种预算判断只是 source-specific artifact？
- 如何在高风险样本上避免错误的低预算决策？

### 1.4 一句话区分

最简洁、最有力的区分表述是：

> `The LLM Already Knows` studies difficulty estimation for efficient inference; we study whether a compute decision remains trustworthy under distribution shift.

---

## 2. 与 Thought Calibration 的本质差异

参考论文：

- Wu et al., *Thought Calibration: Efficient and Confident Test-Time Scaling*, EMNLP 2025  
  https://aclanthology.org/2025.emnlp-main.722/

### 2.1 对方的核心问题

从题目和摘要来看，对方的核心问题是：

> reasoning model 在“越想越多”的过程中，什么时候应该停止 thinking，以减少冗余推理成本，同时尽量不损失正确率。

该论文摘要中几个关键点非常明确：

- “reasoning models think for a long time before producing the final answer”
- “dynamically determines when to terminate the thinking process”
- 使用 “lightweight probes” 读取 hidden representations

所以它的本质是：

> **在 reasoning process 展开过程中做动态 stopping / halting**

### 2.2 我们的核心问题

我们的核心不是：

- 已经开始思考以后何时停

而是：

> 在昂贵 reasoning 开始之前，是否应该给当前 query 分配更高预算；如果环境变了，这个预算判断是否还值得相信。

### 2.3 关键差异维度

#### 差异 A：决策时机不同

- `Thought Calibration`
  - 决策发生在 reasoning / decoding 过程中
  - 本质是 process-aware stopping

- 我们
  - 决策发生在 `prefill-time`
  - 本质是 pre-reasoning budget allocation

这个差异很重要，因为它决定了方法的结构：

- 对方需要观察已经展开的 thought trajectory
- 我们刻意避免依赖 reasoning trace

#### 差异 B：控制对象不同

- `Thought Calibration`
  - 控制：什么时候终止 thinking

- 我们
  - 控制：一开始给哪个预算档位

在对方那里，主要对象是：

- stopping point
- token trajectory
- thought plateau

在我们这里，主要对象是：

- budget choice
- utility tradeoff
- decision reliability

#### 差异 C：OOD 的角色不同

`Thought Calibration` 确实会报告 OOD 结果，这一点不能忽视。

但它的主问题仍然是：

> 更有效率地做 test-time scaling

而 OOD 只是方法性能的一个额外观察维度，不是问题定义中心。

我们的情况完全相反：

> OOD / shift 不是附加实验，而是课题本身。

如果没有 shift 下的 policy failure，这篇文章的问题动机就站不住。

### 2.4 一句话区分

最简洁的区分表述是：

> `Thought Calibration` studies when to stop thinking during reasoning; we study whether a budget decision should be trusted before expensive reasoning starts, especially under shift.

---

## 3. 为什么主指标必须是 OOD regret，而不是 token saving

这是整个课题最关键的指标定位问题。

### 3.1 如果主指标是 token saving，会发生什么

如果把主指标写成：

- 平均 token 更少
- latency 更低
- 成本更低

那么你的论文会立刻退化成：

> 一篇普通的 efficiency / token-saving 论文

这样会带来两个问题：

1. **和拥挤赛道重新重合**
   - 读者会把你自动归类到 token efficiency / stopping / scaling compression 那条线

2. **主问题被错误衡量**
   - `token saving` 只衡量“少花了多少”
   - 却不直接衡量“预算决策是否正确”

### 3.2 token saving 不是预算决策正确性的直接指标

一个极端例子：

- 某个 policy 非常激进，经常选择最低预算
- token saving 非常漂亮
- 但在 shift 下大量出现本该选高预算却没选的错误

从资源角度看，这个 policy 很省。

但从研究问题角度看，它很差，因为它犯的是：

> **灾难性的 under-thinking error**

你的课题真正关心的是：

- 是否做出了对的预算选择
- 这个预算选择与 oracle 相差多远

这就要求用 regret。

### 3.3 regret 为什么更契合你的问题

定义：

```math
u_b(x,e) = y_b(x,e) - \lambda c_b(x,e)
```

```math
Regret(x,e) = \max_b u_b(x,e) - u_{\pi(x)}(x,e)
```

这个定义的优点是：

1. **同时考虑 accuracy 与 cost**
   - 不会只奖励更省
   - 也不会只奖励更准

2. **直接对应 budget decision quality**
   - 不是看最后平均 token，而是看是否选到了接近 oracle 的预算

3. **天然适合比较 policy**
   - 因为 regret 本质上就是 policy-level metric

### 3.4 为什么必须是 OOD regret，而不只是平均 regret

因为你的论文主问题是：

> **预算策略在分布偏移下是否仍然可靠**

如果只报 in-distribution regret：

- 你证明不了 shift-aware 的必要性
- 你只能证明自己是又一个 adaptive policy

而 `OOD regret` 直接回答：

- 当环境变了，policy 会不会做错预算选择？
- group-robust training 有没有用？
- risk-aware fallback 是否真的减少了高代价误判？

换句话说：

- `token saving` 回答的是“你省了多少”
- `OOD regret` 回答的是“你在新环境下的预算判断还准不准”

你的研究问题需要后者。

### 3.5 正确的指标层级

建议把指标层级写清楚：

#### 主指标

- `OOD regret`
- `worst-group regret`

#### 关键主结果图

- OOD `Accuracy-Cost Pareto frontier`

#### 次级辅助指标

- 平均 token saving
- latency
- router overhead
- average accuracy

### 3.6 最简洁的指标定位句

建议在论文里直接写：

> Since our goal is not merely to save tokens but to make reliable budget decisions under shift, our primary metric is OOD policy regret rather than token reduction alone.

---

## 4. 可直接写进论文的 positioning 段

下面这段话可以直接改写后用于论文引言或 related work：

> Closely related works estimate question difficulty or confidence from hidden representations to improve inference efficiency, or dynamically terminate reasoning once additional thoughts become redundant. In contrast, our goal is not to estimate difficulty or decide when to stop an ongoing reasoning trace. We study whether a budget decision itself remains reliable under distribution shift. Accordingly, we model the value of extra compute and the reliability of that value estimate, and evaluate policies primarily by OOD regret rather than token reduction alone.

---

## 5. 最终三句版本

如果只保留最短版本，可以写成：

1. **vs. The LLM Already Knows**
   - 他们研究 difficulty estimation；我们研究 shift-aware compute-value estimation。

2. **vs. Thought Calibration**
   - 他们研究 reasoning 过程中的 dynamic stopping；我们研究 reasoning 前的 robust budget allocation。

3. **vs. token-saving metrics**
   - 我们的主问题不是省多少 token，而是 shift 下预算决策是否可靠，因此主指标必须是 `OOD regret`。
