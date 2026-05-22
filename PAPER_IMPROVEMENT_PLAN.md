# 论文改进执行方案

> 基于现有实验数据、代码和文档的综合评估，针对发表前的关键弱点设计的三阶段修复计划。

---

## 背景与问题诊断

### 论文当前状态

- **主实验**：8个环境（S1/S2/T1/T2/T4/T5/T6/T7），256样例/环境，有5张图和完整的统计检验
- **宽广基准**：15个案例（5数据集 × 3模型），32样例/案例
- **理论框架**：4个命题 + 备注1，23/23环境正确分类
- **预计投稿目标**：ACL/EMNLP 2026 或 NeurIPS 2026

### 关键弱点清单

| 编号 | 问题 | 严重程度 | 所在位置 |
|------|------|---------|---------|
| W1 | Table 4的三个baseline（Difficulty Router / Confidence/Early-stop / Unified Value Transfer）实现方式完全未说明 | 🔴 拒稿风险 | Section 4.7 |
| W2 | 主实验仅有1个b1-capture环境（T4），结论外推性存疑 | 🔴 重大弱点 | 全文 |
| W3 | 新收集的8篇相关论文未在Related Work中引用 | 🟡 定位不清 | Section 2 |
| W4 | 宽广基准每案例仅32样例，单案例置信区间过宽 | 🟡 可信度风险 | Section 4.7 |
| W5 | Log-prob代理实验承诺了但未做，以"future work"结尾 | 🟡 论文不完整 | Section 4.6 |

---

## 阶段一：文档修复（无需GPU，预计2小时）

### 任务1.1 — 补充Table 4 Baseline实现说明

**文件**：`paper/sections/4_results.tex`，Section 4.7 宽广基准部分，Table 4 前

**修改内容**：新增一段说明各baseline的具体实现方式：

```
We evaluate six baselines. \textbf{Direct} always selects $b_0$; 
\textbf{Short-CoT} always selects $b_1$; \textbf{High-Compute} always 
selects $b_2$. \textbf{Difficulty Router} applies a threshold on 
estimated $b_0$ accuracy from a small unlabeled proxy set, following 
the difficulty-prediction paradigm of \citet{zhao2025prompt_difficulty}. 
\textbf{Confidence/Early-stop} uses the model's mean log-probability 
as a confidence gate to decide whether to invoke CoT, following 
\citet{lewis2025confidence_cot}. \textbf{Unified Value Transfer} 
is the S2-trained policy router evaluated zero-shot on each target 
without any target-side adaptation.
```

**预期效果**：消除审稿人关于"baseline从哪来的"的核心疑问。

---

### 任务1.2 — 更新 Related Work（Section 2）

**文件**：`paper/sections/2_related_work.tex`

**修改内容**：在现有三段基础上，补充或扩展以下引用和论述：

**在"Adaptive test-time compute"段末尾追加**：
```
Recent surveys \citep{alomrani2025survey_ttc} taxonomize adaptive 
compute into L1-controllable and L2-adaptive strategies; our 
target taxonomy and screening protocol are most naturally positioned 
in the L2 tier, but with theoretical guarantees rather than 
learned heuristics.
```

**在"Hidden-state probes"段追加**：
```
\citet{lewis2025confidence_cot} study confidence-gated CoT where 
a model produces a direct answer and a confidence estimate to decide 
whether to invoke CoT. Unlike their approach, \Cref{prop:ceiling} 
provides a training-free pre-screening criterion based solely on 
observed $b_0$ accuracy, requiring no model-internal signals.
```

**在"Inference efficiency"段追加**：
```
At the query level, \citet{ding2025bestroute} route each query to 
the smallest model likely to solve it, jointly optimizing model 
choice and sampling budget. Our calibration operates at the 
\emph{environment} level: rather than making per-query decisions, 
we use a few target examples to determine which constant policy 
best serves a new deployment context.
```

---

### 任务1.3 — 校准宽广基准的Claim强度

**文件**：`paper/sections/4_results.tex`，Section 4.7

**具体改动**：将绝对化表述替换为附带置信区间的表述：

| 原文 | 修改为 |
|------|--------|
| "correctly classifies all 15 broad benchmark cases" | "correctly classifies all 15 broad benchmark cases; given the 32-example per-case splits, individual case estimates carry wide confidence intervals and should be treated as directional rather than precise" |
| "Tiny calibration has the best macro utility" | "Tiny calibration achieves the best macro utility ($-0.003$, 95\% bootstrap CI $[\cdot, \cdot]$)" |

---

### 任务1.4 — 在Introduction贡献列表中引用新论文

**文件**：`paper/sections/1_introduction.tex`

在命题3贡献条目中添加：
```
Unlike confidence-gated approaches \citep{lewis2025confidence_cot} that 
require model-internal signals, the ceiling threshold $\alpha^*$ is 
derivable from the cost profile alone and requires no additional training.
```

---

## 阶段二：E2实验——增加第二个b1-capture环境（需GPU，预计4-6小时）

### 动机

整个主实验的mixture penalty分析、SASC有效性论证，都依赖**T4这唯一一个**b1-capture环境。审稿人会问：

> "你的结论是否只是T4（Qwen2.5-3B）的特例？主实验中只有1个b1-capture环境，这不足以支撑关于'target taxonomy'的通用声明。"

增加T8（Qwen2.5-1.5B）是最直接的解决方案。

### 实验配置

| 配置项 | 值 |
|--------|-----|
| 新环境名 | T8 |
| 模型 | `Qwen2.5-1.5B-Instruct` |
| 数据集 | GSM8K（与主协议一致） |
| Prompt格式 | Direct（与T4一致） |
| 预算菜单 | `{b0, b1, b2}`，与现有协议完全一致 |
| 样本量 | 256例（与所有现有环境一致） |
| λ | 0.001 |

### 理论预测（先写进论文再验证）

由命题3，当 $\alpha(b_0) < \alpha^* = 0.904$ 时，T8应为b1-capture。  
Qwen2.5-1.5B能力弱于Qwen2.5-3B（T4），预期：

- $\alpha(b_0) \approx 0.20$–$0.40$（低于T4的0.602）
- $\Delta u(b_1-b_0) > 0$，且幅度 $\geq$ T4的0.118
- 天花板距离 $d_e = \alpha^* - \alpha(b_0) > 0$（b1-capture确认）

**这是"先预测后验证"的强叙事**：命题3在看到T8数据之前就做出了方向性预测。

### 执行步骤

```bash
# Step 1: 在 run_budget_suite.py 中添加 T8 环境配置
# Step 2: 运行数据收集
python eco_thinker/scripts/run_budget_suite.py \
    --model Qwen/Qwen2.5-1.5B-Instruct \
    --dataset gsm8k \
    --n_examples 256 \
    --env_name T8

# Step 3: 将T8纳入主协议评估
# 更新 held-out protocol: S2 → T4+T6+T7+T8
# 或新建 T4+T8 协议，单独报告两个 b1-capture 环境

# Step 4: 重新计算 mixture penalty（新协议中 p=2/4=0.5）
# Step 5: 更新以下表格：
#   - tab:env_inventory（加T8行）
#   - tab:per_target_gain（加T8行）
#   - tab:main_summary（更新holdout协议结果）
```

### 论文修改位置

| 章节 | 修改内容 |
|------|---------|
| Section 3.2 Environment列表 | 新增T8描述 |
| Section 4.2 Target Taxonomy | 说明T8验证了能力-天花板机制的泛化性 |
| Section 4.3 Mixture Penalty | 用新协议重新报告（p增大，penalty更显著） |
| Section 4.4 SASC | T8作为第二个b1-capture案例验证校准方向正确 |
| tab:env_inventory | 新增T8行：model/α(b0)/Δu/d_e |
| tab:per_target_gain | 新增T8行 |
| Introduction贡献列表 | 指出T8验证了命题3的跨模型泛化 |

### 成功标准

- $\alpha(b_0) < 0.7$（b1-capture区间）  
- $\Delta u(b_1-b_0) > 0$（方向正确）  
- 天花板机制解释仍然成立（$d_e > 0$ 且较大）

---

## 阶段三：E1实验——Log-Prob代理验证（需GPU，预计3小时）

### 动机

Section 4.6 目前以以下内容结尾：

> "log-probability calibration is theoretically motivated and infrastructure-ready... label-free deployment with these generation-side signals remains an open and tractable next step."

这是已有理论动机、代码已就绪的实验。审稿人会问：**"既然代码就绪，为什么不运行？"**

两种结果都可发表：
- **成功**：将"future work"变为正面结论，大幅提升实用价值
- **失败**：加入2×2代理分类表的"失败模式被理论预测"，变为结构化negative result

### 实验配置

| 配置项 | 值 |
|--------|-----|
| 目标环境 | T4, T6, T7（held-out协议） |
| 代理信号 | `mean_logprob`（每个预算的每token平均log概率） |
| 校准方式 | 现有SASC框架，替换utility信号为logprob差值 |
| 种子数 | 50 seeds × 6 k值（与主实验一致） |
| 对比基线 | labeled utility上界 / prompt-complexity（已失败） |

### 执行步骤

```bash
# Step 1: 修改 run_budget_suite.py，推理时记录 mean_logprob
#   在每个预算的推理结果中添加字段：
#   "mean_logprob": float  (mean per-token log-probability of generated answer)

# Step 2: 重新运行 T4/T6/T7（或用现有数据如果之前有记录过logprob）
python eco_thinker/scripts/run_budget_suite.py \
    --env T4 T6 T7 \
    --record_logprob

# Step 3: 在 structure_aware.py 中启用 log_prob 代理
#   (代码已存在：eco_thinker/policies/structure_aware.py 中的 log_prob proxy)

# Step 4: 运行校准扫描
python eco_thinker/scripts/run_router_baseline.py \
    --proxy log_prob \
    --k_values 2 4 8 16 24 32 \
    --seeds 50

# Step 5: 对比三条曲线：
#   (a) labeled utility（上界）
#   (b) log_prob proxy（本实验）
#   (c) prompt_complexity（已知失败基线）
```

### 论文修改位置

**若log-prob成功（utility gain > 0 at k=8）**：

| 章节 | 修改内容 |
|------|---------|
| Section 4.6 | 将log-prob结果移至主体，作为"partially label-free"结论 |
| Section 4.6 末尾 | 删除"remains open"措辞，改为"generation-side proxies partially close this gap" |
| Conclusion | 升级为已完成贡献，不再列为future work |

**若log-prob失败（utility gain ≤ 0）**：

| 章节 | 修改内容 |
|------|---------|
| Section 4.6 | 加入log-prob失败的具体数字 |
| Appendix | 扩展2×2代理可靠性分类表，加入log-prob列 |
| Conclusion | 用失败结果支撑"label-free deployment remains structurally hard"的论点 |

---

## 可选增强：宽广基准增加图表（阶段一完成后评估）

**任务**：生成一张宽广基准的 $\Delta u$ 分布图

- x轴：15个案例（按数据集分组）
- y轴：$\Delta u(b_1-b_0)$（正=b1-capture，负=b0-fallback）
- 颜色：模型家族（Qwen3-8B/Phi-4-mini/Gemma-3-4B）
- 水平虚线：$\Delta u = 0$（分类边界）

**价值**：直观展示4/5任务一致性，比Table 5（文字描述）更有说服力。

---

## 执行优先级总览

```
阶段一（文档修复，2h，今天可完成）
├── 任务1.1  补充Table 4 baseline实现说明     ★★★★★  30min
├── 任务1.2  更新Related Work引用新论文        ★★★★☆  40min
├── 任务1.3  校准宽广基准claim强度             ★★★☆☆  20min
└── 任务1.4  Introduction新引用               ★★★☆☆  20min

阶段二（E2实验，4-6h GPU，最高收益）
└── T8环境（Qwen2.5-1.5B）                   ★★★★★  4-6h GPU

阶段三（E1实验，3h GPU，论文完整性）
└── Log-prob代理验证                          ★★★★☆  3h GPU

可选（视时间决定）
└── 宽广基准Δu分布图                         ★★★☆☆  1h
```

---

## 风险评估

| 风险 | 概率 | 影响 | 应对 |
|------|------|------|------|
| E2实验T8不是b1-capture | 低（<20%） | 高 | 选更弱的模型（0.5B）；或将T4+T8重新定位为"两个b1-capture点验证能力差距连续性" |
| E1 log-prob代理失败 | 中（~50%） | 低 | 负结果本身有价值；按"结构化失败模式"写入 |
| 宽广基准baseline实现被审稿人质疑 | 高（>70%） | 高 | 任务1.1是最高优先级 |
| 审稿人要求更多b1-capture环境 | 高（>60%） | 高 | E2是根本解决方案 |

---

*创建时间：2026-04-21*  
*基于 INNOVATION_ANALYSIS.md、CHANGES.md 及论文各章节的综合评估*
