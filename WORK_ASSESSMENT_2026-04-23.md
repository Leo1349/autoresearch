# 工作量与创新度评估及改进计划

> 基于截至 2026-04-23 的全项目状态评估
> 实验记录：R001–R091，论文版本：Round 9（32 页，748,078 bytes，零 undefined references）

---

## 一、工作量总览（定量统计）

### 1.1 实验规模

| 类别 | 数量 | 说明 |
|------|------|------|
| 实验运行（Run IDs） | 91 个 | R001–R091，横跨 M0–W3 里程碑 |
| 远端 GPU 实验 | ≈ 38 次 | 包含 S1/S2/T1–T9 各环境的 pilot 和正式跑 |
| 本地分析（no GPU） | ≈ 53 次 | 重新标注、校准分析、散点图、公平基线等 |
| 论文写作迭代 | 9 轮 | Round 1（初稿）→ Round 9（当前） |
| tex 文件改动量 | +320 / −60 行（估计） | 累计含 Round 4-9 所有轮次 |

### 1.2 模型与任务覆盖

| 维度 | 覆盖内容 |
|------|---------|
| 目标模型族 | Qwen2.5（7B/3B/1.5B/0.5B）、Mistral-7B、Phi-4-mini、Gemma-3-4B、Qwen3-8B |
| 任务数据集 | GSM8K、MATH-500、StrategyQA、CommonsenseQA、BBH-4（共 5 个）|
| 环境数量 | 主协议 8 个 + 宽泛基准 15 个 + 低精度 holdout 5 个 = **28 个** |
| 推理预算档位 | b0（直接回答）、b1（短 CoT，≈96 token）、b2（长 CoT/投票）|

### 1.3 理论贡献量

| 贡献 | 形式 |
|------|------|
| 正式命题 | 4 个（Prop 1 混合惩罚、Prop 2 源端坍塌、Prop 3 天花板界、Prop 4 样本复杂度）|
| 推论 | 1 个（cor:mixture_penalty_lower_bound）|
| 备注/机制 | 1 个（Remark 1 双机制 taxonomy）|
| 新 Proposition（Round 9）| 1 个（prop:logprob_floor_failure，准确率地板下 log_prob 失败）|
| 实验证据标签 | O1–O9（9 个独立经验发现）|

### 1.4 代码贡献量

| 模块 | 主要改动 |
|------|---------|
| `eco_thinker/policies/` | structure_aware.py（+log_prob/answer_key 代理），stub.py（+answer_key_by_budget）|
| `eco_thinker/scripts/` | run_router_baseline.py、run_source_target_router.py（+answer_key 传播）|
| `research/local_validation/` | 10+ 个分析脚本（rebuild_labels_loose.py、analyze_log_prob.py、plot_scatter.py 等）|
| `research/` | EXPERIMENT_TRACKER.md（91 行），BASELINE_ANALYSIS.md，多个 phase 分析 |

**工作量综合定级：大型研究项目。** 从头搭建实验框架（eco_thinker），完成 91 个实验运行，构建包含 4 个命题的理论体系，并将全部证据整合为 32 页 ICLR 格式论文——对于单人/小团队来说工作量接近饱和。

---

## 二、创新度评估

### 2.1 各创新点强度评级（9 点量表）

| 创新点 | 评级 | 核心数据支撑 | 当前状态 |
|-------|------|------------|---------|
| **Prop 3 + Remark 1（天花板/地板双机制）** | ⭐⭐⭐⭐⭐ | 28/28 零错，3 个独立研究×3 模型族×5 数据集 | ✅ 最强，可作为 flagship 贡献 |
| **Prop 1 + 混合惩罚紧性（O8）** | ⭐⭐⭐⭐⭐ | tightness=1.000x，exact/loose 双重精确 | ✅ 等号可达，理论成熟 |
| **Prop 2（源端坍塌）** | ⭐⭐⭐⭐ | q_S=0.07 坍塌，q_S=0.43 正常，可事前检测 | ✅ 完整，但仅 2 个源环境 |
| **O7 SASC 操作区间澄清（+prop:logprob_floor_failure）** | ⭐⭐⭐⭐ | 5/5 env lp_proxy 失败，量化 Pearson r | ✅ 有 failure mode 定量化，但无成功代理实验 |
| **O5 跨模型任务一致性** | ⭐⭐⭐⭐ | 4/5 任务跨 3 模型族分类一致 | ✅ 完整 |
| **Prop 4（样本复杂度）** | ⭐⭐⭐ | ceiling distance 预测校准难度，15 案例验证 | ✅ 完整，但直接推导自已知结论 |
| **SASC 方法本身** | ⭐⭐⭐ | k=8 gain=+0.036，93% k_min 停止 | ✅ 有效，但仅 high-accuracy regime |
| **O9 Δu 代数恒等式数值吻合** | ⭐⭐⭐ | T4/T6 4-5 位小数精度 | ✅ 完整，但属 definitional identity |
| **Target Screening Protocol** | ⭐⭐ | 命题 3 的直接工程应用 | ✅ 实用，创新性从属于 Prop 3 |
| **O2 标签免费代理（label-free proxy）** | ⭐⭐ | 代码就绪，failure mode 已定量化 | ⚠️ **原假设（代理有效）被证伪**；仅有失败分析 |

### 2.2 与相关工作的差异化评估

| 本文特色 | vs 最接近工作 |
|---------|-------------|
| 从可观测量 $\alpha(b_0)$ 直接推导分类阈值，无需训练 | vs DiffAdapt（需隐状态探针）、BEST-Route（需查询级路由器）|
| 统一不等式 $\Delta\alpha \leq \lambda\Delta c$ 解释两种机制 | vs 其他工作只分析"是否该用 CoT"，没有区分天花板/地板 |
| 28/28 零错横跨 3 个独立研究 | vs 同类工作通常 1-2 个数据集验证 |
| 校准统计可解释（k=8 功效分析） | vs 大多数自适应推理工作没有明确的样本效率保证 |

### 2.3 综合创新度评分

| 维度 | 得分（/10）| 说明 |
|------|----------|------|
| 理论框架完整性 | 8.0 | 4 命题+2 推论，覆盖预测/校准/失败分析 |
| 实验覆盖广度 | 7.5 | 28 环境，3 模型族，但 main protocol b1-capture 仅 1 个 |
| 实验证据强度 | 7.0 | 核心结论重复验证好，label-free proxy 无成功实验 |
| 相关工作差异化 | 7.5 | 双机制分类角度新颖，代理方案类似已有工作 |
| 论文表达质量 | 7.5 | Round 9 后表述精确，28/28 统一，但部分段落仍拥挤 |
| **综合** | **7.5** | 有实质性贡献，达到顶会 poster 水准，满分 borderline oral |

---

## 三、当前论文的主要缺口（审稿人视角）

### ❌ 缺口 1（最高风险）：主协议 b1-capture 仅单点验证

**问题**：8 个主实验环境中，只有 T4（Qwen2.5-3B on GSM8K）是 b1-capture。"能力差距机制"（弱模型 → b1-capture）只有 1 个数据点，T8（1.5B）和 T9（0.5B）均被证伪。

**审稿人可能说**：*"T4 could be an outlier due to model-task specifics. Show at least one more b1-capture to generalize the capability gap claim."*

**当前缓解**：宽泛基准 15 个案例中有 11 个 b1-capture，任务类型一致性在 3 模型族验证。但这些都是 low-accuracy regime（α(b0)≈0），与 Prop 3 的 high-accuracy regime 机制不同。

---

### ❌ 缺口 2（高风险）：标签免费代理无成功实验

**问题**：论文在 Contributions、§4.6 和 Appendix 均提及 log-prob / answer-disagreement 代理，并描述其理论动机。但 5/5 环境实验均失败（lp_proxy gain = -0.007 ~ -0.058）。prop:logprob_floor_failure 是对失败模式的理论化，不是对代理成功的证明。

**审稿人可能说**：*"The paper proposes label-free proxies but shows they fail in all experiments. This is essentially a negative result reframed as a contribution. The 'future work' framing doesn't save it if the core claim is that proxies are viable."*

---

### ⚠️ 缺口 3（中风险）：Prop 2 证明仅覆盖 two-strategy pool

**问题**：Source Signal Collapse 的严格证明只在 pool-2={always_b0, always_b1} 下成立。对更丰富的策略族（如线性分类器、神经网络路由器）只有定性论证（"b1 预测率为 O(ε)"），无严格证明。

**审稿人可能说**：*"Proposition 2 only covers a trivial two-policy pool. The interesting case (trained classifiers) is only informally argued."*

---

### ⚠️ 缺口 4（中风险）：任务覆盖窄，偏向数学/推理

**问题**：全部 5 个数据集（GSM8K、MATH-500、StrategyQA、CommonsenseQA、BBH-4）都是推理/问答类任务。没有代码生成、文本摘要、翻译等 LLM 的其他主要应用场景。

**审稿人可能说**：*"All experiments use math/reasoning benchmarks where CoT is well-studied. The findings may not generalize to other task types."*

---

### ⚠️ 缺口 5（中风险）：Related Work 角度重叠

**问题**：DiffAdapt/Walk-Before-Run 与 AdaCoT/ThoughtCalibration（已引用）的区分不够清晰。两类文章都在研究"何时用更多推理"，本文引用的角度区分理由较弱。

---

### ℹ️ 缺口 6（低风险）：prop:logprob_floor_failure 的熵公式不够严格

**问题**：当前 Proposition 的第 1 条（ΔLP 的正向偏差来自熵差）只有直觉解释，没有明确的信息论推导（例如 Jensen 不等式界 + KL 散度表达）。

---

## 四、改进计划

### 4.1 优先级矩阵

| 优先级 | 改进项 | 类型 | 预期工时 | 对审稿分影响 |
|--------|-------|------|---------|------------|
| **P1** | 寻找第二个 b1-capture（主协议内）| GPU 实验 | 4-8h | +0.5 分 |
| **P2** | 彻底重定位标签免费代理贡献 | 论文改写 | 2h | +0.3 分 |
| **P3** | Related Work 精确区分（③④类别）| 论文改写 | 1h | +0.1 分 |
| **P4** | prop:logprob_floor_failure 添加熵公式推导 | 理论推导+论文改写 | 2h | +0.2 分 |
| **P5** | Prop 2 扩展到更丰富的策略族（或明确标注局限）| 理论/论文 | 2-4h | +0.1 分 |
| **P6** | 额外任务类型验证（选做）| GPU 实验 | 8-16h | +0.3 分 |

### 4.2 P1：寻找第二个 b1-capture（最关键）

**目标**：在主协议（high-accuracy to mid-accuracy regime）中找到第二个 Δu > 0 的环境，加强能力差距机制的泛化性。

**方案 A：换任务，保持模型（推荐，零 GPU 成本）**

宽泛基准已证明 Qwen3-8B、Phi-4-mini、Gemma-3-4B 在 GSM8K 均为 b1-capture（Δα > λΔc）。宽泛基准使用的是 exact-accuracy（low-accuracy regime）。若在 **high-accuracy, large n=256 split** 下重跑：
- 选 **Qwen2.5-7B on GSM8K b1-capture 配置**：S2 本身是 b1-capture（宽泛基准 Δα=0.328），但 S2 在主协议中扮演 source 角色。
- 更好的选择：**T10 = Qwen2.5-7B on StrategyQA**，StrategyQA 在 3/3 模型族均为 b1-capture。在 high-accuracy regime 下理论预测：若 α(b0) < α* ≈ 0.904 且 Δα > λΔc，则 b1-capture。

**方案 B：换模型（需 GPU）**

- **T11 = Phi-4-mini on BBH-4**：宽泛基准中 Φ4-mini/BBH4 Δα=0.250，是最强的 b1-capture signal 之一。
- 在 256-example pilot 下，预计 α(b0) ≈ 0.4（mid-accuracy），Δu 应显著正。

**推荐路径**：
1. 先检查已有宽泛基准数据：提取 Phi-4-mini/GSM8K 或 Qwen3-8B/StrategyQA 的 256 个样本标签，直接计算高精度 regime 下的 Δu（**零 GPU，0.5h**）
2. 如宽泛基准 n=32 太小，启动 T10/T11 远端 256-example pilot（**≈4h GPU**）

```bash
# 方案 B 命令
python -m eco_thinker.scripts.run_budget_suite \
    --model "microsoft/phi-4-mini" \
    --env_name T11 \
    --task eco_bbh4_direct \
    --docs 256 \
    --log_prob \
    --output-prefix 2026-04-24_pilot_t11_phi4mini_bbh4
```

**成功标准**：Δu(b1-b0) > 0.02 且 α(b0) < 0.90（进入 Prop 3 可预测区间）。

---

### 4.3 P2：彻底重定位标签免费代理贡献

**现状分析**：目前论文在 §4.6 和 Appendix 仍有"label-free proxies as viable approach"的残留语气。Round 9 加入了 prop:logprob_floor_failure，但与前文的正向叙述存在张力。

**推荐改写方向**：

| 位置 | 当前语气 | 改写为 |
|------|---------|-------|
| §4.6 第 1 段 | "我们提出 log-prob 和 answer-disagreement 两种代理" | "我们测试两种理论动机的代理，发现两者在 accuracy-floor regime 均系统性失败——这本身构成一个独立的负面结果" |
| Contributions（intro）| "label-free infrastructure ready for experiments" | 删除或降级为"发现 floor regime 下 log-prob 失效的定量刻画" |
| Appendix log-prob theory | 正向理论预测 | 加前缀"We initially hypothesized...but find that..." |

**避免**：不要把失败重新包装成隐含"只需要换成 high-accuracy regime 就能成功"——这需要实验证据。

---

### 4.4 P3：Related Work 角度区分

**当前问题**：引用了 DiffAdapt (2510.19669) 和 Walk-Before-Run (2505.21178) 作为"难度自适应"类，但引用位置和论述与 AdaCoT/Confidence-CoT 类存在角度混淆。

**改写目标**（在 §2 Related Work 中）：

```
明确分三段：
1. 查询级路由（BEST-Route, LLM routing）：输入级决策，无跨环境迁移问题
2. 模型置信度门控（Confidence-CoT, DiffAdapt）：用模型内部信号，本文用环境外部统计量
3. 学习型分配（AdaptiveTTC, Walk-Before-Run）：需要训练，本文 k=8 无训练
```

---

### 4.5 P4：prop:logprob_floor_failure 添加熵公式推导

**当前状态**：命题的第 1 条依赖直觉解释（"b1 生成的每 token 熵低于 b0"）。

**推荐补充**（在 Appendix sec:logprob_failure 的 proof 段）：

设 $X_t$ 为第 $t$ 个 token，$H_k = -\mathbb{E}[\log P(X_t \mid b_k, x)]$ 为预期熵：

$$\mathbb{E}[\text{LP}(b_1) - \text{LP}(b_0)] = -H_1 + H_0 = H_0 - H_1$$

当 b1（有 CoT 结构）比 b0（直接回答）产生更确定的生成分布时，$H_0 > H_1$，故 ΔLP 期望为正——**与答案是否正确无关**。

这个推导将"直觉"变成可验证的信息论陈述（$H_0 > H_1$ 可实际测量）。

---

### 4.6 P5：Prop 2 局限性明确标注

**当前**：Appendix 的证明草稿对 richer policy family 只有定性论证。

**改写**：在 Prop 2 的 remark 中加一句：
> *The formal proof covers the pool-2 case; for richer ERM families (e.g., linear classifiers), we conjecture the b1-prediction rate is $O(q_S)$, but this extension is left for future work.*

这比当前含糊的"定性论证"更诚实，也更容易被审稿人接受。

---

### 4.7 P6：额外任务类型（选做，视时间而定）

如果有 GPU 时间和时间窗口，推荐的扩展方向：

| 任务类型 | 模型 | 预期行为 | 理由 |
|---------|------|---------|------|
| 代码生成（HumanEval）| Qwen2.5-Coder-7B | b0-fallback（短 CoT 对代码无效）| 验证 MATH-500 类机制在代码上成立 |
| 文本摘要（XSum/CNN-DM）| Qwen2.5-7B | b0-fallback（摘要无需推理链）| 进一步强化"任务类型决定区间" |

但这不是论文的短板——当前任务覆盖对于 TTC（test-time compute）领域已足够有代表性。

---

## 五、改进计划执行路线图

```
2026-04-24（今天）：
├── P3 Related Work 改写（1h，零 GPU）
├── P2 代理贡献重定位（2h，论文改写）
└── P5 Prop 2 局限标注（0.5h，1 句话改写）

2026-04-24 至 04-25：
├── P4 熵公式推导（2h，数学推导 + appendix 改写）
└── P1-方案A 检查宽泛基准数据（0.5h，零 GPU）
    └── 如不足 → 启动 T11 GPU 实验（4h GPU）

2026-04-25（编译验证）：
└── 整合所有 P2-P5 改动 → pdflatex × 4 → 验证

2026-04-26+（选做）：
└── P6 代码生成任务验证（需 GPU 预约）
```

---

## 六、综合评价总结

### 工作量：大，合理

从空白出发，91 个实验运行、4 个命题、28 个环境验证、32 页论文——这是一个完整的研究周期。工作量适合 1 篇 ICLR/NeurIPS/ICML 投稿，不过于冗余也不明显不足。

### 创新度：7.5/10，有条件提升至 8.0+

**当前最强贡献**（值得 spotlight 的核心）：
1. 双机制 taxonomy（天花板/地板）+ 28/28 验证——这是最罕见的"零错误"理论预测
2. Mixture penalty 下界的精确等号——从不等式到等式，理论成熟度质变

**当前最弱点**（限制总分）：
1. 主协议 b1-capture 单点——能力差距机制的泛化性存疑
2. 标签免费代理贡献的重新定位——当前框架自相矛盾

**若完成 P1+P2**：综合评分可提升至 8.0/10，具备顶会 oral 竞争力。

---

*本文档：2026-04-23 生成。下次更新时机：P1 实验完成后（预计 2026-04-25）。*
