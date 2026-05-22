# 源-目标结构决定移位鲁棒的测试时计算：从统一路由到微量目标校准

## 摘要

自适应测试时计算通常被表述为一个统一路由问题：给定输入，系统决定是否触发链式思考、是否继续推理、是否使用更高计算预算，并期望同一个路由器能够跨提示词、任务域和模型家族稳定迁移。本文指出，当部署环境同时包含提示词移位、领域移位和模型移位时，这一抽象会掩盖一个更基础的结构性问题：不同源环境是否含有可迁移的计算信号，不同目标环境是否真的需要相同的推理预算。我们在由 GSM8K、MATH-500 及扩展推理任务构成的多环境评估中发现，源端的短链式思考环境携带关键的中间预算信号，而直接回答源环境几乎退化为低预算常数策略；目标端则分裂为 `b1-capture` 与 `b0-fallback` 两类，只有部分弱模型或特定任务能从短链式思考中获得正效用。

这种异质性导致统一策略付出可测量的混合惩罚。在 held-out 协议 `S2 -> T4+T6+T7` 上，最佳统一策略相对目标级 oracle split 损失 `0.026` utility 与 `0.026` regret，bootstrap 95% 置信区间均为 `[0.012, 0.040]` 且配对检验 `p<0.001`。在最小两策略池 `{always_b0, always_b1}` 上，mixed-target 协议的观测混合惩罚精确达到理论下界：`0.0237 = p δ_c`。基于这一结构，我们提出结构感知顺序校准（Structure-Aware Sequential Calibration, SASC）：只在 `{always_b0, always_b1}` 中选择，并用极少量目标标注样本判断目标属于哪一侧。仅使用 `k=8` 个目标校准样本，SASC 在 held-out 协议中相对同一两策略池内的最佳目标无关策略提升 `0.036` utility，并降低 `0.019` regret。

我们进一步分析为什么如此小的校准预算有效：在 canonical `b1-capture` 目标 T4 上，固定 margin 规则在 `k=8` 时有约 `72.7%` 检测功效，而标准单侧 z 检验仅有 `20.2%` 功效，并需要约 `129` 个样本才能达到 `90%` 功效。与此同时，label-free proxy 并非简单“噪声大”，而是存在结构性失败边界：跨预算分歧会在高分歧但两种预算都错的 `b0-fallback` 环境中误判；平均 token log-probability 在 5 个低准确率环境中全部偏向高预算，但其中 4 个环境真实效用差为负，说明该 proxy 在 accuracy-floor regime 中由生成熵差驱动，而非由答案正确性驱动。最后，在 GSM8K、MATH-500、StrategyQA、CommonsenseQA、BBH-4 以及 Qwen3-8B、Phi-4-mini、Gemma-3-4B 上的 broad benchmark 显示，没有任何方法是普适赢家；tiny calibration 获得最佳 macro utility，但 Short-CoT 的 macro regret 略低。同等 `k=8` target-label 预算的 `Target-Only Best Fixed Budget` 与 tiny calibration 在 `12/15` 个 case 上完全一致，进一步支持”最小结构修复”而非”统一强路由器”的论文主张。结合五环境低准确率鲁棒性 holdout（每环境 256 个样本，与主实验规模相同），双机制诊断在三项独立研究、两种评分规则下累计实现 **28/28** 正确分类，最强 headline 数字如此。

**关键词**：测试时计算；链式思考；自适应推理；源-目标迁移；目标校准；混合惩罚；推理预算。

## 1. 引言

大语言模型部署中的推理时间控制已经不再是边缘问题。实际系统常常允许用户或调度器控制直接回答、短链式思考、多轮投票、早停或更深推理。理想情况下，系统应当在“推理有用”时多花计算，在“推理无用或代价过高”时保持低成本。于是，一个自然研究方向是学习一个统一路由器：给定输入特征、模型置信度或中间状态，预测应该使用哪个推理预算。

然而，统一路由器假设在异质移位下并不总是成立。提示词变了，直接回答的行为会变；领域变了，短 CoT 是否足够解决问题会变；模型家族变了，`b0` 的基础准确率和 `b1` 的边际收益也会变。本文的核心观点是：shift-robust test-time compute 首先不是“学习一个更复杂的统一路由器”的问题，而是“识别源端是否有可迁移信号、目标端属于哪种预算机制”的问题。

我们从两个问题出发。第一，哪些源环境真的含有可迁移的计算信号？第二，在目标环境发生提示词、领域、模型移位后，目标的预算偏好是否仍可用一个统一策略表示？实验显示，答案是否定的。源端方面，直接回答源 `S1` 的 `b1` oracle rate 仅为 `q_S1=0.070`，几乎不能提供何时使用 `b1` 的区分信号，因此训练出的策略退化到 `always_b0`。短 CoT 源 `S2` 的 `q_S2=0.434` 更接近平衡，保留了可迁移的中间预算信号。目标端方面，只有 T4 是稳定的 `b1-capture` 目标，即 `b1` 的净效用高于 `b0`；T1、T2、T5、T6、T7 则处于 `b0-fallback` 一侧，额外推理的准确率收益不足以弥补成本。

目标异质性使统一迁移策略不可避免地付出混合惩罚。我们把混合惩罚定义为：同一候选策略族中，目标级 oracle split 的平均效用与最佳统一策略平均效用之间的差。若目标集合中存在正权重环境具有不同的最优策略，则“先按目标取最大再平均”和“先平均再取一个统一最大值”不再等价。这个差距不是训练不足造成的偶然误差，而是目标最优预算不一致带来的结构性代价。

基于这一诊断，本文提出一种刻意保持简单的修复方式：结构感知顺序校准。它不试图在每个 query 上学习复杂路由，而是在一个新目标环境上使用极少量校准样本，判断该目标整体更像 `b0-fallback` 还是 `b1-capture`。策略池只含两个常数策略：`always_b0` 与 `always_b1`。这种方法的比较对象也严格限制为同一个两策略池内的最佳目标无关选择，从而避免把 tiny calibration 与不公平的弱 baseline 相比。

本文的贡献如下。

1. 我们把源组成引入测试时计算迁移问题，证明当源环境的 `b1` oracle rate `q_S<0.5` 时，两策略池的经验最优会坍缩到 `b0`，并从实验上解释为什么 `S1-only` 弱而 `S2` 携带关键迁移信号。
2. 我们提出目标预算分类：`b1-capture` 与 `b0-fallback`，并给出 accuracy-ceiling bound：当 `α_e(b0) >= 1 - λ Δc` 时，目标必然是 `b0-fallback`。
3. 我们定义统一迁移的 mixture penalty，证明异质目标最优会导致正混合惩罚，并在最小两策略池中给出一侧坍缩情况下的可达下界。
4. 我们提出 Target Screening Protocol：先用 `b0` 准确率和成本阈值筛掉显然的 `b0-fallback` 目标，只对真正模糊的目标使用少量标注校准。
5. 我们提出 SASC，并说明 `k=8` 并非拍脑袋选择，而是由 T4 上的 margin detection power 支持。
6. 我们系统分析 label-free proxy 的边界，形式化并实验验证**命题（对数概率代理在准确率地板区失败，Proposition log-prob floor failure）**：mean-token log-probability 在 accuracy-floor regime 中因 b1/b0 的生成熵差系统性偏向 b1（5/5 环境 $\tilde\Delta^{\log}>0$），但 4/5 环境真实效用差为负，故 log-probability calibration 在该 regime 下构造性失败，而非随机失败。
7. 我们在五个数据集、三个现代开源模型上做 broad validation，并加入同等 `k=8` target-label 预算的公平 baseline，表明本文结论应被解读为“结构感知的小修复有效”，而不是“某个方法在所有指标上统治”。

## 2. 相关工作

**自适应测试时计算。** 近期工作表明，测试时计算扩展可能比单纯扩大参数更具成本效率。相关研究包括动态触发 CoT、推理深度控制、早停、自一致性投票以及置信度驱动的 refinement。这些方法通常以固定或相对同质的评估分布为核心，目标是学习更好的 compute decision。本文关注的问题不同：当提示词、任务域和模型同时发生移位时，目标集合本身可能不是一个同质群体；此时即使统一控制器在单分布内表现良好，也可能在异质目标集合上结构性失配。

**难度估计与隐状态 probe。** 另一类方法试图从 prompt 特征、hidden state 或模型内部信号预测题目难度和额外推理价值。这个视角隐含一个希望：模型自身早期状态已经包含“是否需要更多推理”的信息，因此一个统一 probe 或 gate 能广泛迁移。本文的证据表明，困难不只在于估计单个分布上的推理价值，还在于源-目标映射会改变。相同的 prompt-side cue 在不同目标类型下可能对应不同预算偏好。相比 learned confidence gate，本文的 accuracy-ceiling bound 只依赖可测的 `b0` 准确率和成本差，不需要额外训练一个置信度模型。

**推理效率与级联系统。** 成本感知部署、早退模型和模型级联表明，简单的低成本优先策略往往能获得强的质量-成本折中。本文的 tiny calibration 与这一方向精神相近，但粒度不同：我们不解决完整的 per-query cascade，也不声称给出最终部署系统，而是隔离一个迁移问题：当目标环境在预算偏好上异质时，需要多少目标侧证据才能选对一个简单常数策略？

**本文定位。** 现有工作多问“如何做更强的目标无关计算决策”。本文问的是“为什么目标无关迁移在异质目标集合中失败，以及暴露该失败模式后，最小的目标侧适应需要多大”。因此，本文的核心对象不是复杂 controller，而是源组成、目标分类、混合惩罚和小样本校准。

## 3. 问题设定

### 3.1 预算化推理

设推理预算集合为：

$$
\mathcal{C}=\{b_0,b_1,b_2\},
$$

其中 `b0` 表示直接回答，`b1` 表示短链式思考，`b2` 表示更昂贵的投票式高计算预算。对环境 `e` 中的输入 `x`，选择预算 `b` 会产生答案正确性：

$$
y(x,e,b)\in\{0,1\},
$$

以及推理成本 `c(x,e,b)`。本文使用统一效用：

$$
u(x,e,b)=y(x,e,b)-\lambda c(x,e,b),
$$

其中所有实验取 `λ=0.001`。单样本 oracle 预算定义为：

$$
b^*(x,e)=\arg\max_{b\in\mathcal{C}} u(x,e,b).
$$

给定策略 `π`，其单样本 regret 为：

$$
r(x,e;\pi)=\max_{b\in\mathcal{C}}u(x,e,b)-u(x,e,\pi(x,e)).
$$

所有主结果报告平均 utility 与平均 regret。Utility 越高越好，regret 越低越好。

### 3.2 源-目标迁移协议

我们将环境划分为源环境和目标环境。源环境用于训练或选择策略，目标环境仅用于评估。主实验包含 8 个环境：

| 类型 | 环境 | 描述 |
| --- | --- | --- |
| Source | S1 | GSM8K，direct prompt |
| Source | S2 | GSM8K，short-CoT prompt |
| Target | T1 | GSM8K，structured-CoT prompt shift |
| Target | T2 | MATH-500，domain shift |
| Target | T4 | Qwen2.5-3B direct target |
| Target | T5 | Qwen2.5-7B structured-CoT target |
| Target | T6 | Mistral-7B direct target |
| Target | T7 | Mistral-7B structured-CoT holdout |

主论文级实验使用平衡样本，每个环境 256 个样本。Mixed-target 协议训练于 `S1+S2`，测试于 `T1+T2+T4+T5+T6`。Held-out 协议训练于 `S2`，测试于 `T4+T6+T7`。

### 3.3 目标分类与混合惩罚

目标环境按照 `b1` 相对 `b0` 的平均效用差分类：

$$
\Delta u_e = U_e(\pi_{b1})-U_e(\pi_{b0}).
$$

若 `Δu_e>0`，称目标为 `b1-capture`；若 `Δu_e<0`，称目标为 `b0-fallback`。在当前主实验中，T4 是唯一稳定的 `b1-capture` 目标，其余目标更偏向保守低预算。

设 `π_uni` 为对整个目标集合只选一次的最佳统一策略，`π_split` 为允许每个目标环境单独选择最佳策略的 oracle split。定义 utility 混合惩罚：

$$
\Delta^{util}_{mix}
=
\mathbb{E}[u(x,e,\pi_{split})]
-
\mathbb{E}[u(x,e,\pi_{uni})].
$$

若该值为正，说明统一策略因为把异质目标当作一个群体而付出了结构性成本。

## 4. 理论分析

### 4.1 异质目标最优导致混合惩罚

设候选策略族为 `Π`，目标环境 `e` 的期望效用为：

$$
U_e(\pi)=\mathbb{E}_{x\sim e}[u(x,e,\pi)].
$$

若目标集合中存在正权重环境，它们在 `Π` 中的严格最优策略不完全相同，则：

$$
\sum_e w_e \max_{\pi\in\Pi} U_e(\pi)
>
\max_{\pi\in\Pi}\sum_e w_e U_e(\pi).
$$

这只是“max 与 average 不可交换”的直接结果，但它在测试时计算迁移中含义明确：只要 `b1-capture` 与 `b0-fallback` 目标共存，单一目标无关策略就不能同时匹配两类目标的最优预算。

在最小两策略池：

$$
\Pi_2=\{\pi_{b0},\pi_{b1}\}
$$

中，可以得到更具体的下界。令 `p` 为 `b1-capture` 目标比例，令：

$$
\delta_c =
\min_{e:U_e(\pi_{b1})>U_e(\pi_{b0})}
\left(U_e(\pi_{b1})-U_e(\pi_{b0})\right),
$$

$$
\delta_f =
\min_{e:U_e(\pi_{b0})>U_e(\pi_{b1})}
\left(U_e(\pi_{b0})-U_e(\pi_{b1})\right).
$$

若最佳目标无关策略为 `π_b0`，则：

$$
\Delta^{util}_{mix}\ge p\delta_c.
$$

若最佳目标无关策略为 `π_b1`，则：

$$
\Delta^{util}_{mix}\ge (1-p)\delta_f.
$$

实验中，mixed-target pool-2 协议满足 `p=0.200`，`δ_c=0.1184`，下界为 `0.0237`，观测值也正好为 `0.0237`。Held-out pool-2 协议中最佳统一策略为 `π_b1`，下界为 `(1-p)δ_f=0.0265`，观测混合惩罚为 `0.0316`。

### 4.2 源信号坍缩

令：

$$
q_S=\Pr_{x\sim S}[b^*(x,S)=b_1]
$$

表示源环境中 oracle 预算为 `b1` 的比例。在两策略池中，若 `q_S<0.5`，则源端经验最优倾向于 `π_b0`。更一般地，当 `q_S` 接近 0 时，源样本几乎不给出“何时使用 `b1`”的正例对比，复杂策略族也会被数据分布推向近似常数 `b0` 输出。

这解释了源组成实验：`S1` 的 `q_S1=0.070`，因此 `S1-only` 训练策略退化；`S2` 的 `q_S2=0.434`，保留了足够的 `b0/b1` 区分信号。因此，源环境不是越多越好，关键是源组成是否保留可迁移计算信号。

### 4.3 accuracy-ceiling bound

记环境 `e` 下预算 `b` 的准确率为 `α_e(b)`，`b0 -> b1` 平均成本增加为：

$$
\Delta c=\mathbb{E}[c(x,e,b_1)-c(x,e,b_0)].
$$

有：

$$
\Delta u(b_1-b_0)
=
\alpha_e(b_1)-\alpha_e(b_0)-\lambda\Delta c.
$$

又因为 `α_e(b1)<=1`，所以：

$$
\alpha_e(b_1)-\alpha_e(b_0)\le 1-\alpha_e(b_0).
$$

因此，当：

$$
\alpha_e(b_0)\ge 1-\lambda\Delta c
$$

时，必有 `Δu(b1-b0)<=0`，目标是 `b0-fallback`。在本文成本设置中，`λ=0.001`，GSM8K 上 `Δc≈96` tokens，因此理论阈值约为：

$$
\alpha^* = 1 - 0.001\times 96 \approx 0.904.
$$

这个 bound 是充分条件而非必要条件。它覆盖 accuracy-ceiling regime：当 `b0` 已经很准时，`b1` 最多只能纠正少量错误，不足以弥补成本。但 broad benchmark 还揭示了 accuracy-floor regime：某些 structured target 的 `α(b0)` 很低，但 `b1` 也没有足够准确率提升，因此仍为 `b0-fallback`。统一条件是：

$$
\Delta\alpha_e=\alpha_e(b_1)-\alpha_e(b_0)\le \lambda\Delta c.
$$

主实验 8 个环境、broad benchmark 15 个环境、额外低准确率 holdout 5 个环境合计 `28/28` 均被该通用条件正确分类。

## 5. 方法：结构感知顺序校准

### 5.1 固定 k 校准

SASC 的核心是非常小的目标侧校准。给定新目标环境中的 `k` 个标注校准样本，在两策略池：

$$
\{\texttt{always\_b0},\texttt{always\_b1}\}
$$

中选择校准效用更高的策略：

$$
\hat{\pi}_k
=
\arg\max_{\pi\in\{\pi_{b0},\pi_{b1}\}}
\frac{1}{k}\sum_{i=1}^{k}u(x_i,e,\pi).
$$

这不是为了在完整策略族中打败所有复杂路由器，而是为了验证：一旦目标分类结构被显式化，极少量目标证据是否足以超过同一小策略池内的最佳目标无关选择。

### 5.2 顺序停止

顺序版本在读取校准样本时累计 `b1` 相对 `b0` 的偏好信号 `s_i`。在 label-derived variant 中，`s_i` 为效用差或负 regret 差。设前 `t` 个样本的均值为 `\bar{s}_{1:t}`，标准误为 `SE(s_{1:t})`。规则要求最小样本数 `k_min=8`，之后若满足以下任一条件则停止：

$$
|\bar{s}_{1:t}|\ge \gamma
$$

或：

$$
\frac{|\bar{s}_{1:t}|}{SE(s_{1:t})}\ge 1.96.
$$

若停止时 `\bar{s}>0`，选择 `always_b1`；否则选择 `always_b0`。

### 5.3 Target Screening Protocol

本文最终建议的部署式协议分三步。

1. 估计目标环境的 `b0` 准确率 `α_e(b0)`。
2. 若 `α_e(b0) >= α^* = 1 - λΔc`，直接选择 `always_b0`，不消耗校准预算。
3. 若 `α_e(b0) < α^*`，再运行小样本 SASC，判断目标是否真正需要 `b1`。

该协议将明显 `b0-fallback` 的目标校准成本从 `k=8` 降为 0，并把标注预算留给真正模糊的目标。

## 6. 实验

### 6.1 主实验设置

主实验使用 GSM8K 与 MATH-500 构造源-目标移位，包含 direct、short-CoT、vote-based high-compute 三个预算。

**评分规则说明（Accuracy Scoring Convention）**：所有主实验和 broad benchmark 数字均使用 exact-match 评分——将模型提取的最终答案与金标准精确匹配。我们采用严格匹配而非宽松解析，以避免夸大 b1 的准确率增益。为了验证结论不依赖该选择，我们对低准确率 holdout（S2/T4/T6/T7/T8，每环境 256 例，与主实验相同规模）额外使用 parser-based loose accuracy（取生成文本中第一个数字值）重新评分：(i) 每个环境的两机制分类在两种规则下保持一致；(ii) mixture penalty 下界在两种规则下均精确等号成立（tightness=1.000x）；(iii) log-probability proxy 失败模式在两种规则下均保持。

表 1 给出两个 paper-grade 协议的主结果。

| Protocol | Method | Utility | Regret |
| --- | --- | ---: | ---: |
| Holdout | Best unified | -0.079 | 0.128 |
| Holdout | Oracle split | -0.054 | 0.103 |
| Holdout | SASC (`k=8`) | -0.061 | 0.110 |
| Mixed | Best unified | -0.076 | 0.104 |
| Mixed | Oracle split | -0.054 | 0.082 |
| Mixed | SASC (`k=8`) | -0.063 | 0.092 |

Held-out 协议中，SASC 已经恢复了相当一部分 unified 与 oracle split 之间的损失；mixed 协议中，SASC 也稳定改善了同一两策略池内的目标无关 baseline。

### 6.2 源组成

源组成实验显示，`S1-only` 是最弱设置。其机制不是样本数不足，而是 `S1` 中 `b1` oracle rate 太低，无法提供可迁移的 `b1` 选择信号。`S2-only` 和 `S1+S2` 更强，因为它们保留了来自短 CoT 源的正信号。结论不是“永远只用 S2”，而是源选择必须检查 `q_S` 是否足够接近可学习区间。

### 6.3 目标分类与混合惩罚

目标端表现出清晰分裂。T4 的 `b0` 准确率约为 `0.602`，模型较弱，短 CoT 能提供显著收益，因此是 `b1-capture`。T6 的 `b0` 准确率约为 `0.957`，已经接近 ceiling，额外推理不值得；T1、T2、T5、T7 也整体位于保守侧。

混合惩罚定量验证了统一迁移的结构性脆弱性。Held-out 协议上，target-wise oracle split 相比最佳 unified policy 提升 `0.026` utility 与 `0.026` regret，bootstrap 95% CI 为 `[0.012,0.040]`，配对检验 `p<0.001`。Mixed-target 协议中，utility/regret gap 均约 `0.023`。在最小 pool-2 中，mixed-target 的下界精确达到：`0.0237 = p δ_c`。

### 6.4 tiny calibration 与停止规则功效

在 held-out 协议中，`k=8` 的 SASC 相比同一两策略池内的最佳目标无关策略提升 `0.036` utility、降低 `0.019` regret；在 mixed-target 协议中，提升 `0.016` utility、降低 `0.005` regret。

为什么 `k=8` 足够？T4 上，单样本 utility difference 均值 `μ=0.118`，标准差 `σ=0.412`，信噪比仅为 `0.286`。若使用 margin threshold `τ=0.03`，则：

$$
\Pr(\bar{x}_8\ge 0.03)
=
\Phi\left(\frac{\mu-\tau}{\sigma/\sqrt{8}}\right)
=
\Phi(0.60)
\approx 0.727.
$$

bootstrap simulation 得到 `72.2%`，与解析值 `72.7%` 一致。相比之下，标准单侧 z 检验在 `k=8` 时功效只有 `20.2%`，要达到 `90%` 功效约需 `129` 个校准样本。说明本文的停止规则是适合 tiny-budget regime 的 liberal group-sequential test，而不是传统假设检验的低配替代。

### 6.5 proxy ablation 与 log-probability failure

Label-derived utility 和 negative-regret 信号能恢复主结果；cost-only、prompt-complexity、vote-agreement 等 label-free proxy 明显弱。关键是失败并非随机噪声。跨预算分歧 proxy 在“高分歧但两种预算都错”的 `b0-fallback` 目标上会系统失败：分歧代表的是“答案变了”，不代表“高预算修正了低预算”。

Log-probability proxy 的失败更强。低准确率 holdout 中 5 个环境的 mean `ΔLP` 全为正，但 4 个环境真实 mean `Δu` 为负。`lp_proxy` 在 5/5 环境中严格劣于 best unified。表 2 给出核心结果。

| Env | `α(b0)` | `α(b1)` | mean `ΔLP` | mean `Δu` | `lp_proxy` gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| S2 | 0.000 | 0.047 | +0.029 | -0.049 | -0.017 |
| T4 | 0.008 | 0.117 | +0.080 | +0.014 | -0.012 |
| T6 | 0.055 | 0.070 | +0.134 | -0.055 | -0.058 |
| T7 | 0.000 | 0.070 | +0.012 | -0.024 | -0.007 |
| T8 | 0.004 | 0.023 | +0.164 | -0.057 | -0.056 |

这说明 mean-token log-probability 受 `b1` 与 `b0` 的生成熵差影响，而非答案正确性影响。在 accuracy-floor regime 中，log-probability calibration 不是数据少导致不稳定，而是会收敛到错误方向。

### 6.6 broad benchmark 与公平 baseline

外部验证使用 GSM8K、MATH-500、StrategyQA、CommonsenseQA、BBH-4，模型包括 Qwen3-8B、Phi-4-mini、Gemma-3-4B。每个 dataset-model case 使用 32 个 held-out target examples，tiny calibration 使用 `k=8` 和 seeds `0..9`。表 3 给出宏平均。

| Method | Utility | Regret | Fallback-Safe | Capture-Rate |
| --- | ---: | ---: | ---: | ---: |
| Direct | -0.118 | 0.258 | 1.000 | 0.000 |
| Short-CoT | -0.006 | **0.146** | 0.000 | 1.000 |
| High-Compute | -0.293 | 0.433 | 0.000 | 1.000 |
| Difficulty Router | -0.103 | 0.243 | 0.697 | 0.310 |
| Confidence / Early-stop | -0.077 | 0.217 | 0.425 | 0.556 |
| Unified Value Transfer | -0.104 | 0.244 | 0.956 | 0.058 |
| Target-Only Best Fixed Budget | -0.005 | 0.149 | 0.267 | 0.733 |
| Ours: Tiny Calibration | **-0.003** | 0.148 | 0.287 | 0.713 |

该表有两个重要含义。第一，tiny calibration 的 macro utility 最好，但 Short-CoT 的 macro regret 略低，因此不能声称 universal winner。第二，同等 `k=8` target-label 预算的 `Target-Only Best Fixed Budget` 与 tiny calibration 几乎打平：`Ours` 的 macro utility/regret 为 `-0.0035/0.1477`，公平 baseline 为 `-0.0053/0.1495`；二者在 `12/15` 个 case 上完全一致，剩下差异仅来自 3-budget selector 偶尔选到 `b2`。这弥补了“baseline 不公平，因为 Ours 使用 target labels”的审稿风险，同时也把论文主张约束在合理范围：本文支持 minimal repair，不支持全指标统治叙事。

Broad benchmark 还显示两种 regime。所有 structured target 的 `α(b0)` 都很低，因此 accuracy-ceiling bound 不能直接筛掉它们；但 MATH-500 和部分 CommonsenseQA case 中，`b1` 的准确率提升仍低于成本阈值，属于 accuracy-floor 下的 `b0-fallback`。在 15 个 broad case 中，通用条件 `Δα <= λΔc` 全部正确分类；合并主实验和低准确率 holdout 后，总计 `28/28` 正确。

## 7. 讨论

本文结果改变了对自适应测试时计算的解释。若只看 unified router 的平均表现，很容易认为问题是“路由器还不够强”。但源组成和目标分类表明，问题更早发生：某些源根本没有提供可迁移的 `b1` 选择信号，某些目标则不应被强行纳入同一个预算偏好群体。统一路由器并非无用，但其有效性取决于源-目标结构是否匹配。

SASC 的价值也不在于复杂性，而在于它最小化了假设。它只问一个目标级问题：这个新环境整体更像 `b0-fallback` 还是 `b1-capture`？当多数目标只需常数策略时，试图做 per-query fine-grained routing 反而可能引入额外不稳定性。小样本校准的作用是把目标放回正确 regime，而不是学习一个完整决策边界。

同时，label-free 部署仍未解决。本文已经排除了两类自然 proxy 的简单版本：跨预算分歧和 log-probability。未来 proxy 需要能反映答案质量，而不能只反映生成长度、生成熵或答案是否改变。可行方向包括可验证子结论、检索支持的 answer checking、扰动提示词下的答案一致性，以及把 generation statistics 与 answer-quality proxy 做结构性校正。

## 8. 局限性

第一，主实验仍是受控三预算菜单，不能覆盖所有实际部署策略。第二，主实验目标环境数量有限，虽然 broad benchmark 增加了五个任务和三个模型家族，但这些 broad case 每个只有 32 个 held-out target examples，应被视为方向性验证而非精确 leaderboard。第三，SASC 当前依赖少量 target labels；对于完全无标签部署，本文只给出了失败边界而非完整替代方案。第四，本文的常数策略池有意简化，未来仍需研究“先做目标 screening，再条件性启用 per-instance router”的混合部署方式。

## 9. 结论

本文从 shift-robust 视角重新审视测试时计算。核心结论不是统一路由不可能，而是当源组成和目标异质性被忽略时，统一迁移会结构性脆弱。源端需要保留可迁移计算信号，目标端需要区分 `b1-capture` 与 `b0-fallback`。在这种结构下，统一策略会产生可测量的 mixture penalty；在最小两策略池中，该 penalty 甚至可以精确达到理论下界。

一旦承认这种结构，极小的目标侧校准就足以带来稳定收益。`k=8` 的 SASC 在主协议中显著改善同池目标无关 baseline，并由停止规则功效分析得到解释。Broad benchmark 与同预算公平 baseline 进一步表明，本文方法不是 universal winner，而是一个有力的 minimal repair：在异质部署中，与其盲目学习更强统一路由器，不如先识别源-目标结构，再用少量目标证据做明确校准。

## 参考文献说明

本中文稿为当前英文论文的中文重写版。引用体系沿用 `paper/references.bib`，包括 adaptive test-time compute、hidden-state probes、confidence-gated CoT、inference efficiency 与 routing/cascade 相关工作。若需要投稿级中文 LaTeX 版本，可将本文转换为 `ctexart` 或目标中文会议模板，并复用英文稿中的 BibTeX key。
