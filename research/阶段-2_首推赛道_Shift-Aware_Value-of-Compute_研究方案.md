# Research Proposal: Shift-Aware Value-of-Compute Prediction for Robust Test-Time Compute Allocation

- 日期：2026-03-23
- 上游输入：
  - `research/研究思路.md`
  - `research/阶段-1_文献防御与顶会故事线.md`
  - `research/阶段-1_参考文献表.md`
- 目标：把“首推赛道”正式化成一份可直接进入实验规划的方案，明确 `Problem Anchor + Method Thesis + Minimal Validation`

---

## 0. 一句话摘要

我们不再研究“如何更省 token”，也不再研究“如何预测题目难度”，而是研究：

> **在分布偏移下，额外 test-time compute 是否仍然值得。**

核心思想是：从 `prefill-time` 的内部表征中，直接预测不同推理预算的**边际效用**，并同时预测这个判断在当前样本上是否**可靠**。当模型对自己的预算判断不够可靠时，采用保守的预算分配策略，降低分布偏移下的错误省算力行为。

这条线的目标不是做一个在 IID 设置下最激进的省算力 router，而是做一个：

- **更稳**
- **更可迁移**
- **更低 regret**

的 test-time compute allocation policy。

---

## 1. Problem Anchor

### 1.1 Bottom-line Problem

现有的自适应推理方法大多默认：

- 模型已经学会了“什么时候该多想”
- 这个判断在测试分布变化后仍然可靠

但在实际使用中，推理预算策略会遭遇多种分布偏移：

- prompt 模板变化
- 题型变化
- benchmark 变化
- backbone 模型变化

**同一个在 source setting 下看起来很聪明的 budget policy，在 target setting 下可能系统性低估或高估额外 compute 的价值。**

因此本课题的底线问题不是“如何做自适应推理”本身，而是：

> **如何在分布偏移下，仍然稳定地决定一条 query 值不值得追加推理预算。**

### 1.2 Must-Solve Bottleneck

必须解决的瓶颈是：

> 当前 adaptive reasoning / adaptive scaling 方法大多只在固定环境中学习预算策略，却缺少对“预算判断何时失灵”的建模，因此一旦环境变化，就会出现不可控的 under-thinking 或 over-thinking。

更具体地说，现有方法通常没有同时解决下面两个问题：

1. **Value prediction**
   - 额外 compute 到底有没有边际收益？

2. **Reliability prediction**
   - 当前这个“收益判断”本身靠不靠谱？

没有第二项，第一项在 OOD 下就不稳。

### 1.3 Non-Goals

本课题明确**不做**以下事情：

- 不提出新的 base LLM / backbone 架构
- 不研究 token compression / KV cache compression / speculative decoding
- 不把“更短的推理链”本身当成主贡献
- 不把 generic difficulty estimation 作为论文主问题
- 不做复杂 RL 系统或大规模 process reward model 训练
- 不追求大而全 benchmark，而追求一个小而硬的 claim-driven 验证闭环

### 1.4 Constraints

- 硬件约束：单张 `24GB RTX 3090`
- 模型规模：优先 `7B-8B` 开源模型
- 研究方式：单人可执行、低额外训练成本
- 方法约束：
  - backbone 尽量冻结
  - 新增 trainable component 尽量不超过 2 个
  - 不依赖 reasoning trace 内部的复杂二次分析
- 实验约束：
  - 先做 text-only reasoning
  - 优先做 `prefill-time` 决策
  - 用最少实验验证最关键 claim

### 1.5 Success Condition

这个课题成立的最低标准是：

1. 在 source setting 下，方法能形成明显优于固定预算 baseline 的 `accuracy-compute` tradeoff。
2. 在至少两类分布偏移下，方法的 policy regret 明显低于：
   - 普通 IID 训练的 budget router
   - difficulty-based budget router
   - 无 risk-aware fallback 的 value-only router
3. router 自身成本足够低，不能用更复杂的 controller 换来微弱收益。
4. 结果能支撑一个清楚的论文叙事：
   - **问题不是“自适应推理有没有用”**
   - **问题是“预算策略在 shift 下为什么失灵，以及如何稳住它”**

---

## 2. Why This Route

### 2.1 为什么这条线比原始版本更强

原始版本的危险在于，它很像：

- hidden-state difficulty estimation
- adaptive CoT trigger
- efficient test-time scaling

这些方向在 `2025-2026` 已经明显拥挤。

而这里的新切口是：

> **把问题重心从“预算本身”转移到“预算策略在 shift 下的可靠性”。**

这会自然引出一个更有研究味的问题：

> 同样的 internal signal，为什么在某些环境里可以正确判断 compute value，在另一些环境里却会系统性误判？

### 2.2 这条线和拥挤赛道的边界

本方案与邻近方向的区别如下：

1. 相比 `difficulty estimation`
   - 我们预测的是 `value-of-compute`
   - 不是静态难度

2. 相比 `early stopping`
   - 我们研究的是预算分配策略在 shift 下是否可靠
   - 不是仅仅在单环境里更早停

3. 相比 `token efficiency`
   - 我们不把“更少 token”视为主要贡献
   - 我们把“更低 OOD regret”视为主要贡献

4. 相比 `generic uncertainty`
   - 我们不是问“答案是否不确定”
   - 而是问“预算判断是否不确定”

---

## 3. Technical Gap

### 3.1 Current Pipeline Failure Point

当前主流 adaptive reasoning 管线通常有如下结构：

1. 从问题输入或早期 hidden states 提取信号
2. 学一个 router / scorer / policy
3. 根据得分决定：
   - 直接答
   - CoT
   - 多样本推理
   - 是否早停

问题在于：**这个 pipeline 默认训练分布和测试分布足够一致。**

一旦环境变化：

- prompt wording 变化
- 输出格式变化
- domain 变化
- backbone 变化

模型可能仍然给出一个看似高置信的预算判断，但这个判断的语义已经漂移。

### 3.2 Why Naive Fixes Are Insufficient

几个直觉上常见的修补方案都不够：

1. **直接训练更大的 router**
   - 会提高复杂度
   - 但不能保证更可迁移

2. **加入更多训练数据**
   - 单人低算力条件下不可无限扩展
   - 而且更多 IID 数据不等于更强 shift robustness

3. **使用更复杂的 reasoning feature**
   - 会让方法更像 process supervision / verifier / PRM
   - 进入更拥挤、成本更高的赛道

4. **做后验校准**
   - 可以缓解概率输出偏差
   - 但不足以解决“预算语义漂移”本身

### 3.3 Smallest Adequate Intervention

最小足够干预应该满足两点：

1. 仍然使用**便宜的 prefill-time 表征**
2. 在 value prediction 之外，额外学习**budget-decision reliability**

因此，本课题的最小方法不是大改模型，而是：

- 一个 **Value Head**
- 一个 **Shift-Risk Head**
- 一个 **Conservative Allocation Rule**

---

## 4. Method Thesis

### 4.1 One-Sentence Thesis

> 从 `prefill-time` 表征中，可以同时预测不同推理预算的期望效用以及该判断在当前样本上的失效风险；利用这种“双头估计”，可以在分布偏移下实现比现有 adaptive reasoning policy 更低 regret 的 test-time compute allocation。

### 4.2 Dominant Contribution

主贡献只有一个：

> **Shift-aware value-of-compute prediction**

即：预算决策不再只看“哪个预算看起来最好”，还要看“这个判断现在值不值得信”。

### 4.3 Optional Supporting Contribution

可有可无、但很自然的 supporting contribution：

> 一个 `OOD compute policy evaluation` 协议，使用 `utility`, `policy regret`, `budget calibration` 来评价预算策略，而不仅是 accuracy 和平均 token。

### 4.4 Explicit Non-Contributions

- 不声称首次提出 adaptive test-time compute
- 不声称首次发现 hidden states 编码难度或不确定性
- 不声称在所有分布偏移下都鲁棒
- 不声称需要复杂的 RL 或 verifier 才能实现该方法

---

## 5. Proposed Method

## 5.1 Complexity Budget

- **Frozen / reused backbone**
  - `Llama-3-8B-Instruct` 或同级开源模型

- **New trainable components**
  1. `Value Head`
  2. `Shift-Risk Head`

- **Tempting additions intentionally not used**
  - 不加大型 verifier
  - 不加 process reward model
  - 不做长 reasoning trace token-level critic
  - 不做 RLHF / RLAIF
  - 不设计复杂 multi-agent 推理链

整体原则：

> backbone 冻结，新增模块尽量小，让论文的 novelty 集中在“问题定义 + 策略稳定性”上，而不是模块堆砌。

---

## 5.2 Budget Ladder Definition

为了让问题明确定义，先固定预算阶梯。

建议初版采用三档：

- `B0: Cheap`
  - Direct answer
  - `max_new_tokens = 32`
  - 无 CoT

- `B1: Medium`
  - Short CoT
  - `max_new_tokens = 128`
  - 单次采样

- `B2: Expensive`
  - Self-consistency / Best-of-N
  - `N = 4`
  - 每次 `max_new_tokens = 128`
  - 多样本聚合得到最终答案

说明：

- 初版不建议直接上 `N = 8`
- 因为 proposal 的重点不是把预算推到极限，而是验证 `shift-aware policy`
- `B0/B1/B2` 足够形成清晰的边际收益结构

定义每个预算的真实成本：

- `c(B0), c(B1), c(B2)`

成本同时记录三种版本：

1. 生成 token 数
2. wall-clock latency
3. 近似 FLOPs 或 standardized cost proxy

论文主结果可以先用 `normalized cost`，附录再给 latency / FLOPs。

---

## 5.3 Environment Definition

本课题的关键在于“分布偏移”，因此需要显式定义 environment。

令一个 environment 为：

> `e = (model, prompt_template, domain, answer_format)`

具体示例：

- `model`
  - `Llama-3-8B-Instruct`
  - `Qwen2.5-7B-Instruct`

- `prompt_template`
  - Direct QA
  - Concise reasoning
  - Standard CoT
  - Format-constrained answer

- `domain`
  - GSM8K-style arithmetic
  - BBH symbolic / logical subset
  - MATH-500 style math reasoning

- `answer_format`
  - final answer only
  - boxed answer
  - short rationale + answer

这样，预算策略的鲁棒性就不再是模糊概念，而是：

> 是否能在 environment 变化后保持低 regret。

---

## 5.4 Representation Design

对每个 query `x`，在 `prefill-time` 提取一个紧凑表示 `z(x)`。

建议特征由三部分组成：

1. **Backbone hidden representation**
   - 取最后 token 的 hidden state
   - 不只取最后一层，建议拼接 3-4 个层位
   - 例如：`[layer 8, layer 16, layer 24, layer last]`

2. **Cheap uncertainty features**
   - 末位置 logit entropy
   - top-1 / top-2 margin
   - prompt length
   - question type marker（若可自动抽取）

3. **Environment metadata embedding**
   - 训练时可用 environment ID
   - 推理时不直接依赖目标 environment 的标签
   - 主要用于训练阶段建模 shift source

最终表示：

```text
z = concat(hidden_multilayer, entropy_features, prompt_stats)
```

设计原则：

- 不读 reasoning trace
- 不做中间 token 级复杂分析
- 保持 prefill-only

这样既便宜，也能与 `Thought Calibration` / `REFRAIN` 这类 reasoning-process 方法拉开结构差异。

---

## 5.5 Core Outputs

模型输出两个量：

### A. Value Head

预测各预算的期望效用：

```math
\hat{u}_b(x) = V_\theta(z(x), b), \quad b \in \{B0, B1, B2\}
```

其中每个预算的真实效用定义为：

```math
u_b(x,e) = y_b(x,e) - \lambda \cdot \tilde{c}_b(x,e)
```

- `y_b(x,e) ∈ {0,1}`：预算 `b` 下该样本是否答对
- `\tilde{c}_b`：标准化后的成本
- `\lambda`：成本权重

这里的核心不是“哪个预算最可能正确”，而是：

> **哪个预算的 accuracy gain 值得它的额外成本。**

### B. Shift-Risk Head

预测当前 `value prediction` 的失效风险：

```math
\hat{r}(x) = R_\phi(z(x)) \in [0,1]
```

这个 `risk` 不是答案不确定性，而是：

> **预算判断在当前样本上可能不可靠的风险。**

---

## 5.6 Supervision Targets

### Target 1: Utility Target

对于每个 `(x, e, b)`，运行固定预算并计算：

```math
u_b(x,e) = y_b(x,e) - \lambda \cdot \tilde{c}_b(x,e)
```

然后得到 oracle budget：

```math
b^*(x,e) = \arg\max_b u_b(x,e)
```

### Target 2: Margin Target

为了让模型学会“额外 compute 的边际收益”，再定义：

```math
\Delta_{01}(x,e) = u_{B1}(x,e) - u_{B0}(x,e)
```

```math
\Delta_{12}(x,e) = u_{B2}(x,e) - u_{B1}(x,e)
```

这两个 margin 比单一 best-budget label 更有信息量，因为它们直接表示：

- 从 `B0 -> B1` 是否值得升级
- 从 `B1 -> B2` 是否值得升级

### Target 3: Risk Target

风险头的监督可定义为：

```math
\rho(x,e) = \mathbb{1}[ \text{predicted budget incurs high regret under environment shift} ]
```

更具体地，训练阶段可以把下列事件视为高风险样本：

- 预算预测在不同 source environments 间高度不一致
- value prediction margin 很小且经常翻转
- 在 held-out environment 上产生高 regret

这使得 risk head 不是抽象 confidence，而是直接对应：

> “这类样本的预算决策容易在 shift 下出错。”

---

## 5.7 Loss Design

建议总损失为：

```math
\mathcal{L} = \mathcal{L}_{value} + \alpha \mathcal{L}_{margin} + \beta \mathcal{L}_{group} + \gamma \mathcal{L}_{risk}
```

### 1. Value Regression Loss

让 `Value Head` 拟合各预算效用：

```math
\mathcal{L}_{value} = \sum_b \| \hat{u}_b(x) - u_b(x,e) \|_2^2
```

### 2. Margin Ranking Loss

保证预算升级的相对顺序被学到：

```math
\mathcal{L}_{margin} = \ell(\hat{\Delta}_{01}, \Delta_{01}) + \ell(\hat{\Delta}_{12}, \Delta_{12})
```

其中 `\ell` 可以用 regression loss 或 pairwise ranking loss。

### 3. Group-Robust Loss

这是本方案区别于普通 value router 的关键项。

把不同 environment 视为 group，优化最差 group 的 value error 或 policy regret：

```math
\mathcal{L}_{group} = \max_{e \in \mathcal{E}_{train}} \mathbb{E}_{x \sim e}[\ell_{value}(x,e)]
```

或者使用 `Group DRO` 的加权形式。

其作用不是追求所有 group 全部一样，而是：

> **避免 router 只记住某些 source environment 下的快捷信号。**

### 4. Risk Loss

训练 `Shift-Risk Head` 识别高风险预算判断：

```math
\mathcal{L}_{risk} = \text{BCE}(\hat{r}(x), \rho(x,e))
```

---

## 5.8 Inference Policy

推理时采用一个简单但保守的策略。

### Step 1: Prefill feature extraction

从输入 query 提取 `z(x)`。

### Step 2: Predict utility and risk

计算：

- `\hat{u}_{B0}, \hat{u}_{B1}, \hat{u}_{B2}`
- `\hat{r}`

### Step 3: Choose budget with conservative fallback

先取 value-optimal 预算：

```math
\hat{b} = \arg\max_b \hat{u}_b
```

然后根据 `risk` 进行修正。

建议初版使用下面的规则：

1. 若 `\hat{r} < \tau`
   - 直接执行 `\hat{b}`

2. 若 `\hat{r} \ge \tau`
   - 不允许选择最激进的省算力决策
   - 如果 `\hat{u}_{B2} - \hat{u}_{B1}` 明显为正，则选 `B2`
   - 否则退回 `B1`

直观解释：

- 高风险时，不轻易选择 `B0`
- 但也不是无脑上最高预算
- 而是采用一个“稳妥但不浪费”的 fallback

这个策略的好处是：

- 简单
- 易解释
- 与“安全预算分配”叙事自然兼容

---

## 5.9 Why This Mechanism Stays Small

这个方法刻意保持小：

- backbone 冻结
- controller 很小
- 不读 reasoning trace
- 不做 verifier / reward model / extra generation
- 决策发生在 reasoning 前

这让贡献集中在：

1. **问题定义**
2. **shift-aware supervision**
3. **risk-aware policy**

而不是复杂系统工程。

---

## 5.10 Failure Modes and Diagnostics

### Failure Mode 1: 学到的是 source-specific prompt artifact

表现：

- source 上效果很好
- unseen prompt template 上崩

诊断：

- 按 prompt group 报告 worst-group regret
- 看 feature attribution 是否主要依赖模板长度、格式词等表面信号

### Failure Mode 2: Value target 噪声过大

表现：

- 同一预算在不同采样下波动大
- `B2` 标签不稳定

诊断：

- 对部分样本重复运行 `B2`
- 测量 utility label variance

缓解：

- 初版采用 `N=4`
- 对边际收益非常接近 0 的样本降权

### Failure Mode 3: Risk head 变成弱版 difficulty predictor

表现：

- risk 高只是因为题目难
- 而不是因为 budget 判断容易在 shift 下失灵

诊断：

- 分离“高难但稳定”和“中等难但不稳定”的样本
- 比较 risk 与 difficulty 的相关性是否过高

### Failure Mode 4: Conservative fallback 过于保守

表现：

- regret 降了
- 但平均成本大幅上升

诊断：

- 报告 under-allocation 与 over-allocation 的分解统计
- 比较 `B1 fallback` 与 `always-B1` 的差距

---

## 6. Claim-Driven Minimal Validation

本 proposal 只设计最小但足够有力的验证，不做 benchmark 堆砌。

## Claim 1

### Claim

`Value-of-compute` supervision 比 `difficulty` supervision 更适合预算分配。

### Minimal Experiment

在同一 source environment 上比较三类策略：

1. difficulty-based router
2. value-only router
3. shift-aware value router（我们的完整方法）

### Baselines / Ablations

- Fixed `B0`
- Fixed `B1`
- Fixed `B2`
- Difficulty target
- Value target without group-robust training
- Value target + group-robust training

### Metric

- `accuracy`
- `normalized cost`
- `Pareto frontier`
- `policy regret`

### Expected Evidence

如果方法成立，应看到：

- value-based router 的 Pareto 优于 difficulty-based router
- 在相似成本下，value-based router 更接近 oracle budget

---

## Claim 2

### Claim

在分布偏移下，普通 adaptive policy 的预算判断会明显失灵，而 shift-aware training 可以显著降低这种失灵。

### Minimal Experiment

训练于 source environments，测试于三类 shift：

1. **Prompt shift**
   - unseen prompt template

2. **Domain shift**
   - unseen reasoning dataset / task family

3. **Model shift**
   - 在 `Llama-3-8B` 上训练的 policy，迁移到 `Qwen2.5-7B/8B`

### Baselines / Ablations

- IID-trained value router
- difficulty router
- ours w/o `L_group`
- ours full

### Metric

- `policy regret`
- `OOD Pareto frontier`
- `under-allocation rate`
- `worst-group regret`

### Expected Evidence

如果方法成立，应看到：

- OOD 下普通 router 的 regret 上升明显
- 加入 group-robust training 后，worst-group regret 明显下降

---

## Claim 3

### Claim

显式建模 budget-decision risk，并在高风险样本上采用保守 fallback，可以减少灾难性的低预算误判。

### Minimal Experiment

比较：

1. value-only policy
2. value + naive threshold
3. value + risk-aware conservative fallback（ours）

### Metric

- `catastrophic under-thinking rate`
  - oracle 推荐 `B2`，但 policy 选 `B0/B1`
- `mean regret`
- `budget calibration ECE`
- `cost increase over value-only policy`

### Expected Evidence

如果方法成立，应看到：

- full policy 显著降低 catastrophic under-thinking
- 额外成本增加有限
- 预算选择的校准更好

---

## 7. Recommended Experimental Scope

### 7.1 Source Training Scope

为保证单人可执行，建议初版训练只用：

- `GSM8K` train subset
- `BBH` 中 2-3 个推理子任务
- 2-3 种 prompt templates

总样本量建议：

- `3k - 6k` queries

这已经足够训练一个小 controller，不需要一开始就做超大规模。

### 7.2 Target Evaluation Scope

目标测试集建议控制为：

- `GSM8K` held-out
- `MATH-500`
- `BBH` unseen subset
- `Qwen2.5-7B/8B` cross-model transfer

### 7.3 Why This Scope Is Enough

因为本论文要证明的不是：

- “在所有 benchmark 上都最强”

而是：

- “compute policy 在 shift 下会失灵”
- “这种失灵可以被显式建模并显著缓解”

---

## 8. Experiment Handoff Inputs

### Must-Prove Claims

1. 预算问题应建模为 `value-of-compute`，不是 difficulty
2. shift-aware training 能降低 OOD regret
3. risk-aware fallback 能减少灾难性 under-thinking

### Must-Run Ablations

1. no `L_group`
2. no `Risk Head`
3. difficulty target instead of value target
4. only hidden-state features vs hidden-state + cheap uncertainty features

### Critical Metrics

- `policy regret`
- `accuracy-cost Pareto frontier`
- `worst-group regret`
- `budget calibration ECE`
- `under-thinking / over-thinking decomposition`

### Highest-Risk Assumptions

1. prefill-time 特征确实含有跨环境可迁移的 compute-value 信号
2. environment split 设计足够代表真实 shift
3. risk head 能学到“budget instability”而不是难度本身

---

## 9. Compute and Timeline Estimate

## 9.1 Estimated Compute

在 `3090 + 8B` 条件下，建议先做 pilot 规模。

粗略估算：

1. **预算标注数据生成**
   - `3k - 6k` queries
   - 每题运行 `B0/B1/B2`
   - 预计 `120 - 250 GPU-hours`

2. **feature extraction**
   - 只存 multi-layer last-token hidden states
   - 预计 `< 20 GPU-hours`

3. **controller training**
   - 小 MLP
   - `1 GPU-hour` 以内

4. **evaluation**
   - 预计 `40 - 100 GPU-hours`

总预算仍然比训练新模型或 PRM 小很多。

## 9.2 Storage Estimate

如果只存：

- 少量层的 last-token hidden states
- 少量 cheap metadata
- utility / cost labels

则存储规模应保持在数 GB 到十几 GB，而不是几十 GB。

必须避免：

- 存整段 sequence 的全层 hidden states
- 存所有采样轨迹的 full token activations

## 9.3 Suggested Timeline

### Week 1

- 固定预算阶梯
- 固定 source / target environments
- 跑通 `B0/B1/B2` 标注脚本

### Week 2

- 提取 prefill features
- 训练 value-only router
- 做第一轮 source / OOD 对比

### Week 3

- 加入 group-robust training
- 加入 risk head
- 做 policy regret 分析

### Week 4

- failure analysis
- calibration
- 写论文主图和表

---

## 10. Paper Positioning

## 10.1 Canonical Positioning Sentence

建议论文中的 canonical positioning 写成：

> Existing adaptive reasoning policies largely optimize compute allocation in-distribution. We instead study whether a budget decision remains reliable under distribution shift, and propose a shift-aware value-of-compute policy that reduces regret when prompts, domains, or backbones change.

## 10.2 Suggested Title Directions

1. `Beyond Difficulty: Shift-Aware Value-of-Compute Prediction for Test-Time Scaling`
2. `Robust Test-Time Compute Allocation Under Distribution Shift`
3. `When Should a Reasoning Policy Trust Itself? Shift-Aware Compute Allocation for LLMs`

## 10.3 Strongest Novelty Sentence

整篇论文最值得守住的一句话是：

> 我们研究的不是“哪道题更难”，而是“哪一次预算判断在分布偏移下仍然可信”。

---

## 11. Final Proposal Snapshot

### Problem

预算分配策略在分布偏移下会失灵，导致 adaptive reasoning policy 出现不可控 regret。

### Method

用 `prefill-time` 表征同时预测：

1. 各预算的 `value-of-compute`
2. 当前预算判断的 `shift risk`

并在高风险样本上采用保守 fallback。

### Validation

最小闭环只验证三件事：

1. value target 优于 difficulty target
2. shift-aware training 降低 OOD regret
3. risk-aware fallback 降低灾难性 under-thinking

### Why This Proposal Is Worth Doing

这条线：

- 避开了最拥挤的 token efficiency 主赛道
- 不需要大规模新训练
- 有清晰的问题定义
- 有明确、单一、可 defend 的贡献
- 很适合单人 + 单卡推进

---

## 12. Suggested Next Step

下一步不应直接写论文，而应进入：

> **阶段 3：把本 proposal 转成详细 experiment roadmap**

推荐输出一个新的实验计划文件，内容包括：

- 数据与 environment 划分
- 预算标注协议
- feature extraction 方案
- value / risk head 实现细节
- 评测脚本与主要图表设计

也就是把这个 proposal 交接给 `experiment-plan` 风格的文档。
