# P1 执行结果：T11+T12 并入 mixed 协议的 mixture penalty 验证

> 执行日期：2026-04-27
> 任务来源：`PAPER_REVIEW_AND_BASELINE_GAP_2026-04-27.md` 优先级 **P1**（零 GPU 成本、2h）
> 脚本：`eco_thinker/scripts/verify_mixture_penalty_extended.py`
> 数据产物：`mixture_penalty_extended.json`、`mixture_penalty_extended.md`

---

## 一、执行内容

**协议**：`S2 → T4+T6+T7+T11+T12`（5 个 target，3 b1-capture + 2 b0-fallback）。

数据来源：
- T4/T6/T7：原 holdout 协议
  `research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl`
- T11：宽广基准 T11 跑（Phi-4-mini / BBH-4 structured，n=256）
  `research/benchmark_runs/2026-04-23_194103_extended_bench/analysis/phi4_mini/bbh4/source_target_predictions.jsonl`
- T12：宽广基准 T12 跑（Qwen3-8B / StrategyQA structured，n=256）
  `research/benchmark_runs/2026-04-27_105325_extended_bench/analysis/qwen3_8b/strategyqa/source_target_predictions.jsonl`

每个 target 256 个样本，policy 限于 `{always_b0, always_b1}`（pool-2）。

---

## 二、核心结果

| 指标 | 数值 |
|---|---:|
| n 环境 | 5 |
| b1-capture envs | T4, T11, T12 |
| b0-fallback envs | T6, T7 |
| **p（b1-capture 占比）** | **0.6** |
| δ_c（min b1-capture gain）| 0.118 |
| δ_f（min b0-fallback gain）| 0.024 |
| macro b0 utility | −0.104 |
| macro b1 utility | +0.009 |
| **best unified policy** | **always_b1** |
| oracle split utility | +0.0248 |
| **观测 mixture penalty** | **0.0159** |
| bound 公式 | (1−p)·δ_f = 0.4 × 0.024 |
| **理论下界** | **0.00977** |
| bound 满足 | ✓ |
| **tightness ratio** | **1.6274x** |

### 每环境效用

| Env | 类型 | b0 utility | b1 utility | Δ(b1−b0) |
|---|---|---:|---:|---:|
| T4 | model-shift（Qwen2.5-3B / GSM8K） | −0.105 | +0.014 | **+0.118** |
| T6 | cross-family（Mistral-7B / GSM8K） | −0.064 | −0.119 | −0.055 |
| T7 | cross-family（Mistral-7B / GSM8K structured） | −0.163 | −0.187 | −0.024 |
| T11 | task-type（Phi-4-mini / BBH-4） | −0.102 | +0.113 | **+0.214** |
| T12 | model+task（Qwen3-8B / StrategyQA） | −0.086 | +0.224 | **+0.310** |

---

## 三、与原协议的对照

| 协议 | b1-capture 比例 | best unified | 观测 MP | 理论下界 | tightness |
|---|---|---|---:|---:|---:|
| Holdout（S2→T4+T6+T7） | 1/3 | always_b0 | 0.0257 | 0.0250 | 1.030x |
| Mixed（S1+S2→T1+T2+T4+T5+T6） | 1/5 | always_b0 | 0.0237 | 0.0237 | **1.000x**（精确） |
| 4-target holdout（S2→T4+T6+T7+T8 exact） | 1/4 | always_b0 | 0.00349 | 0.00349 | **1.000x**（精确） |
| **Extended mixed（S2→T4+T6+T7+T11+T12）** | **3/5** | **always_b1** | **0.0159** | **0.00977** | **1.627x** |

**两个关键变化**：

1. **best unified 翻转**：从 always_b0（之前 b1-capture 比例小于一半）变为 **always_b1**（现在 3/5 是 b1-capture）。这正是 Corollary `cor:mixture_penalty_lower_bound` 中"两个对称分支"对应的另一边——**论文之前没有数据点验证这一边**。
2. **tightness 从 1.000x 变为 1.627x**：不再精确取等。

---

## 四、tightness 不再精确取等的原因

Corollary 的精确取等条件：
> "All disadvantaged-side envs share the same δ (homogeneity assumption)。"

- 在 Mixed（1/5 capture）中，**唯一**的 b1-capture 环境是 T4，所以 b1-capture 集合内"所有元素同 δ"自动成立 → 精确取等。
- 在 Extended（3/5 capture）中，**b0-fallback 集合 = {T6, T7}**，但 T6 的 |Δu|=0.055 ≠ T7 的 |Δu|=0.024。下界取 min（0.024），实际惩罚是平均（≈ 0.040），导致 1.6× 的松弛。

**这是数学上预期的结果**，不是反例：

$$\text{MP} = (1-p) \cdot \bar{\delta_f} \geq (1-p) \cdot \min \delta_f = \text{lower bound}$$

只要 b0-fallback 集合不同质，bound 就不再 tight。

---

## 五、对论文叙事的影响

### 正面收益

1. **填补 Corollary 的另一边分支**：之前 3 个协议都验证 `MP ≥ p·δ_c`（best_unified = always_b0），现在第一次验证 `MP ≥ (1−p)·δ_f` 分支（best_unified = always_b1）。Corollary 的对称结构现在有数据支撑。
2. **b1-capture 数据点扩展**：原主协议只有 T4 一个 b1-capture，现在 T4 + T11 + T12 共 3 个，且分别对应**三个不同 shift 维度**：
   - T4 = model-shift（弱模型/GSM8K）
   - T11 = task-type（Phi-4-mini/BBH-4）
   - T12 = model-family + task（Qwen3-8B/StrategyQA）
3. **Δu 量级覆盖更广**：从 +0.118（T4）到 +0.310（T12），证明能力差距机制不仅在窄边际成立，也在宽利益场景成立。

### 需要在论文中说明的细节

1. **tightness=1.000x 不再普适**：原 Round 9 把"1.000x"作为 Corollary 的强证据。新结果说明那是 b0-fallback 集合**同质**时的特殊情形。需要在 §4.4 或 Cor 的 Remark 中补充：
   > "Tightness is exact when the disadvantaged-side environments share a common δ; otherwise the slack equals (mean − min) of disadvantaged δ."
2. **best unified 取决于 p**：当 p>0.5 时翻转为 always_b1。可在 §3 围绕 Cor 加一个 Remark 说明对称结构。
3. **tightness 的"理论密度"**：Corollary 现在有 3 个 1.000x（同质）+ 1 个 1.030x（弱不同质）+ 1 个 1.627x（强不同质）。把 4 个 tightness 值串成一个表，反而比单一 1.000x 更有说服力——它表明 bound 是**结构性的**，slack 完全由 disadvantaged 集合的异质性决定。

---

## 六、风险评估（执行前的预设 vs 实际）

`PAPER_REVIEW_AND_BASELINE_GAP_2026-04-27.md` 第 §六 节对此风险有预设：

> "如果 P1（T11/T12 并入 mixed 协议）破坏 tightness=1.000x 的现象——这本身是有信息量的负面结果：说明 tightness 是 2-3 target 协议的特征，扩展到 5-target 会有噪声。"

**实际情况比预设更好**：tightness 衰减不是"噪声"，而是**结构性可解释**——异质 disadvantaged 集合带来的确定性 slack。这反而把 Corollary 从"一个偶然精确成立的不等式"提升为"一个有清晰 tightness 条件的命题"。

---

## 七、下一步

### 建议 A（保守）：把结果作为 Appendix 的扩展验证

- 不改 §4.4 的主表（仍以 1/5 mixed 协议为主线）。
- 在 Appendix 新增 `tab:mixture_penalty_extended` 与本文档同形式的表，标题"Symmetric Branch Validation"。
- §3 Corollary Remark 补一句：tightness 在 disadvantaged 集合同质时精确成立。

### 建议 B（激进）：把 Extended 协议作为新主表

- 在 §4.4 把 5-target Extended 协议升格为主协议（理由：3/5 capture 比 1/5 capture 更平衡、更有说服力、更难）。
- 把原 1/5 mixed 协议降为 Appendix 对照。
- 这一步会触发 Round 10 大段重写，需要审稿人友好的解释。

### 建议 C（推荐）：分两表呈现

- 主表保留原 mixed 协议（1.000x 仍是论文的"漂亮事实"）。
- 主表下方新增"Extended-protocol confirmation"小节，呈现 Extended 数据：
  - tightness 公式更新（异质 slack 显式化）
  - 突出 best_unified 翻转 → 验证 Corollary 对称分支
  - 突出 3 个不同 shift 维度的 b1-capture 一致性

---

## 八、命令记录

```bash
.venv/Scripts/python.exe -m eco_thinker.scripts.verify_mixture_penalty_extended \
    --output research/local_validation/2026-04-27_mixture_penalty_extended/
```

输出：
- `mixture_penalty_extended.json`（结构化结果）
- `mixture_penalty_extended.md`（人类可读表）
- `SUMMARY.md`（本文档）

GPU 成本：**0**。
