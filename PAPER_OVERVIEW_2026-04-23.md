# 论文概览：主线、创新点与 Baseline

> 基于 Round 9 最终版本（`main_round9.pdf`，32 页，2026-04-23）
> 论文标题方向：**Shift-Robust Test-Time Compute**（异构迁移下的鲁棒推理预算分配）

---

## 一、论文主线（Research Narrative）

### 1.1 核心问题

LLM 部署时，算力该花在哪？现有研究主要回答"如何训练更好的路由器让 b1（短 CoT）在正确的查询上启动"。本文换了一个问题：

> **当 source 和 target 环境发生异构迁移时，统一路由策略为什么失败？失败的结构是什么？最小的修复是什么？**

### 1.2 三幕结构

```
第一幕：诊断 — 迁移为什么失败？
  ├── Source 侧：S1（直接回答）不含可迁移的 b1 信号（q_S1=0.07 < 0.5）
  └── Target 侧：目标环境不均质，T4 是 b1-capture，其余是 b0-fallback

第二幕：量化 — 失败代价多大？
  ├── Mixture Penalty（混合惩罚）：统一策略比 target-wise oracle 差 0.026
  └── 理论下界：Δ_mix ≥ p·δ_c，在两个协议下精确取等（tightness=1.000x）

第三幕：修复 — 最小代价如何恢复？
  ├── Target Screening Protocol：α(b0) ≥ α* → 直接 always_b0，零校准
  └── SASC（结构感知序列校准）：k=8 个 target 样本，pool={always_b0,always_b1}
      效果：utility +0.036，regret -0.019（vs 同等 pool 的 target-agnostic 策略）
```

### 1.3 主要论点（一句话版本）

> 自适应推理预算的迁移失败不是因为路由器不够强，而是因为 source 和 target 的结构被忽略了；一旦结构可见，k=8 个目标侧样本就足以大幅恢复损失。

---

## 二、实验设置

### 2.1 环境体系

| 环境 | 类型 | 模型 | 数据集 | 角色 |
|------|------|------|--------|------|
| S1 | Source | Qwen2.5-7B | GSM8K (直接prompt) | 信号崩溃的 source |
| S2 | Source | Qwen2.5-7B | GSM8K (短CoT prompt) | 携带可迁移信号的 source |
| T1 | Target | Qwen2.5-7B | GSM8K (结构化CoT prompt) | prompt-shift，b0-fallback |
| T2 | Target | Qwen2.5-7B | MATH-500 | domain-shift，b0-fallback |
| T4 | Target | **Qwen2.5-3B** | GSM8K (直接) | model-shift，**b1-capture** |
| T5 | Target | Qwen2.5-7B | GSM8K (结构化) | 组合shift，b0-fallback |
| T6 | Target | Mistral-7B | GSM8K (直接) | cross-family，b0-fallback |
| T7 | Target | Mistral-7B | GSM8K (结构化) | cross-family holdout，b0-fallback |

**每个环境 256 个样本，平衡采样。**

### 2.2 三个推理预算

| 预算 | 描述 | 特征 |
|------|------|------|
| b0 | 直接回答（无 CoT）| 成本最低 |
| b1 | 短 CoT（约 96 tokens）| 中间成本；本文核心研究对象 |
| b2 | 长 CoT / 投票集成 | 成本最高；作为上界和 baseline |

**效用函数**：$u(x, e, b) = y(x,e,b) - \lambda \cdot c(x,e,b)$，其中 $\lambda=0.001$

### 2.3 两个主要协议

| 协议 | 训练 | 测试 | 说明 |
|------|------|------|------|
| **Holdout** | S2 | T4+T6+T7 | 分析 b1-capture vs b0-fallback 的纯净对比 |
| **Mixed** | S1+S2 | T1+T2+T4+T5+T6 | 更大规模的混合 target 测试 |

---

## 三、创新点详解

### 创新点 1：Source Signal Collapse（源端信号坍塌）

**内容**（Proposition 2，`prop:source_collapse`）

当 source 中 oracle 选择 b1 的比例 $q_S < 0.5$ 时，任何 ERM 路由器退化为常数策略 $\pi_{b_0}$。

$$q_S = \Pr_{x \sim S}[\text{oracle}(x) = b_1] < 0.5 \implies \hat{\pi}_{\text{ERM}} \approx \pi_{b_0}$$

**数据支撑**

| Source | $q_S$ | 实验结果 |
|--------|--------|---------|
| S1 | 0.070 | 路由器退化为 always_b0，utility = −0.084（= always_b0 基线）|
| S2 | 0.434 | 保留判别能力，T4 上可识别 b1-capture |

**价值**：把"S1 不好用"从经验观测升格为**可事前检测的充分条件**，部署前一次扫描即可筛掉劣质 source。

---

### 创新点 2：Target Taxonomy + Accuracy-Ceiling Bound（目标分类法 + 准确率天花板界）

**内容**（Proposition 3，`prop:ceiling`）

目标环境 $e$ 满足 b0-fallback 的**充分条件**：

$$\alpha_e(b_0) \geq 1 - \lambda\Delta c \quad (\approx 0.904)$$

**推导**：$\Delta u(b_1-b_0) = \Delta\alpha - \lambda\Delta c \leq (1 - \alpha_e(b_0)) - \lambda\Delta c$，右端非正当 $\alpha_e(b_0) \geq 1 - \lambda\Delta c$。

**分类结果（主实验 8 个环境）**

| 环境 | $\alpha(b_0)$ | $\Delta u(b_1-b_0)$ | 类型 | Prop 3 预测 |
|------|------------|-----------|------|---------|
| S2 | 0.375 | +0.352 | b1-capture | 低于阈值（不作断言）|
| T4 | 0.602 | +0.118 | b1-capture | 低于阈值（不作断言）|
| T7 | 0.852 | −0.024 | b0-fallback | 低于阈值（仍正确）|
| S1 | 0.891 | −0.015 | b0-fallback | ✓ |
| T1/T5 | 0.891 | −0.057 | b0-fallback | ✓ |
| T6 | 0.957 | −0.055 | b0-fallback | ✓（高于阈值）|
| T2 | 0.965 | −0.085 | b0-fallback | ✓（高于阈值）|

**能力差距机制**：T4 使用 3B 模型（α(b0)=0.60），其余用 7B+（α(b0)≥0.85）。弱模型有提升空间 → b1-capture；强模型接近准确率上限 → b0-fallback。

**配套工具：Target Screening Protocol（三步筛查协议）**

```
步骤 1：在 n=16 个无标签样本上估计 α̂_e(b_0)
步骤 2：若 α̂_e(b_0) ≥ α* ≈ 0.904，直接分配 always_b0（零校准成本）
步骤 3：若 α̂_e(b_0) < α*，执行 k=8 校准
```

效果：主实验中所有 b0-fallback 目标均在步骤 2 正确筛出，零标签成本。

---

### 创新点 3：Mixture Penalty 理论框架（混合惩罚下界）

**内容**（Proposition 1，`prop:mixture_penalty` + Corollary `cor:mixture_penalty_lower_bound`）

**命题 1**：若 target 集合中存在不同最优策略的环境（b1-capture 和 b0-fallback 共存），则任何统一策略必然产生正混合惩罚：

$$\sum_e w_e \max_\pi U_e(\pi) > \max_\pi \sum_e w_e U_e(\pi)$$

**推论（两策略池的精确下界）**：

若最优统一策略为 $\pi_{b_0}$，则：

$$\Delta_{\text{mix}} \geq p \cdot \delta_c$$

其中 $p$ 为 b1-capture 目标比例，$\delta_c$ 为该类目标的最小效用差。

**实证验证（精确等号）**

| 协议 | 观测惩罚 | 理论下界 $p\delta_c$ | tightness |
|------|---------|--------------|---------|
| Mixed（主协议）| 0.0237 | 0.200 × 0.1184 = 0.0237 | **1.000x** |
| 4-target holdout (exact) | 0.00349 | 0.250 × 0.01396 = 0.00349 | **1.000x** |
| 4-target holdout (loose) | 0.02595 | 0.250 × 0.1038 = 0.02595 | **1.000x** |

**价值**：从"经验不等式"升格为**等号可达的理论定理**，在 2 个独立协议 × 2 种 accuracy 定义下双重精确验证。

---

### 创新点 4：SASC（结构感知序列校准）

**内容**：使用最小 pool = {always_b0, always_b1}，通过 k 个 target 样本的效用差信号，序列化地在两个策略间做选择：

$$\hat{\pi}_k = \argmax_{\pi \in \{\pi_{b_0}, \pi_{b_1}\}} \frac{1}{k}\sum_{i=1}^k u(x_i, e, \pi)$$

**序列停止规则**（$k \geq k_{\min}=8$ 后）：

$$\tau = \min\left\{k \geq 8 : |\bar{s}_{1:k}| \geq \gamma \;\text{或}\; \frac{|\bar{s}_{1:k}|}{\text{SE}(s_{1:k})} \geq 1.96\right\}$$

**性能数据**

| 协议 | Best unified（pool2）| Oracle split | SASC (k=8) | SASC 收益 |
|------|---------------------|-------------|-----------|---------|
| Holdout（utility）| −0.097 | −0.054 | −0.061 | **+0.036** (p<0.001) |
| Holdout（regret）| 0.147 | 0.103 | 0.110 | **−0.037** |
| Mixed（utility）| −0.079 | −0.054 | −0.063 | **+0.016** (p<0.001) |
| Mixed（regret）| 0.104 | 0.082 | 0.092 | **−0.012** |

**为什么 k=8 有效：功效分析**

| 统计检验 | k=8 检出功率 | 90% 功率所需 k |
|---------|------------|-------------|
| 本文停止规则（margin-threshold）| **72.7%** | ≈ 20 |
| 标准单侧 z 检验 | 20.2% | ≈ 129 |

93% 的 seed-target 对在 $k_{\min}=8$ 停止（T7 等边界情况除外）。

---

### 创新点 5：Two-Regime Taxonomy（双机制分类法）

**内容**（Remark 1，`rem:two_regimes`）

通用 b0-fallback 条件 $\Delta\alpha_e \leq \lambda\Delta c$ 存在两种机制：

| 机制 | 场景 | 条件 | 命题支撑 |
|------|------|------|---------|
| **准确率天花板** | 主实验（高 α(b0)，强模型）| α(b0) 接近 1，b1 无法弥补成本 | Prop 3 |
| **准确率地板** | 宽泛基准（低 α(b0)，结构化prompt）| α(b1) 也接近 0，两种预算都失败 | 本备注 |

**验证规模：28/28 零错分类**

| 研究 | 环境数 | 来源 |
|------|--------|------|
| 主实验 | 8 | S1/S2/T1/T2/T4/T5/T6/T7 |
| 宽泛基准 | 15 | Qwen3-8B/Phi-4-mini/Gemma-3-4B × 5 数据集 |
| 低精度 holdout | 5 | S2→T4+T6+T7+T8（新收集，exact+loose双验证）|
| **合计** | **28** | 3 个独立研究 × 2 种 accuracy 定义 |

**4/5 任务类型的跨模型一致性**

| 任务 | Qwen3-8B | Phi-4-mini | Gemma-3-4B | 一致性 |
|------|----------|-----------|-----------|------|
| GSM8K | b1-cap | b1-cap | b1-cap | ✓ |
| MATH-500 | b0-fall | b0-fall | b0-fall | ✓ |
| StrategyQA | b1-cap | b1-cap | b1-cap | ✓ |
| BBH-4 | b1-cap | b1-cap | b1-cap | ✓ |
| CommonsenseQA | b1-cap | b0-fall | b0-fall | ✗（按模型能力分裂）|

---

### 创新点 6：Proxy Failure 的结构化分析（`prop:logprob_floor_failure`）

**内容**：log-probability 代理在 accuracy-floor regime 下系统性失败，原因是**每 token 熵差**而非答案正确性：

- b1（有 CoT 结构）生成分布比 b0 更确定 → $H_0 > H_1$ → $\tilde\Delta_e^{\log} > 0$ 几乎必然
- 但这与答案是否正确无关 → lp_proxy 在 b0-fallback 目标上指向错误方向

**定量证据（5 个环境 × 256 样本）**

| 环境 | $\tilde\Delta_e^{\log}$ | $\Delta u_e$ | Pearson r(ΔLP, Δu) | lp_proxy gain |
|------|------|------|------|------|
| S2 | +0.029 | −0.049 | +0.193 | −0.017 |
| T4 | +0.080 | +0.014 | −0.184 | −0.012 |
| T6 | +0.134 | −0.055 | **−0.328** | −0.058 |
| T7 | +0.012 | −0.024 | +0.051 | −0.007 |
| T8 | +0.164 | −0.057 | **−0.178** | −0.056 |

5/5 环境 $\tilde\Delta_e^{\log} > 0$，但 4/5 环境 $\Delta u < 0$；T6/T8 Pearson r 为负。

**价值**：将 label-free proxy 失败从"随机失败"升格为**有结构的负面结果**，明确了闭合 label-free 差距需要绕开生成统计偏差的新代理方向。

---

### 创新点 7：Proposition 4（校准样本复杂度与天花板距离）

**内容**（`prop:sample_complexity`）

校准难度由 **ceiling distance** $d_e = \alpha^* - \alpha_e(b_0)$ 决定：

$$k^*(\varepsilon) = \Theta\!\left(\frac{R^2 \log(1/\varepsilon)}{\Delta_e^2}\right)$$

靠近边界（$|d_e| \approx 0$）的目标需要更多样本；远离边界的目标快速收敛。

**验证**

| 目标 | $d_e$ | k=8 错误率 | 说明 |
|------|-------|-----------|------|
| T6 | −0.053（远超天花板）| 6% | 迅速收敛 |
| T7 | +0.052（略低于天花板）| 38% | 边界困难 |
| T1/T5 | +0.013（最接近边界）| 28–36% | 最难分类 |

---

## 四、Baseline 完整列表（含文献支撑）

> 说明：本节对每个 baseline 注明**实现来源**（本文自定义 / 复现已有方法）与**最相关的参考文献**，方便审稿人对照。

---

### 4.1 固定预算基线（层 1）

这三个 baseline 是 TTC 领域的标准参照系，无需专门引用，但与 TTC scaling 文献的基础设定一致。

| Baseline | 描述 | 来源 / 参考文献 |
|---------|------|----------------|
| **Direct (`always_b0`)** | 所有输入固定选 b0，无链式推理 | 标准 zero-shot 推理基线；参考 Snell et al. (2024) 的预算定义 [^snell] |
| **Short-CoT (`always_b1`)** | 所有输入固定选 b1（约 96 token 短 CoT）| 标准 CoT 基线；同 Snell et al. (2024) 框架中的中等预算 [^snell] |
| **High-Compute (`always_b2`)** | 固定最高预算（长 CoT / 多数投票集成）| 参考 Snell et al. (2024) 中 best-of-N / majority voting 上界 [^snell]；FrugalGPT [^frugal] 的 cascade 系统也含此类设定 |

---

### 4.2 无适应迁移路由器（层 2）

| Baseline | 描述 | 实现方式 | 参考文献 |
|---------|------|---------|---------|
| **Oracle split** | 每个 target 环境独立选最优策略（理论上界）| 本文自定义，用作混合惩罚量化基准 | — |
| **Best unified** | 整个 target 集合只选一个统一策略 | 本文自定义，论文核心对比基线 | — |
| **Unified Value Transfer** | 在 source 数据上训练完整路由器家族（delta_threshold, delta_support_guard, value_ridge 等），零样本迁移到 target | 本文自有实现；与 BEST-Route [^bestroute]（query-level routing）、AdaCoT [^adacot]（自适应 CoT 触发）同类，但强调跨环境迁移而非单一分布内路由 | Snell et al. (2024) [^snell]；Ding et al. (2025, BEST-Route) [^bestroute] |

---

### 4.3 难度路由器（层 3A）——Difficulty Router

**描述**：用 prompt 的表面特征（prompt 长度、数字密度、行数等）预测 oracle 预算，学习一个回归或分类器，在 source 上训练后 zero-shot 迁移到 target。

**实现**：本文自定义，用可观测 prompt 特征训练浅层分类器。

**最相关文献**：

| 论文 | 关系 |
|------|------|
| Zhao et al. (2025) *Optimizing Reasoning Efficiency through Prompt Difficulty Prediction* [^promdiff] (arXiv:2511.03808) | **直接对应**：同样用 prompt 特征预测推理难度，决定是否启用 CoT |
| Ye et al. (2025) *DiffAdapt: Difficulty-Adaptive Reasoning for Token-Efficient LLM Inference* [^diffadapt] (arXiv:2510.19669) | 难度自适应 TTC；用隐状态探针替代 prompt 表面特征，比本 baseline 更强 |
| Zhu et al. (2025) *The LLM Already Knows: Estimating LLM-Perceived Question Difficulty via Hidden Representations* [^alreadyknows] (EMNLP 2025) | 从 hidden representations 估计难度；与 Difficulty Router 同目标，方法更复杂 |
| Chételat et al. (2025) *InnerThoughts: Disentangling Representations and Predictions in LLMs* [^innerthoughts] (AISTATS 2025) | hidden-state 难度信号；本 baseline 的更强形式 |

**本文对比意义**：Difficulty Router 仅使用 prompt 表面统计量（无模型内部状态），代表"最弱的无标签难度预测"——即便如此，也在某些 case 上击败了统一路由器，说明任务结构有一定可观测性；但在异构 shift 下仍系统性失败。

---

### 4.4 置信门控 / Early-stop（层 3B）——Confidence / Early-stop

**描述**：为 b0、b1、b2 各训练一个 source-side 正确率预测器（softmax confidence 或 calibrated probability），推理时从 b0 开始，第一个置信度超过阈值的预算即停止。

**实现**：本文自定义，用 source 数据学习各预算的 correctness predictor，阈值按 source 分布调整。

**最相关文献**：

| 论文 | 关系 |
|------|------|
| Lewis-Lim et al. (2025) *Can Confidence Estimates Decide When CoT Is Necessary for LLMs?* [^confcot] (arXiv:2510.21007) | **最直接对应**：直接检验模型置信度能否替代标签决定是否启用 CoT；本 baseline 的精确原型 |
| Wu et al. (2025) *Thought Calibration: Efficient and Confident Test-Time Scaling* [^thoughtcal] (EMNLP 2025) | 自适应 CoT 触发，使用校准后的置信度停止规则；与本 baseline 同类 |
| Sun et al. (2025) *Stop When Enough: Adaptive Early-Stopping for CoT Reasoning* [^refrain] (arXiv:2510.10103) | CoT 推理的自适应早停；本 baseline 的类似思路 |
| Lou et al. (2025) *AdaCoT: Pareto-Optimal Adaptive CoT Triggering via RL* [^adacot] (arXiv:2505.11896) | RL 训练的 CoT 触发决策；比本 baseline 更复杂 |
| Jin et al. (2026) *CoRefine: Confidence-Guided Self-Refinement for Adaptive TTC* [^corefine] (arXiv:2602.08948) | 置信引导的自我改进；本 baseline 的扩展方向 |

**本文对比意义**：Confidence/Early-stop 是最常见的"无 target 标签但有 source 训练"的自适应方法。本文结果显示它在 heterogeneous target 下的 regret（0.217）远高于 Tiny Calibration（0.148），说明 source-calibrated confidence 无法跨越 target 异质性。

---

### 4.5 无标签代理（层 3C）——Proxy Ablations（主实验专有）

这三类代理均在主实验（Holdout / Mixed 协议）中作为消融分析，不在宽泛基准中单独报告。

| Proxy | 描述 | 失败模式 | 相关文献 |
|------|------|---------|---------|
| **Prompt-complexity proxy** | 仅用 prompt 长度、行数、数字密度打分 | 无法捕捉 target type，等价于随机猜测 | 无直接对应文献；负向结果指向 Zhao et al. [^promdiff] 方法局限 |
| **Cost-only proxy** | 用 b0→b1 token 增量作为决策信号（类似 token saving 目标）| 系统性过保守，损害 regret | 与 FrugalGPT [^frugal]、EE-LLM [^eellm] 的 cost 优化动机相关，但方向相反 |
| **Log-probability proxy** | 用 mean per-token log-prob 差 $\tilde\Delta^{\log}$ 决策 | accuracy-floor regime 中 5/5 环境方向性失败（详见 prop:logprob_floor_failure）| Lewis-Lim et al. (2025) [^confcot] 隐含类似假设（model confidence → CoT decision）；本文证明此假设在 floor regime 系统性不成立 |

---

### 4.6 公平标签基线（层 4）——Target-Only Best Fixed Budget

**描述**：与 SASC 完全对齐的公平比较：同样使用 k=8 target 标签样本，但从更大的固定预算菜单 {b0, b1, b2} 中选最优常数预算（而非 SASC 的 pool-2 中选最优策略）。

**实现**：本文自定义公平性对照，目的是排除"SASC 强只因它用了 target 标签"的替代假说。

**最相关文献**：无直接原型；设计动机来自以下工作中对"fair comparison under same budget"的关注：
- BEST-Route [^bestroute]：同样强调 per-query routing 的 budget fairness
- Alomrani et al. (2025) *Survey of Adaptive and Controllable TTC* [^survey]：将固定预算与自适应预算的比较列为评估必要条件

**本文结果**：Target-Only Best Fixed Budget（utility = −0.005，regret = 0.149）与 SASC（utility = −0.003，regret = 0.148）在 12/15 案例精确相同，差异来自偶尔选 b2，说明从 pool-2 扩展到 pool-3 的增益边际。

---

### 4.7 宽泛基准 Baselines 汇总（含文献）

| Baseline | 描述 | 宏平均 Utility | 宏平均 Regret | 文献支撑 |
|---------|------|:----------:|:----------:|---------|
| **Direct (b0)** | 固定 b0 | −0.118 | 0.258 | Snell et al. (2024) [^snell] |
| **Short-CoT (b1)** | 固定 b1 | −0.006 | **0.146** | Snell et al. (2024) [^snell] |
| **High-Compute (b2)** | 固定 b2 / best-of-N | −0.293 | 0.433 | Snell et al. (2024) [^snell] |
| **Difficulty Router** | prompt 特征 → 预算预测 | −0.103 | 0.243 | Zhao et al. (2025) [^promdiff]；Ye et al. (2025) [^diffadapt] |
| **Confidence / Early-stop** | source-trained 置信门控 | −0.077 | 0.217 | Lewis-Lim et al. (2025) [^confcot]；Wu et al. (2025) [^thoughtcal] |
| **Unified Value Transfer** | zero-shot source-to-target 路由器 | −0.104 | 0.244 | Ding et al. (2025, BEST-Route) [^bestroute]；Snell et al. (2024) [^snell] |
| **Target-Only Best Fixed Budget** | 同 k=8 target 样本，从 {b0,b1,b2} 选最优固定预算 | −0.005 | 0.149 | 本文公平性基线 |
| **Ours: Tiny Calibration (SASC)** | pool-2，k=8，序列停止 | **−0.003** | 0.148 | 本文方法 |

---

### 4.8 Baseline 分层设计原则

```
层 1（固定预算）：Direct / Short-CoT / High-Compute
   文献来源：Snell et al. (2024)
   目的：建立 utility / regret 上下界

层 2（无适应迁移）：Unified Value Transfer
   文献来源：类 BEST-Route、AdaCoT
   目的：展示"强路由器在 heterogeneous shift 下仍失败"

层 3A（难度路由）：Difficulty Router
   文献来源：Zhao et al. (2025)、Ye et al. (2025)、Zhu et al. (2025)
   目的：展示"prompt 表面特征不足以跨 target 泛化"

层 3B（置信门控）：Confidence / Early-stop
   文献来源：Lewis-Lim et al. (2025)、Wu et al. (2025)
   目的：展示"source-calibrated 置信度无法处理 target 异质性"

层 3C（无标签代理，主实验消融）：prompt-complexity / cost-only / log-prob proxy
   文献来源：Lewis-Lim et al. (2025)（log-prob 相关假设的反例）
   目的：定量刻画无标签代理的结构性失败模式

层 4（同预算公平基线）：Target-Only Best Fixed Budget
   文献来源：本文自定义；受 BEST-Route 公平性讨论启发
   目的：排除"SASC 强只因用了 target 标签"的替代假说

层 5（本文方法）：SASC
   文献来源：本文
   核心对比：vs 同 pool 的 target-agnostic 最优策略
```

---

### 4.9 参考文献索引

[^snell]: Snell et al. (2024). *Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters*. arXiv:2408.03314.

[^frugal]: Chen, Zaharia, Zou (2024). *FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance*. TMLR 2024.

[^eellm]: Chen et al. (2024). *EE-LLM: Large-Scale Training and Inference of Early-Exit LLMs with 3D Parallelism*. ICML 2024.

[^adacot]: Lou et al. (2025). *AdaCoT: Pareto-Optimal Adaptive Chain-of-Thought Triggering via RL*. arXiv:2505.11896.

[^thoughtcal]: Wu et al. (2025). *Thought Calibration: Efficient and Confident Test-Time Scaling*. EMNLP 2025.

[^refrain]: Sun et al. (2025). *Stop When Enough: Adaptive Early-Stopping for CoT Reasoning*. arXiv:2510.10103.

[^corefine]: Jin et al. (2026). *CoRefine: Confidence-Guided Self-Refinement for Adaptive TTC*. arXiv:2602.08948.

[^confcot]: Lewis-Lim et al. (2025). *Can Confidence Estimates Decide When CoT Is Necessary for LLMs?* arXiv:2510.21007.

[^diffadapt]: Ye et al. (2025). *DiffAdapt: Difficulty-Adaptive Reasoning for Token-Efficient LLM Inference*. arXiv:2510.19669.

[^walkrun]: Walk Before You Run! *Concise LLM Reasoning via Reinforcement Learning* (2025). arXiv:2505.21178.

[^survey]: Alomrani et al. (2025). *Reasoning on a Budget: A Survey of Adaptive and Controllable TTC in LLMs*. arXiv:2507.02076.

[^adaptive2026]: *What If We Allocate Test-Time Compute Adaptively?* (2026). arXiv:2602.01070.

[^heuristics2026]: *Adaptive Test-Time Compute Allocation via Learned Heuristics over Categorical Structure* (2026). arXiv:2602.03975.

[^promdiff]: Zhao et al. (2025). *Optimizing Reasoning Efficiency through Prompt Difficulty Prediction*. arXiv:2511.03808.

[^bestroute]: Ding et al. (2025). *BEST-Route: Adaptive LLM Routing with Test-Time Optimal Compute*. ICML 2025. arXiv:2506.22716.

[^alreadyknows]: Zhu et al. (2025). *The LLM Already Knows: Estimating LLM-Perceived Question Difficulty via Hidden Representations*. EMNLP 2025.

[^innerthoughts]: Chételat et al. (2025). *InnerThoughts: Disentangling Representations and Predictions in LLMs*. AISTATS 2025.

---

## 五、关键数字速查表

| 指标 | 数值 | 来源 |
|------|------|------|
| Holdout mixture penalty（utility/regret）| 0.026 / 0.026 | §4.3 |
| SASC k=8 utility gain（Holdout）| +0.036 | §4.4 |
| SASC k=8 power（margin-threshold）| 72.7% | §4.4 |
| z-test k=8 power | 20.2% | §4.4 |
| z-test 需要 90% 功效的 k | ≈129 | §4.4 |
| 停止时 93% 在 k_min=8 停止 | 93% | §4.4 |
| Mixture penalty tightness（Mixed protocol）| 1.000x（exact）| §3 / §4.3 |
| Mixture penalty tightness（4-target holdout）| 1.000x（exact + loose）| §4.3 / Appendix |
| 全局分类准确率 | **28/28** | §4.7 / Appendix |
| 跨模型任务一致性 | 4/5 任务 | §4.7 |
| Prop 3 阈值 α* | ≈ 0.904 | §3 |
| lp_proxy 失败（5/5 环境）| 方向性失败（Pearson r<0 for T6/T8）| §4.6 |

---

## 六、论文结构图

```
§1 Introduction
   └── 问题定位：shift-robust TTC；contributions 7 条

§2 Related Work
   ├── 自适应 TTC（AdaCoT, ThoughtCalibration 等）
   ├── Hidden-state probes / Confidence-gated CoT
   └── 推理效率与 cascade 部署

§3 Problem Setup
   ├── 效用函数 u = y - λc
   ├── Prop 1：Mixture Penalty 下界
   ├── Prop 2：Source Signal Collapse（q_S < 0.5）
   ├── Prop 3：Accuracy-Ceiling Bound（α* ≈ 0.904）
   ├── Target Screening Protocol（三步）
   ├── Remark 1：Two-Regime Taxonomy
   ├── SASC 方法定义（序列停止规则）
   └── Prop 4：Calibration Sample Complexity

§4 Results
   ├── §4.1 Accuracy scoring convention（exact vs loose）
   ├── §4.2 Source composition（S1 坍塌，S2 有效）
   ├── §4.3 Target taxonomy（T4 b1-capture，其余 b0-fallback）
   ├── §4.4 Mixture penalty（显著，下界精确）
   ├── §4.5 Tiny calibration（k=8 生效，功效分析）
   ├── §4.6 Proxy ablations（结构化失败 + lp_proxy 失败）
   └── §4.7 Broad benchmark（28/28，4/5 任务一致性）

§5 Conclusion + Limitations + Future Work

Appendix
   ├── Prop 2/3/4 证明
   ├── tab:env_inventory（28 个环境的完整表）
   ├── tab:mixture_lower_bound（exact+loose tightness）
   ├── tab:lowacc_robustness / tab:lowacc_tightness（5 env holdout）
   ├── sec:logprob_failure（prop:logprob_floor_failure + fig:logprob_scatter）
   ├── tab:broad_two_regime（15 个宽泛基准案例）
   ├── tab:task_consistency（跨模型分类一致性）
   └── 校准难度、SPRT vs margin-rule 对比等
```

---

*生成时间：2026-04-23。如论文有新的轮次改动，需同步更新本文档。*
