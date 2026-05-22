# 组会汇报：Shift-Robust Test-Time Compute

> 汇报日期：2026-04-27
> 状态：实验阶段基本收口，进入 baseline 强化与论文修订

---

## 一、研究问题（一句话）

**LLM 部署时算力该花在哪？** 不是问"如何训练更强的路由器"，而是问：**当 source 与 target 环境发生异构迁移时，统一路由策略为什么失败？最小代价的修复是什么？**

---

## 二、三幕故事

```
第一幕：诊断 — 迁移为什么失败？
  ├── Source 侧：S1（直接回答）不含可迁移的 b1 信号（q_S1=0.07）
  └── Target 侧：T4 是 b1-capture，其余是 b0-fallback，目标不均质

第二幕：量化 — 失败代价多大？
  ├── Mixture Penalty：统一策略比 target-wise oracle 差 0.026 utility
  └── 理论下界：Δ_mix ≥ p·δ_c，两个独立协议下精确取等（tightness=1.000x）

第三幕：修复 — 最小代价如何恢复？
  ├── Target Screening：α(b0) ≥ 0.904 → 直接 always_b0，零校准
  └── SASC（结构感知序列校准）：k=8 个 target 样本，pool={always_b0, always_b1}
      效果：utility +0.036，regret -0.019
```

---

## 三、核心贡献（7 条）

| ID | 贡献 | 形式 | 关键数字 |
|---|---|---|---|
| C1 | **Source Signal Collapse**（Prop 2） | 理论 + 实验 | q_S<0.5 时 ERM 路由器退化 |
| C2 | **Accuracy-Ceiling Bound**（Prop 3） | 理论 + 实验 | α* ≈ 0.904 阈值 |
| C3 | **Mixture Penalty 下界**（Prop 1 + Cor） | 理论 + 实验 | tightness = 1.000x（两个协议） |
| C4 | **SASC 极小校准** | 方法 | k=8 utility +0.036（p<0.001） |
| C5 | **Two-Regime Taxonomy**（Remark 1） | 实验 | **28/28** 零错分类 |
| C6 | **Log-Prob Proxy Failure**（Prop logprob_floor） | 理论 + 实验 | 5/5 floor regime 系统性失败 |
| C7 | **Sample Complexity**（Prop 4） | 理论 | k* = Θ(R²/Δ²) |

---

## 四、实验规模

| 维度 | 内容 |
|---|---|
| 实验运行（Run IDs） | **91 个**（R001–R091） |
| 远端 GPU 实验 | ≈ 38 次 |
| 模型族 | Qwen2.5（7B/3B/1.5B）、Mistral-7B、Phi-4-mini、Gemma-3-4B、Qwen3-8B |
| 数据集 | GSM8K、MATH-500、StrategyQA、CommonsenseQA、BBH-4 |
| 环境总数 | **28 个**（8 主协议 + 15 宽泛基准 + 5 低精度 holdout） |
| 推理预算 | b0（直接）/ b1（短 CoT，~96 token）/ b2（长 CoT/投票） |
| 论文迭代 | 9 轮（Round 1 → Round 9） |

---

## 五、最强战绩（值得 spotlight）

### 1. 双机制 Taxonomy：28/28 零错

跨 3 个独立研究 × 3 模型族 × 5 数据集 × 2 种 accuracy 评分约定。统一不等式 **Δα ≤ λΔc** 决定环境类型：

- 主实验 8 环境：✓
- 宽泛基准 15 案例：✓
- 低精度 holdout 5 环境：✓

### 2. Mixture Penalty 下界精确取等

| 协议 | 观测惩罚 | 理论下界 p·δ_c | tightness |
|---|---|---|---|
| Mixed（主协议） | 0.0237 | 0.0237 | **1.000x** |
| 4-target holdout（exact） | 0.00349 | 0.00349 | **1.000x** |
| 4-target holdout（loose） | 0.02595 | 0.02595 | **1.000x** |

**意义**：从"经验不等式"升格为**等号可达的理论定理**。

### 3. SASC k=8 的统计可解释性

| 检验 | k=8 检出功率 | 90% 功率所需 k |
|---|---|---|
| 本文 margin-threshold 规则 | **72.7%** | ≈ 20 |
| 标准 z 检验 | 20.2% | ≈ 129 |

**意义**：k=8 不是经验拍脑袋，而是 stopping rule 设计上的最优点。

---

## 六、当前评估

| 维度 | 得分（/10） |
|---|---|
| 理论框架完整性 | 8.0 |
| 实验覆盖广度 | 7.5 |
| 实验证据强度 | 7.0 |
| 相关工作差异化 | 7.5 |
| 论文表达质量 | 7.5 |
| **综合** | **7.5**（ICLR poster 水准，距 oral 差 0.5 分） |

---

## 七、还需补强的关键缺口

### 缺口 1：主协议 b1-capture 仅 T4 一个数据点

- T11（Phi-4-mini/BBH-4，Δu=+0.214）和 T12（Qwen3-8B/StrategyQA，Δu=+0.310）已加入论文，但**仅作为补充验证**，未进 mixture penalty 主协议。
- **下一步**：将 T11/T12 并入 mixed 协议，b1-capture 比例从 1/5 提升到 3/5。**零 GPU 成本**。

### 缺口 2：Baseline 不够强 — 缺现代外部 SOTA

- 当前 baseline 全是论文自实现的轻量版（Difficulty Router、Confidence/Early-stop、Unified Value Transfer）。
- 缺：**BEST-Route**（ICML 2025）、**DiffAdapt**（hidden-state probe）、**Lewis-Lim 2025 confidence-CoT** 的官方实现复现。
- **下一步**：接入 BEST-Route 官方实现，跑全部 23 环境。

### 缺口 3：Label-Free Proxy 实质是负面结果

- log-prob/answer-disagreement 代理 5/5 失败，但 contributions 第 6 条仍把它当作贡献。
- **下一步**：降级为"structured negative result"，与 Prop logprob_floor_failure 配套呈现。

---

## 八、下一阶段计划（Round 10）

| 优先级 | 任务 | 工时 | GPU |
|---|---|---|---|
| P0 | 接入 BEST-Route 官方实现，跑 23 环境 | 1 天 | 是 |
| P1 | T11+T12 并入 mixed 协议，重算 mixture penalty | 2h | 否 |
| P2 | 复现 Lewis-Lim 2025 confidence-CoT | 半天 | 是 |
| P3 | Contributions 第 6 条降级（proxy → 负面结果） | 1h | 否 |
| P5 | Prop 2 局限明确标注 | 0.5h | 否 |

完成 **P0+P1+P2+P3** 后预期综合评分推至 **8.0+**，进入 oral 竞争区间。

---

## 九、一句话总结

> 自适应推理预算的迁移失败**不是因为路由器不够强**，而是因为 source 和 target 的结构被忽略了；一旦结构可见，**k=8 个目标侧样本就足以大幅恢复损失**，且这一极小修复在 2 个独立协议、28 个环境、3 个模型族下被精确验证。

---

*详细文档参见：`PAPER_OVERVIEW_2026-04-23.md`（主线）、`WORK_ASSESSMENT_2026-04-23.md`（评估）、`PAPER_REVIEW_AND_BASELINE_GAP_2026-04-27.md`（baseline 缺口）。*
