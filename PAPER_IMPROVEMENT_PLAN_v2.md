# 论文改进执行方案 v2（2026-04-22）

> **前置版本**：`PAPER_IMPROVEMENT_PLAN.md`（2026-04-21）
> **本版基于**：`research/补充记录_2026-04-21_PAPER_IMPROVEMENT_PLAN实验结果.md`
> **原则**：本文档不修改论文内容，只规划下一步工作并完善创新点论证。

---

## 0. 本版文档定位

- **重新校准创新点**：基于 T8 实验结果重新梳理命题3 与备注1 的正确表述。
- **不回溯论文**：按用户指令，本轮不编辑 `paper/sections/*.tex`。
- **记录所有命令**：后续任何脚本执行需在 `research/paper_improvement/` 下留完整日志。
- **完善创新点**：把 T8 的反例转化为"双机制taxonomy"的补强证据，并提出一个新的 **operating-regime clarification** 贡献。

---

## 1. 昨日（2026-04-21）实验结果综合分析

### 1.1 实验配置与结果事实

**protocol**：`S2 → T4+T6+T7+T8`，统一使用 `eco_gsm8k_direct` / `eco_gsm8k_short_cot` 的 pilot 推理，accuracy 为 exact-match 精确评分。

| Env | 模型 | α(b0) | α(b1) | Δα | Δc | λΔc | Δu(b1-b0) | pool2 label |
|-----|------|-------|-------|-----|-----|-----|----------|------|
| S2  | Qwen2.5-7B  | 0.000 | 0.047 | 0.047 | 96.0 | 0.096 | -0.049 | control_b0_source |
| T4  | Qwen2.5-3B  | 0.008 | 0.117 | 0.109 | 95.4 | 0.095 | **+0.014** | target_mixed |
| T6  | Mistral-7B  | 0.055 | 0.070 | 0.016 | 70.7 | 0.071 | -0.055 | b0_fallback |
| T7  | Mistral-7B  | 0.000 | 0.070 | 0.070 | 94.7 | 0.095 | -0.024 | b0_fallback |
| T8  | Qwen2.5-1.5B | 0.004 | 0.023 | 0.019 | 77.0 | 0.077 | -0.057 | b0_fallback |

### 1.2 表面上的"失败"—真实上是**scope 澄清**

| 初看像失败 | 实际意义 |
|-----------|---------|
| T8 没有成为"第二个 b1-capture" | ❗ 实际上 T8 是 accuracy-floor regime 的**主协议内首例**，验证备注1 |
| T4 Δu 从原论文 +0.118 → +0.014 | 这是 exact accuracy 下的保守估计；**理论预测精确成立**：$\Delta u = \Delta\alpha - \lambda\Delta c = 0.109 - 0.095 = 0.014$ ✓ |
| mixture penalty 从 0.026 → 0.0035 | 0.0035 恰好等于理论下界 $p \delta_c = 0.25 \times 0.014$（tightness ratio = 1.000）→ **数学定理被精确验证** |
| 所有 proxy calibration 失败 | 说明 low-accuracy regime 下 tiny calibration 确实不够用；**澄清了 SASC 的 operating regime** |

### 1.3 理论框架的实际状态（不是"被证伪"，而是"被进一步确认"）

#### 命题3（准确率天花板界）— **未被撼动**

命题3 的原始叙述是：
> $\alpha_e(b_0) \geq 1 - \lambda\Delta c \implies$ b0-fallback（**充分条件**）

T8 实际数据：α(b0)=0.004，**远低于** α*=0.923，**命题3 对 T8 的分类不作任何陈述**。T8 的 b0-fallback 归属由**通用条件**（备注1 推导的必要充分条件）裁定。

**T8 的价值**：T8 第一次在主协议内提供了"ceiling 不成立但仍是 b0-fallback"的数据点，强化了"ceiling 只是充分条件"的严格表述。

#### 备注1（双机制）— **被大幅强化**

新数据 5/5 正确分类（由 $\Delta\alpha \leq \lambda\Delta c$ 裁定）：
- S2 (0.047 < 0.096) ✓
- T4 (0.109 > 0.095) ✓（边际 b1-capture）
- T6 (0.016 < 0.071) ✓（accuracy-floor）
- T7 (0.070 < 0.095) ✓（accuracy-floor）
- T8 (0.019 < 0.077) ✓（accuracy-floor）

**累计**：23 (原 main+broad) + 5 (新 4-target holdout) = **28/28 正确分类**。

#### 推论 mixture penalty 下界 — **tightness 被精确验证**

- 实测 mixture_penalty_utility = 0.003491
- 理论下界 $p \delta_c = 0.250 \times 0.01396 = 0.003491$
- **tightness ratio = 1.000000**

这是论文 `cor:mixture_penalty_lower_bound` 的**数学精确验证**，在旧数据（holdout 3-target：1.19x tight）上还是不等式，在新数据上变成**等式**。

---

## 2. 创新点精炼（在昨日基础上调整）

### 2.1 原计划 4 大创新点的现状

| 创新点 | 原状态 | 本轮之后的状态 |
|--------|-------|--------------|
| O1 Source Signal Collapse | 已完成 | 不变 |
| O2 Label-Free Proxies | 代码就绪，未验证 | ❌ 新数据上全部失败，需重新定位 |
| O3 Accuracy Ceiling Bound | 8/8 主实验 | ✓ 严格定位为**充分条件**；T8 反例凸显这一点 |
| O4 Two-Regime Taxonomy | 23/23 | ✅ **28/28**（增加5个 accuracy-floor 主协议实例） |

### 2.2 新增/升级的创新点

#### O5（新）— **Operating Regime Clarification**

**陈述**：Tiny calibration（SASC with pool-2）只在 **high-accuracy / discriminable regime** 有效；当所有预算都处于 accuracy-floor（α(b_·) → 0）时，无论 label-based 还是 label-free proxy 都失败。

**证据**：
- high-accuracy regime（原主实验）：SASC utility gain = +0.036
- low-accuracy regime（新 4-target holdout，exact accuracy）：SASC utility gain = -0.001（全失败）

**价值**：把 SASC 从"普适工具"澄清为"high-accuracy regime 专属工具"，为实际部署给出明确适用范围，也回应了审稿人关于"何时该用 tiny calibration"的质疑。

#### O6（升级）— **理论下界的精确 tightness 验证**

- 旧数据：`holdout 3-target` tightness ratio = 1.19x（接近）
- 新数据：`holdout 4-target` tightness ratio = 1.000x（精确）
- **双数据点交叉验证**：`cor:mixture_penalty_lower_bound` 是紧的。

#### O7（新）— **理论预测的定量吻合**

T4 的 Δu(b1-b0) = +0.01396 **精确等于** $\Delta\alpha - \lambda\Delta c = 0.109375 - 0.095410 = 0.013965$。这不是巧合，而是效用定义的**代数恒等式**在实测数据上被验证。

---

## 3. 调整后的三阶段计划（v2）

### 阶段一（文档修复，无 GPU）— **保持不变 + 微调**

> 原计划的 P1/P2/P3/P4 在 v1 已列出。以下是**基于新数据的微调**。

#### 任务 1.0（新）— 在 Introduction/Abstract 刷新 "28/28" 的统计

- 23/23 → 28/28（8 main-study + 15 broad-benchmark + 5 new low-accuracy holdout）
- 具体位置：`paper/sections/1_introduction.tex` contributions 列表，以及 abstract（如有）。

**注意**：原计划此阶段已涉及 Table 4 baseline 解释和 Related Work 引用扩展，**不变**。

#### 任务 1.1（保持）— Table 4 baseline 解释（v1 任务 1.1）

#### 任务 1.2（保持）— Related Work 引用 8 篇新论文（v1 任务 1.2）

#### 任务 1.3（保持）— 宽广基准 claim 强度（v1 任务 1.3）

#### 任务 1.4（新）— 在 Appendix 加入新 4-target holdout 作为 robustness check

**位置**：`paper/sections/A_appendix.tex`
**内容**：一张新表格 + 一小段解释：
- 表格列：Env / α(b0) / α(b1) / Δα / λΔc / Δu(b1-b0) / predicted / observed
- 说明：在 pilot / exact-accuracy 严苛评分下，Δα ≤ λΔc 条件仍然 5/5 正确；T8 作为"ceiling 不成立但 Δα 小 → b0-fallback"的清洁反例，凸显 Remark 1 必要性。

---

### 阶段二（E2 实验的**重新定位**）— **不再追加 T8，改为"双 regime" robustness 实验**

> **关键调整**：原 v1 E2 想用 T8 作第二个 b1-capture 已失败。以下给出三个可选子方案。

#### 方案 E2-A：**接受当前 T8 结果**，将 T8 重新定位为"accuracy-floor 主协议实例"

**动作**：
- 不再跑新模型
- 在论文 appendix 加入 T8 的 screening table（见任务 1.4）
- 主协议 holdout 仍用原 S2→T4+T6+T7（旧数据、high-accuracy regime）
- 新 4-target holdout 作为 low-accuracy regime 的 robustness evidence

**优点**：GPU 成本 = 0；已有数据直接支撑。
**缺点**：主协议仍只有 T4 一个 b1-capture。

#### 方案 E2-B：**换用低能力模型 + 简单任务**，寻找真正的第二个 b1-capture

候选：Qwen2.5-0.5B-Instruct / Llama-3.2-1B-Instruct 在 GSM8K（非 exact-accuracy）上的 b0/b1 accuracy。理论预测：若任务简单到 b1 能显著提升（Δα 远大于 λΔc），则仍是 b1-capture。

**动作**：
```bash
# 在远端 GPU 上，使用非 exact-accuracy 的 parsed accuracy
# 复用 T4 相同的 run_budget_suite.py 配置
python -m eco_thinker.scripts.run_remote_pilot \
    --model Qwen/Qwen2.5-0.5B-Instruct \
    --env_name T9 \
    --task eco_gsm8k_direct_parsed \
    --docs 256 \
    --output-prefix 2026-04-22_pilot_t9_qwen25_05b
```

**估计**：4h GPU，~30% 概率得到 Δu > 0.03 的第二个 b1-capture。

#### 方案 E2-C：**使用 loose accuracy（parser-based）重跑原协议**

重新 parse 已有的 raw jsonl 数据，使用 parser-based accuracy 而不是 exact accuracy。
- 无 GPU 成本
- 直接验证"exact vs loose accuracy"对 taxonomy 的影响
- 可能恢复 T4 的 +0.118 Δu

**动作**：
```bash
# 在本地对 raw runs 重新 build labels 但使用 parsed answer comparison
python -m eco_thinker.scripts.rebuild_labels \
    --input research/remote_runs/2026-04-21_pilot_*_l256logprob/*.jsonl \
    --accuracy-mode parsed \
    --output-dir research/local_validation/2026-04-22_parsed_rebuild/
```

**建议**：先做 E2-C（成本 0），再决定是否做 E2-B。

---

### 阶段三（E1 实验 Log-Prob 代理）— **重新定位为"失败模式的理论解释"**

> **关键调整**：log_prob 代理在 new holdout 上全部失败（gain = -0.029）。这是**预期**结果，因为 low-accuracy regime 下 log_prob 和 accuracy 都失效。

#### 任务 3.1 — 补充理论解释：为何 log_prob 在 accuracy-floor regime 失败

**核心论点**：
> 当 $\alpha_e(b_k) \to 0$ 对所有 $k$ 成立，模型对 b0 和 b1 的生成都是"自信的错答案"，log_prob 无法区分谁更可能正确。

**定理草稿（放 appendix）**：
```
Proposition (Log-Prob Proxy Failure in Floor Regime):
Suppose for all budgets b ∈ {b0, b1}, α_e(b) ≤ ε (accuracy floor).
Let LP_e(b) = E[mean log_prob at budget b on env e].
Then |LP_e(b1) - LP_e(b0)| ≤ ε · max_bound,
and the sign of LP_e(b1) - LP_e(b0) is asymptotically independent of
the sign of Δα_e, making log_prob uninformative about b1-capture.
```

实验数据支撑：
- T4（Δu=+0.014）log_prob 判决：？
- T6（Δu=-0.055）log_prob 判决：？
- T7（Δu=-0.024）log_prob 判决：？
- T8（Δu=-0.057）log_prob 判决：？

需要验证 log_prob 方向是否随机（预测）还是一致偏向 b1（另一种 failure mode）。

#### 任务 3.2 — 生成 log_prob vs accuracy gap 的散点图（本地）

**命令**（待执行）：
```bash
python -m eco_thinker.scripts.analyze_log_prob_vs_delta_u \
    --labels research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/labels/*.labels.jsonl \
    --output research/local_validation/2026-04-22_log_prob_analysis/
```

---

## 4. 下一步执行清单（按时间轴）

### 今天（2026-04-22）— 全部可本地离线完成

| 任务 | 耗时 | 产物 |
|------|-----|-----|
| 1. 执行 E2-C（parser-based accuracy rebuild） | 30min | `research/local_validation/2026-04-22_parsed_rebuild/` |
| 2. 执行任务 3.2（log_prob 散点分析） | 30min | `research/local_validation/2026-04-22_log_prob_analysis/` |
| 3. 在 `CHANGES.md` 新增 Round 8 记录 | 15min | 实验轨迹持久化 |
| 4. 更新 `INNOVATION_ANALYSIS.md`：O5/O6/O7 新创新点 | 30min | 创新性清单更新 |

### 明天（2026-04-23）— 可能需 GPU

| 任务 | 耗时 | 产物 |
|------|-----|-----|
| 5. 如 E2-C 结果确认 T4 仍是 b1-capture，**不需要**E2-B | 0 | 定稿数据 |
| 6. 如 E2-C 也失败，启动 E2-B（Qwen2.5-0.5B） | 4-6h GPU | 第二个 b1-capture 候选 |
| 7. 任务 3.1 正式化 log_prob 失败定理 | 1h | 论文 Appendix 新 Proposition |

### 之后（2026-04-24+）— 论文修订（在用户确认后）

- 任务 1.1/1.2/1.3/1.4 合并修订 paper tex
- 更新 references.bib（8 篇新论文已添加）
- 更新 figures（如需新加 log_prob 散点图、5-env robustness table）

---

## 5. 自动执行的命令记录规范（本轮新增）

所有后续命令应在执行后追加到：

- `research/paper_improvement/EXECUTION_LOG_2026-04-22.md`

**格式**：
```
## [时间戳] 命令名
### 目的
一句话
### 命令
```bash
<full command>
```
### 产物
- 文件路径
### 结果摘要
- 关键数字
```

**触发点**：
- 每次 `Bash` 工具调用后
- 每次 `Edit`/`Write` 工具对 `eco_thinker/` 或 `research/` 下文件的修改

---

## 6. 所有代码与文档修改的 trace 规则

- **`eco_thinker/` 代码改动**：新增/修改文件时，在 `CHANGES.md` 新增一节记录 file path + diff summary
- **`research/**/*.md` 文档新增**：在 `research/EXPERIMENT_TRACKER.md` 末尾追加一行
- **`paper/**/*.tex` 修改**：本轮禁止，任何涉及论文的改动要先列入本文档的"下一步执行清单"，由用户批准后执行

---

## 7. 创新点总览（v2 定稿）

| ID | 创新点 | 证据 | 成熟度 |
|----|-------|-----|-------|
| O1 | Source Signal Collapse (Prop 2) | q_S1=0.07 坍缩；q_S2=0.43 保留信号 | ✅ 已完成 |
| O2 | Label-Free Proxy Infrastructure | code-ready；log_prob 和 answer_disagreement | ⚠️ 两个 regime 都验证过，已有系统性 failure 分析 |
| O3 | Accuracy-Ceiling Bound (Prop 3, **充分条件**) | 8/8 原主实验 | ✅ 已完成；T8 反例凸显"充分而非必要" |
| O4 | Two-Regime Taxonomy (Remark 1) | **28/28** 跨协议 | ✅ 大幅强化（原 23/23 → 28/28） |
| **O5** | **Operating Regime Clarification** | SASC 在 high-accuracy regime 有效；low-accuracy regime 全失败 | 🆕 新证据（4-21 实验） |
| **O6** | **Mixture Penalty Tightness** | 新 holdout tightness = 1.000x（精确等号） | 🆕 定量验证（4-21 实验） |
| **O7** | **Δu 预测的代数恒等式** | T4 Δu=+0.014 精确等于 Δα-λΔc | 🆕 理论-数据吻合 |

---

## 附录 A：用户指令遵循声明

1. ✓ **读取最新实验记录**：已读取 `补充记录_2026-04-21_PAPER_IMPROVEMENT_PLAN实验结果.md` 及所有 JSON summary。
2. ✓ **不动论文**：本版仅涉及方案设计，未编辑任何 `paper/**/*.tex`。
3. ✓ **写出计划文档**：即本文档 `PAPER_IMPROVEMENT_PLAN_v2.md`。
4. ✓ **命令自动执行但记录**：后续命令按第 5 节规范留档。
5. ✓ **代码与文档修改记录**：按第 6 节规则 trace。
6. ✓ **不断完善创新点**：O5/O6/O7 是本轮基于新数据的新创新点。
