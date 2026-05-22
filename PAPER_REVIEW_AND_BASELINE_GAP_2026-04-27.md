# 论文现状评估与 Baseline 强度判断

> 生成时间：2026-04-27
> 评估依据：
> - `PAPER_OVERVIEW_2026-04-23.md`（Round 9 主线/创新点/baseline 总览）
> - `WORK_ASSESSMENT_2026-04-23.md`（工作量与创新度评分 7.5/10）
> - `PAPER_IMPROVEMENT_PLAN_v2.md`（v2 改进方案，O5/O6/O7 新创新点）
> - `paper/sections/0_abstract.tex`、`1_introduction.tex`、`2_related_work.tex`、`4_results.tex`、`5_conclusion.tex`
> 评估目的：判断论文还需要改进什么、baseline 是否够强、如何修改

---

## 一、论文整体定位（先摆事实）

- **核心叙事**：异构 shift 下 unified routing 的失败结构 + 极小校准（k=8 / pool-2 = SASC）能恢复大部分损失。
- **理论资产**：4 个 Proposition + 1 Corollary + 1 Remark + 1 floor-regime failure prop。
- **核心战绩**：
  - 双机制 taxonomy **28/28** 零错（8 主实验 + 15 宽泛基准 + 5 低精度 holdout）。
  - Mixture penalty 下界 tightness = **1.000x**（exact + loose accuracy 双重精确）。
  - SASC k=8 utility gain = **+0.036**（holdout）/ +0.016（mixed）。
- **当前评级**：综合 **7.5/10**，具备 ICLR poster 水平，距离 oral 还差 0.5 分。

---

## 二、还需要改进的关键缺口（按 ROI 排序）

### 缺口 1（最致命）：主协议 b1-capture 仅 T4 一个数据点

**问题**：8 个主实验环境中只有 T4（Qwen2.5-3B/GSM8K）是 b1-capture。"能力差距机制"（弱模型 → b1-capture）只有单点支撑。

**当前状态**：T11（Phi-4-mini/BBH-4，n=256，Δu=+0.214）和 T12（Qwen3-8B/StrategyQA，n=256，Δu=+0.310）已加入论文 §4 末尾作为"paper-grade 验证"，但 **它们没进 main protocol 的 holdout / mixed 协议**，仍以"补充验证"身份出现。

**审稿人会问**：*"为什么不把 T11/T12 直接放进 mixture penalty 的协议里跑一遍？"*

**修改方案**：构造 **S2 → T4+T11+T12+T6+T7** 的 mixed 协议复跑 mixture penalty，把 b1-capture 比例从 1/5 拉到 3/5。如果 tightness 仍然精确成立，这是论文最强的"理论预测可重复"证据。**无 GPU 成本**（T11/T12 数据已存在，只需组装协议表）。

---

### 缺口 2（评审第一刀会砍）：baseline 不够强 — 缺现代 query-level / hidden-state 路由器

当前 baseline 套件分层完整，但所有"路由 baseline"都是**论文自实现的轻量版**：

| 当前 baseline | 实现强度 | 审稿人会反驳 |
|---|---|---|
| Difficulty Router | prompt 表面特征（长度、行数、数字密度） | "为什么不用 hidden-state probe？DiffAdapt / InnerThoughts 都已开源" |
| Confidence/Early-stop | source-trained softmax confidence | "Lewis-Lim 2025 confidence-CoT 是直接对应工作，为什么不复现？" |
| Unified Value Transfer | 自实现的 delta_threshold / value_ridge 族 | "BEST-Route 是 ICML 2025 SOTA，为什么不跑？" |

§2 Related Work 末尾自己写了一段"防御性"段落（"我们的 baseline 不复现每个最新 hidden-state / RL 路由器"），但这是**主动暴露的弱点**——审稿人通常不接受这种回避。

**修改方案（按性价比排）**：

1. **零成本**：接入 BEST-Route 的官方实现（GitHub 公开），跑 zero-shot 迁移到我们 8 个环境。这是论文宣称的"最直接对比对象"，缺它说不过去。
2. **低成本**：复现 Lewis-Lim 2025（confidence-CoT）的精确算法（不是自己改的版本），作为 §4.6 log-prob proxy 失败的合法对比点。
3. **中等成本**：DiffAdapt（hidden-state probe）— 需要训练，但论文已把它列为最相关工作。如果 DiffAdapt 也在 b0-fallback 目标上失败，O3 的"Prop 3 不需要训练就能做到"就有了硬碰硬的故事。

---

### 缺口 3（中风险）：SASC 的 k=8 收益对比基线是有利对照

**问题**：§4 中"+0.036 utility gain" 的对比基线是 **{always_b0, always_b1} 中的最优常数**，这是论文自定义的"最弱合理对手"。审稿人会指出：

- 真正的可部署对手是 oracle split（target-wise 最优），SASC 跟它差 0.007（−0.061 vs −0.054）。
- 如果对比 BEST-Route / DiffAdapt 的 zero-shot 迁移，SASC 是否仍胜出？目前论文没回答。

**修改方案**：在 `tab:main_summary`（主结果表）补一列 "vs BEST-Route" 或 "vs DiffAdapt"，让 +0.036 不再是"自己 vs 自己"。

---

### 缺口 4（中风险）：label-free proxy 实质是负面结果，但仍被列为贡献

**问题**：`prop:logprob_floor_failure` 把 5/5 失败包装成"理论性的 failure characterization"，但 paper 里 contributions 第 6 条仍把 proxy ablation 当作贡献。`PAPER_IMPROVEMENT_PLAN_v2.md` 的 P2 任务（彻底重定位）尚未在 tex 中执行。

**修改方案**：删掉/降级 contributions 第 6 条，把它改写为"a structured negative result"，避免"提出 proxy → 失败 → 仍当作贡献"的自相矛盾。

具体改写建议：

| 位置 | 当前语气 | 改写为 |
|------|---------|-------|
| Intro contributions 第 6 条 | "我们提出 log-prob 和 answer-disagreement 两种代理" | "我们刻画了两种代理在 floor regime 下的系统性失败模式" |
| §4.6 第 1 段 | "我们提出 log-prob 和 answer-disagreement 两种代理" | "我们测试两种理论动机的代理，发现两者均系统性失败——这本身构成一个独立的负面结果" |
| Appendix log-prob theory | 正向理论预测 | 加前缀 "We initially hypothesized…but find that…" |

---

### 缺口 5（低风险）：任务类型偏窄

**问题**：5 个数据集全是数学/常识推理。缺代码生成（HumanEval）和摘要任务的验证。

**判断**：**这不是必修缺口**——TTC 领域同类工作大多也是数学/推理 benchmark。可放在 future work。

---

### 缺口 6（低风险但容易补）：Prop 2 严格证明只覆盖 pool-2

**问题**：Source Signal Collapse 的严格证明只在 pool-2={always_b0, always_b1} 下成立。对更丰富的策略族（线性分类器、神经网络路由器）只有定性论证（"b1 预测率为 O(ε)"），无严格证明。

**修改方案**：Appendix 加一句：
> *The formal proof covers the pool-2 case; for richer ERM families (e.g., linear classifiers), we conjecture the b1-prediction rate is $O(q_S)$, but this extension is left for future work.*

---

## 三、Baseline 强度判断（一句话回答）

> **目前不够强。** 主要弱在两点：
> 1. **没复现任何外部最新 baseline 的官方实现**（BEST-Route、DiffAdapt、Lewis-Lim confidence-CoT），全是自实现的轻量替代——这是 ICLR 审稿最常 reject 的点之一。
> 2. **SASC 的对比基线是同 pool 的弱对照**，未与现代 query-level 路由器正面对决。

§2 末尾的"scope of baselines"段落是防御性写作，不能替代实际跑实验。

---

## 四、推荐修改优先级（按性价比）

| 优先级 | 改动 | 工时 | 对评审分预期 | GPU 成本 |
|---|---|---|---|---|
| **P0** | 接入 BEST-Route 官方实现，跑全部 8 + 15 环境 | 1 天 | +0.4 | 是 |
| **P1** | T11+T12 并入 mixture penalty mixed 协议 | 2h | +0.3 | 否 |
| **P2** | 复现 Lewis-Lim 2025 confidence-CoT 算法 | 半天 | +0.2 | 是 |
| **P3** | Contributions 第 6 条降级，proxy 从"贡献"改为"负面结果" | 1h | +0.2 | 否 |
| **P4** | DiffAdapt hidden-state probe（如时间允许） | 1 天 | +0.2 | 是 |
| **P5** | Prop 2 局限明确标注 | 0.5h | +0.1 | 否 |

完成 **P0+P1+P2+P3** 即可把综合评分推到 **8.0+**，进入 oral 竞争区间。

---

## 五、推荐执行顺序

```
Step 1（今天，0 GPU）：
  └── P1：T11+T12 并入 mixed 协议，重算 mixture penalty 与 tightness
      产物：tab:mixture_penalty_extended（5-target 协议表）
      预期：tightness 仍然精确成立（理论预测的稳健性证据）

Step 2（今天，0 GPU）：
  ├── P3：Contributions 与 §4.6 改写（proxy → 负面结果）
  └── P5：Prop 2 局限标注（Appendix 一句话）

Step 3（明天，需 GPU）：
  └── P0：BEST-Route 官方实现接入并跑 23 环境
      产物：tab:main_summary 新增 "vs BEST-Route" 列
      产物：tab:broad_benchmark_summary 新增 BEST-Route 行

Step 4（后天，需 GPU）：
  └── P2：Lewis-Lim confidence-CoT 复现
      产物：§4.6 与 tab:broad_benchmark_summary 中替换自实现的 Confidence/Early-stop

Step 5（视时间）：
  └── P4：DiffAdapt hidden-state probe
      产物：与 P0/P2 合并到 tab:main_summary 的 hidden-state 路由器列
```

---

## 六、风险与备选方案

### 如果 P0（BEST-Route）实现接入失败

- 备选：在 paper 的 Limitations 段落明确写"我们没复现 BEST-Route 的原版实现，因为 [具体技术原因]，我们用了 [自实现版本] 作为代理"——把弱点变成 transparent 的限制声明，而非沉默回避。

### 如果 P1（T11/T12 并入 mixed 协议）破坏 tightness=1.000x 的现象

- 这本身是有信息量的负面结果：说明 tightness 是 2-3 target 协议的特征，扩展到 5-target 会有噪声。论文应该报告这一点，并讨论"tightness 紧度随 target 数量的衰减"。
- 但需要重新审视 Corollary 的适用范围（是否需要约束"目标集合中至多有 X 个 b1-capture"）。

### 如果 P0+P2 跑出来 BEST-Route 在某些环境胜出

- 这反而是论文的强化证据：说明"在 in-distribution 单一目标"上 BEST-Route 仍优秀，但在异构 mixed-target 协议下仍败给 SASC。需要在 §4.4 增加一段"per-target vs mixed-target winner"对照分析。

---

## 七、与现有计划文档的关系

本评估与 `PAPER_IMPROVEMENT_PLAN_v2.md`、`WORK_ASSESSMENT_2026-04-23.md` 互补：

- `PAPER_IMPROVEMENT_PLAN_v2.md` 关注 **创新点重新定位**（O5/O6/O7）和**T8 实验数据消化**。
- `WORK_ASSESSMENT_2026-04-23.md` 关注 **工作量盘点**和**P1-P6 优先级矩阵**（P1 是寻找第二个 b1-capture，已通过 T11/T12 完成）。
- 本文档关注 **baseline 强度**和**与外部 SOTA 的硬碰硬对比**，是前两份文档之后的下一层缺口。

**建议**：本文档的 P0/P2/P3/P4 应作为下一轮（Round 10）改进的主要任务清单。

---

*本文档由用户 2026-04-27 询问"分析现有内容、判断论文还需改进什么、baseline 够不够强"后生成，对应 Round 9（main_round9.pdf）状态。*
