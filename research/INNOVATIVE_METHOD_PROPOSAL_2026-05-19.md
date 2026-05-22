# 更具创新性的方法方案：TACIT

Date: 2026-05-19

Working title: **TACIT: Target-Adaptive Counterfactual Inference for Test-Time Compute**

Scope: 本文档针对当前论文的核心创新性不足提出一个更强的方法方向。目标不是再做一个普通 difficulty router，而是把论文已经发现的“target structure under shift”变成一个可学习、可主动识别、可带风险控制的核心方法。

## 1. 背景判断

近期 test-time compute / routing 方向已经很拥挤：

- `Reasoning on a Budget` 将 controllable / adaptive TTC 做成系统综述，说明 fixed-budget 与 dynamic adaptiveness 已经是成熟问题空间。
- `BEST-Route` 已经根据 query difficulty 与 quality threshold 同时选择模型和采样数量，属于很强的 routing baseline。
- `The Art of Scaling Test-Time Compute` 强调没有单一 TTS 策略普适最优，策略效果与模型类型、难度、trace pattern、预算有关。
- `ORCA` 一类 conformal reasoning calibration 方法已经开始把 uncertainty / risk control 引入 test-time reasoning。

因此，本文如果只提出“再训练一个 router”或“再做一个 tiny validation selector”，创新性仍然不够。更有希望的突破口是：

> 不直接学习 universal router，而是学习并主动识别 target 的 latent compute-response structure。

也就是说，论文的核心问题应该从：

```text
Which budget should this example use?
```

升级为：

```text
What kind of target environment am I in, and how much evidence is worth spending before routing compute?
```

## 2. 核心方法：TACIT

TACIT = **Target-Adaptive Counterfactual Inference for Test-Time Compute**。

一句话概括：

> TACIT 先用 unlabeled multi-budget traces 构造 target fingerprint，再用极少量主动选择的 labeled anchors 更新 target-type posterior，最后用风险控制的 utility lower bound 做 compute routing。

它相比当前 SASC 的关键区别：

| 当前 SASC | TACIT |
|---|---|
| 随机抽 `k` 个 target labels | 主动选择最有信息量的 anchor labels |
| 只在 `always_b0` / `always_b1` 间做选择 | 先推断 target latent type，再决定是否统一预算、分簇预算、或继续采样 |
| label-free proxy 失败后只能当 limitation | 把 proxy failure 分解成 latent components，并用少量 labels 消歧 |
| 主要是 empirical selector | 可以形成方法、理论和实验三位一体的贡献 |

## 3. 方法模块

### 3.1 Counterfactual Budget Fingerprint

对每个 target environment，先取一批 unlabeled target prompts。对每个 prompt 运行多个预算，例如：

```text
b0 = direct answer
b1 = short-CoT
b2 = longer-CoT / self-consistency / best-of-n
```

然后构造 budget response graph：

- node: `answer(b0)`, `answer(b1)`, `answer(b2)`
- edge: budget 增加导致的 answer transition
- trace features:
  - `d01`: `b0` 与 `b1` 答案是否不同
  - `d12`: `b1` 与 `b2` 答案是否不同
  - answer cluster count
  - vote margin / self-consistency margin
  - logprob gap
  - token entropy gap
  - rationale length jump
  - parse failure rate
  - contradiction / answer flip rate

这些 feature 不直接当成单一 proxy，因为现有论文已经证明单一 disagreement / logprob proxy 会失败。TACIT 把它们当成 **target fingerprint**，用于推断 latent target type。

### 3.2 Latent Target-Type Posterior

定义 target latent type：

```text
z ∈ {
  capture,          # b1/b2 真正提升正确率，值得多算
  fallback_floor,   # 多算只产生不同错答或更贵错答，b0 更优
  boundary,         # 接近 lambda_flip，取决于 cost preference
  overthinking,     # 更长推理反而降低正确率
  heterogeneous     # target 内部有多个子簇，不应统一预算
}
```

目标是估计：

```text
p(z | F_U, S)
```

其中 `F_U` 是 unlabeled budget fingerprint，`S` 是 source-side prior。这个 posterior 不要求一开始完全准确，它只需要指出“哪里不确定、哪里值得花 label”。

可实现方式从简单到复杂：

1. **Empirical Bayes mixture model**：用已有 source / target 环境的 fingerprint 与真实 `Delta u` 拟合混合分布。
2. **Conformal quantile regressor**：预测 `Delta u` 的区间，而不是点估计。
3. **Hierarchical Bayesian model**：把 target 看成环境层随机变量，example 是环境内样本。

最现实的第一版建议用方案 1 + 简单 conformal interval，足够写成方法，不会过度工程化。

### 3.3 Active Utility Anchors

当前 SASC 随机抽 target examples 做 calibration。TACIT 改成主动选择 labels：

```text
x* = argmax_x E[regret reduction | label(x, b0), label(x, b1)]
```

直觉上优先标注：

- `b0` 与 `b1` 答案不同，但 fingerprint 无法判断是 helpful revision 还是 harmful/wrong flip 的样本；
- 位于 answer clusters 中心的代表样本；
- posterior sign entropy 最高的样本；
- 能区分 `capture` 与 `fallback_floor` 的样本；
- 若 target 内部疑似 heterogeneous，则每个 cluster 至少选一个 anchor。

这样 tiny labels 就不再是普通 validation set，而是一个 **target-structure experiment**。

### 3.4 Risk-Controlled Compute Routing

对每个 target 或 target cluster，估计 utility gap：

```text
Delta u = u(b1) - u(b0)
```

TACIT 不用点估计直接决策，而用 conservative rule：

```text
choose b1 if LCB_eta(Delta u) > 0
choose b0 if UCB_eta(Delta u) <= 0
request more evidence / use b2 only if expected value of information exceeds cost
```

这让方法天然连接到 conformal / risk-control 文献，同时避免在 fallback-floor 环境中过度升级预算。

### 3.5 Cluster-Level Routing

如果 target posterior 显示环境内部不是单一类型，而是 heterogeneous，TACIT 不强行选一个 unified budget。它先按 fingerprint 对 examples 聚类，再对 cluster 做 posterior update：

```text
cluster A: capture -> b1
cluster B: fallback_floor -> b0
cluster C: boundary -> more evidence or conservative b0
```

这是比当前 paper 更进一步的地方：当前结论主要是“target-level calibration beats unified transfer”；TACIT 可以提出“target 内部也可能有 mixture penalty，因此 router 应先识别 target structure 再分配 compute”。

## 4. 为什么这比当前方法更创新

### 4.1 它把 negative proxy results 转化成方法动机

当前论文证明 disagreement / logprob 等 proxy 会失败。TACIT 的观点是：proxy 失败不是因为 proxy 没用，而是因为它们混合了多个 latent components：

```text
disagreement = helpful_revision + harmful_regression + wrong_answer_instability
```

TACIT 的创新在于：不用单一 proxy 做决策，而是用 counterfactual traces 推断这些 latent components，并用主动 labels 消歧。

### 4.2 它比 SASC 有真正的算法结构

SASC 是 tiny labeled selection；TACIT 是：

```text
unlabeled fingerprint -> latent target posterior -> active anchor selection -> risk-controlled routing
```

这条 pipeline 更像一个完整方法，也更容易形成 paper contribution。

### 4.3 它能回应“方法太简单”的审稿风险

审稿人如果质疑 SASC 太像 validation set selection，TACIT 可以回答：

> The labels are not used merely to select a budget; they are adaptively chosen to identify target compute-response structure under shift.

这会把论文从“简单 selector”提升为“target-structure inference method”。

### 4.4 它能连接现有热点，但保持差异

- 与 BEST-Route 不同：BEST-Route 主要是 query difficulty / quality threshold 下的 model/sample routing；TACIT 主要解决 target shift 下 compute-response structure 不可迁移。
- 与 bandit TTC 不同：bandit 更关注在线 reward allocation；TACIT 关注 environment-level latent type 和极少 target labels。
- 与 conformal reasoning calibration 不同：conformal 方法通常校准输出风险；TACIT 校准的是 `Delta utility of compute` 的 sign 和 lower bound。

## 5. 可写成论文贡献的版本

新的主贡献可以改成：

1. **Counterfactual compute fingerprinting**: 用 multi-budget unlabeled traces 表征 target 的 compute-response structure。
2. **Active target-type calibration**: 用极少主动选择的 labels 识别 target 是 capture、fallback、boundary 还是 heterogeneous。
3. **Risk-controlled utility routing**: 基于 `Delta u` 的 lower confidence bound 分配 compute，避免 fallback targets 上的过度推理。

论文标题也可以升级为：

```text
TACIT: Target-Adaptive Counterfactual Inference for Shift-Robust Test-Time Compute
```

或：

```text
Test-Time Compute Routing Requires Target-Structure Inference
```

## 6. 最小可行实验计划

### Phase 1: Offline TACIT on existing artifacts

不需要新远端生成，先使用已有 `source_target_predictions.jsonl`：

- 从每个 example 提取 budget transition features。
- 构造 environment fingerprint。
- 用 leave-one-environment-out 方式预测 held-out target 的 `Delta u` sign。
- 比较：
  - scalar disagreement proxy
  - logprob proxy
  - prompt complexity proxy
  - fingerprint mixture model

目标：

```text
证明 multi-feature fingerprint 比单一 proxy 更能预测 target type。
```

### Phase 2: Active anchor selection

在现有 labels 上模拟 active labeling：

- random-k SASC
- cluster-center-k
- sign-entropy-k
- expected-regret-reduction-k

比较 `k ∈ {1,2,4,8}`：

- utility
- regret
- target-type sign accuracy
- over-escalation rate on fallback targets
- under-escalation rate on capture targets

目标：

```text
在 k <= 4 时显著优于 random SASC；k=8 时至少不差。
```

### Phase 3: Risk-controlled routing

实现 conservative LCB rule：

```text
route_to_b1 iff lower_bound(Delta u) > 0
```

比较：

- source-only router
- random SASC
- target-only best fixed budget
- TACIT active
- TACIT active + risk LCB

目标：

```text
在 fallback targets 上降低错误升级，在 capture targets 上保持足够召回。
```

### Phase 4: Remote validation

远端只需要补最关键的 2-3 个 case：

1. 一个 clear `b1_capture` target，例如 T4 / T11 / T12。
2. 一个 clear `b0_fallback` floor target，例如 T6 / T8。
3. 一个 boundary target，例如 T7 或 broad benchmark 中的边界 case。

目标不是扩大表格，而是验证 TACIT 的机制：

```text
active anchors choose different examples than random calibration,
and those examples better resolve target type.
```

## 7. 理论可以怎么写

### Proposition 1: Posterior sign-error regret bound

令真实 target utility gap 为：

```text
Delta_e = U_e(b1) - U_e(b0)
```

若 TACIT 的 posterior 给出区间 `[L_e, U_e]`，并且以置信度 `1-delta` 覆盖 `Delta_e`，则 conservative policy：

```text
choose b1 only when L_e > 0
```

在 fallback targets 上的 over-escalation probability 至多为 `delta`。

这比当前 mixture penalty identity 更像可验证理论，因为它产生一个可观测预测：

```text
LCB rule 应降低 fallback over-escalation，但可能牺牲 capture recall。
```

### Proposition 2: Active anchors reduce sign uncertainty

如果每个 target cluster 的 utility gap 有 margin `gamma`，active selection 覆盖每个 cluster 的代表点，则 sign error 随 anchor 数下降：

```text
P(sign error) <= exp(-k_eff gamma^2 / C)
```

其中 `k_eff` 是覆盖关键 clusters 的有效 anchor 数。这个结果可以解释为什么 active-k 在小 `k` 时应优于 random-k。

### Proposition 3: Proxy failure becomes identifiable

如果 disagreement 被分解为：

```text
D = G + R + W
```

其中：

- `G`: helpful revision
- `R`: harmful regression
- `W`: wrong-answer instability

单一 disagreement proxy 无法区分 `G` 与 `R+W`。但若加入少量 labeled anchors，就可以估计：

```text
sign(G - R - cost)
```

因此 TACIT 的标签复杂度来自 latent component disambiguation，而不是普通 validation。

## 8. 审稿人会如何看

### 最强卖点

TACIT 让论文从：

```text
tiny target labels beat source transfer
```

升级为：

```text
shift-robust test-time compute requires target-structure inference;
unlabeled counterfactual traces reveal candidate structure,
and active labels resolve the latent ambiguity.
```

这是明显更强的顶会故事。

### 主要风险

1. 如果环境数太少，latent posterior 可能被认为过拟合。
2. 如果 active-k 相比 random-k 提升不明显，方法创新会被削弱。
3. 如果 fingerprint 仍然无法预测 target type，TACIT 只能作为负结果。

### 风险控制

- 先做 offline simulation，不急着远端大跑。
- 方法主表重点放在 `k <= 4` label efficiency，而不是只看 `k=8`。
- 即使最终 TACIT active 只小幅提升，也可以保留 risk-controlled routing 和 over-escalation reduction 作为主要贡献。

## 9. 推荐执行顺序

1. **实现 fingerprint extraction**：从现有 prediction artifacts 中提取 multi-budget transition features。
2. **做 leave-one-environment target-type prediction**：证明 fingerprint 比单一 proxy 更有信息。
3. **实现 active anchor simulation**：比较 random-k 与 entropy/regret/cluster-k。
4. **实现 LCB risk-controlled routing**：重点看 fallback over-escalation。
5. **决定是否远端补跑**：只有当前三步本地模拟显示 positive signal 时才开远端。

## 10. 最终建议

我建议把 TACIT 作为下一阶段的核心创新方法。它保留当前论文最强的 insight：target structure 是 missing variable，同时补上当前最弱的地方：SASC 方法太简单。

如果 TACIT 成功，论文创新性可以从当前约 `7.0/10` 提升到 `8.0/10` 左右；论文身份也可以从“诊断型经验研究”升级为：

> a target-structure inference framework for shift-robust test-time compute.

这是更像顶会主方法论文的定位。

## 11. 本轮操作记录

- Skills used:
  - `using-superpowers`
  - `brainstorming`
- Local context inspected:
  - `research/PAPER_INNOVATION_EVALUATION_2026-05-19.md`
  - `research/OBJECTIVE_RESEARCH_EVALUATION_AND_IMPROVEMENT_2026-05-18.md`
  - `paper/sections/A_appendix.tex`
  - `paper/sections/*`
  - `eco_thinker/scripts/*`
- Web spot-check queries:
  - `arxiv 2025 test time compute routing language models budget adaptive compute difficulty confidence`
  - `arxiv 2025 contextual bandit test-time compute LLM routing budget`
  - `arxiv 2026 conformal prediction reasoning large language models test time compute calibration`
  - `arXiv 2506.22716 BEST-Route query difficulty quality threshold test-time optimal compute`
  - `arXiv 2507.02076 Reasoning on a Budget survey controllable test-time compute`
  - `arXiv 2512.02008 Art of Scaling Test-Time Compute LLM single strategy no universally dominates`
  - `arXiv 2604.01170 conformal reasoning calibration large language models`
- Main references checked:
  - `https://arxiv.org/abs/2507.02076`
  - `https://arxiv.org/abs/2506.22716`
  - `https://arxiv.org/abs/2512.02008`
  - `https://arxiv.org/abs/2604.01170`
- Code changes:
  - None.
- Documentation changes:
  - Added `research/INNOVATIVE_METHOD_PROPOSAL_2026-05-19.md`.
