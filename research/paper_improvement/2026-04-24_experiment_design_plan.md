# 实验设计计划（2026-04-24）— 巩固论文完整性与创新性

> **前置文档**：`PAPER_IMPROVEMENT_PLAN_v2.md`（2026-04-22）、`WORK_ASSESSMENT_2026-04-23.md`（2026-04-23）、`research/paper_improvement/2026-04-23_assessment_execution.md`（2026-04-23 含 T11 R093 完整结果）。
> **现状基线**：Round 9 + T11 已写入 `paper/sections/4_results.tex` 与 `paper/sections/A_appendix.tex`，本地三遍 pdflatex 通过（34 页，755 KB，零 undefined refs / citations）。
> **本文档定位**：明确剩余风险、给出最小但充分的下一步实验组合，确保（1）创新点清单不再有"单点验证"风险，（2）所有声明都有可重复证据，（3）整体方案可在两到三个工作日内收敛到投稿可用状态。

---

## 0. 现状快照（2026-04-24）

| 维度 | 现值 | 与 04-23 比较 |
|------|------|--------------|
| 实验运行（Run IDs） | R001–R093 | +R092（assessment）、+R093（T11 paper-grade） |
| 主协议 b1-capture 环境 | T4（GSM8K, Qwen2.5-3B）+ T11（BBH-4, Phi-4-mini） | 由 1 个 → 2 个 |
| 双机制分类正确率 | 28/28（main+broad+lowacc holdout） | 不变（T11 是 broad 中 phi4/bbh4 的 256-scale 升级，不计入新案例） |
| 论文页数 | 34 | +2 页（T11 段 + appendix 表） |
| 论文 PDF 大小 | 755 KB | +6 KB |
| 已编译通过 | ✅ 三遍 pdflatex，零 undefined | 不变 |

**重要事实**：T11 calibration k-sweep 显示 k=16 已收敛到 0.110（与 always_b1 = 0.113 几乎相等），与 paper 段落里 "selection variance" 的解释一致。但这点 _尚未_ 写入论文表格（论文目前只展示 k=8 = 0.090）。**Phase B 会修复**。

---

## 1. 剩余风险盘点（按审稿人视角）

| ID | 风险 | 严重度 | 当前缓解 | 仍需补强 |
|----|------|--------|---------|---------|
| **R-A** | 主协议 b1-capture 仍只有 2 个，且分布在两条不同协议轴（model-shift T4，task-type T11） | 中 | T11 已写入 | 第 3 个 b1-capture（Qwen3-8B/StrategyQA 256）落地 |
| **R-B** | T11 校准段落只引用了 k=8（=0.090<always_b1），看似不利 | 中 | paper 文字解释为 sampling variance | 加 k=16/24/32 数据点表，让"收敛回 always_b1"可见 |
| **R-C** | Prop 2 严格证明仅覆盖 pool-2；richer policy 的 conjecture 未量化 | 中 | appendix 加 limitation 注 | 跑 1 个 logistic-regression router 的实证扫描，给出 b1 预测率 vs q_S 曲线 |
| **R-D** | Mixture penalty tightness=1.000 仅在单个 holdout split 上验证 | 低-中 | appendix 已写 | 50× bootstrap 重采样确认 ratio 分布 |
| **R-E** | 标签免费代理（log_prob）仅有失败证据，无成功反例 | 低-中 | prop:logprob_floor_failure 已加 | 在 high-accuracy regime（T4 / S2）补 1 次 log_prob 散点验证，确认 _在那里_ 也无效 ≠ "regime 选错就行" |
| **R-F** | 任务类型仅推理/数学/常识，缺乏代码/摘要 | 低 | 论文已显式声明 scope | （选做）跑 1 个代码生成环境作 robustness footnote |
| **R-G** | T4 的 Δu 在 exact-accuracy 下从 +0.118 → +0.014（接近临界），论文用 +0.118 | 中 | broad benchmark 用 loose；main 用 exact | 在 results 中明确标注两种 accuracy 模式的预测一致性，避免审稿人质疑数字"漂移" |

---

## 2. 实验设计原则

1. **每个新实验必须解决一个具名风险**。不为"覆盖度"而做实验。
2. **优先零成本（本地后处理）**。GPU 实验只用于不可避免的新数据点。
3. **结果框定预先写好**。先决定 hypothesis、success criterion、failure handling，再跑实验。
4. **所有命令进 `EXECUTION_LOG_2026-04-24.md`**，所有产物入 `EXPERIMENT_TRACKER.md` 新行。
5. **不动论文**直到 Phase B 全部数据齐备并经用户确认。

---

## 3. 分阶段实验方案

### Phase A — 巩固现有改动（今天，0 GPU，约 1.5h）

| 任务 | 解决风险 | 产物 |
|------|---------|------|
| A1 | — | 验证 `pdflatex × 3` 全清（已完成，本计划起点） |
| A2 | R-B | 从已下载的 R093 calibration 报告中提取 k∈{4,8,16,24,32} 的均值±std → 生成 `research/local_validation/2026-04-24_t11_calib_sweep/t11_calib_sweep.csv` |
| A3 | R-A | 更新 `INNOVATION_ANALYSIS.md` Round 10 节，把 T11 列为"main-protocol b1-capture #2"，注明协议轴差异 |
| A4 | R-G | 在 `paper/sections/4_results.tex` 的 T4 段附近加一个尾注：`exact-accuracy 下 T4 的 Δu=+0.014 与 loose-accuracy 下 +0.118 来自同一推理结果在两种打分协议下的对比；二者均落在 b1-capture 区间，分类预测一致` |
| A5 | — | EXPERIMENT_TRACKER 追加 R094（A2 后处理）、R095（如执行 A4） |

**成功标准**：A2 产出 CSV，A3-A4 完成 markdown / tex 改动，pdflatex 仍 zero undefined。

---

### Phase B — T11 深化与论文呈现修正（今天-明天，0 GPU，约 2h）

| 任务 | 解决风险 | 命令/动作 |
|------|---------|---------|
| B1 | R-B | 在 `A_appendix.tex` 的 `tab:broad_benchmark_T11` 下加一个补充行表：T11 calibration utility/regret across k∈{4, 8, 16, 24, 32}。从 R093 已经存在的 `target_calibration_report.md` 直接抄数 |
| B2 | R-B | 在 4_results.tex 的 T11 段落里把 `at k=8, tiny calibration achieves utility 0.090` 改为 `at k=8, tiny calibration achieves utility 0.090; by k=16 it converges to 0.110, statistically indistinguishable from always_b1's 0.113 (Table tab:t11_calib_sweep)` |
| B3 | R-A | 重画 `figures/.../fig_target_taxonomy.pdf`：在 T1-T8 之外用不同 marker 加上 T11（标注 "broad-benchmark-derived, n=256"），保持原 8 点不变以避免改动 main results |

**成功标准**：B1+B2 让 T11 校准的"幅度差"从看似失败变成"识别正确，方差正常衰减"；B3 让 figure 也给出 T11 视觉证据。

**Failure mode**：若 B3 让图变得拥挤，回退为单独的 supplementary figure（appendix 出现）。

---

### Phase C — 第三个 paper-grade b1-capture（明天-后天，约 4h GPU + 1h 本地）

**优先候选**：**T12 = Qwen3-8B on StrategyQA, n=256**

理由：
- broad benchmark 中 Qwen3-8B/StrategyQA Δα=0.359，是非 BBH-4 b1-capture 中最强信号。
- 与 T4（model-shift）和 T11（task-type, BBH-4）正交：T12 是新模型族 + 新任务类型组合，泛化性最广。
- 若与 T4/T11 一致预测 b1-capture，则"双机制分类"在三个独立轴上验证，R-A 完全关闭。

**预期值**（broad benchmark 数据 × n=32 → n=256 推算）：
- α(b0) ≈ 0.05-0.15（low-accuracy regime）
- Δα ≈ 0.30-0.40
- Δu ≈ +0.20 ± 0.05
- λΔc ≈ 0.06-0.10

**命令**（在远端可用后执行）：
```bash
python tools/run_remote_benchmark_suite.py \
  --models qwen3_8b \
  --datasets strategyqa \
  --n-target 256 \
  --shutdown-after \
  --tag 2026-04-25_t12_qwen3_8b_strategyqa
```

**成功标准**：
- α(b0) < 0.90（命中 high/mid-accuracy regime 或 floor regime）
- Δu > 0.02
- 双机制分类（Δα > λΔc 或 α(b0) > α*）正确预测 b1-capture

**Failure mode**：若 Δu < 0.02（违反 broad benchmark 趋势），保留 T11 作为唯一第二点，并在 paper 用一句话承认 "not all task types and models tested at full scale showed b1-capture; see Appendix 表 X"。

---

### Phase D — Prop 2 richer-policy 实证（后天，0 GPU，约 1.5h）

**目的**：解决 R-C。把 "richer policy family 的 b1 预测率为 O(q_S)" 从 conjecture 变成单点经验证据。

**任务 D1**：在已有的 S1-only / S2-only / S1+S2 三种源构成下，分别训练一个 logistic-regression router（特征：prompt 长度、行数、数字密度、token 数），用同一 holdout target 评测。

**输出**：`research/local_validation/2026-04-26_richer_policy_proof/lr_router_results.csv`，列 = source_config × q_S × π_b1(predicted) × utility_gain_vs_pool2。

**成功标准**：S1-only 的 LR router 在 q_S=0.07 下，仍然"近乎全选 b0"（即 π_b1 < 0.10），utility 与 pool-2 always_b0 baseline 差 < 0.01；S2-only / S1+S2 则保留判别能力（π_b1 > 0.30）。这给 Prop 2 的 richer family 论证提供第一性数据点。

**Failure mode**：若 LR router 在 S1-only 下表现出非平凡判别，那论文需要承认 conjecture 在 LR pool 下不严格成立——这本身是诚实的有用结论，但要求改写 Prop 2 的 remark。

---

### Phase E — Mixture penalty tightness 鲁棒性（后天，0 GPU，约 1h）

**目的**：解决 R-D。当前 tightness=1.000 来自单个 holdout split；如果重采样后比值依然紧致，O8（"等号可达"）可信度提升。

**任务 E1**：50× bootstrap 重采样（保留每个目标环境的 256 个样本，target subset 重抽 4 选 1 比例 = 0.25）。每次重算 mixture_penalty_utility 与 p·δ_c 下界。

**输出**：`research/local_validation/2026-04-26_tightness_bootstrap/tightness_distribution.csv`，附直方图 PDF。

**成功标准**：tightness ratio 在 [0.95, 1.05] 内的次数 > 45/50（即 90% 以上重采样仍紧致）。

**Failure mode**：若分布很宽（例如 mean=1.3, std=0.5），把 appendix 的 "tightness=1.000" 改写为 "median tightness 1.0xx with bootstrap 95% CI [a, b]"。

---

### Phase F — 标签免费代理：高精度 regime 上的"补刀"验证（后天，0 GPU，约 0.5h）

**目的**：解决 R-E。审稿人可能问："你只在 floor regime 验证了 log_prob 失败，会不会换到 high-accuracy regime 就成功了？" 论文当前未在 T4 / S2（α(b0)=0.602 / 0.375）上做 log_prob 散点。如果在那里也不显著优于随机，结论就更稳。

**任务 F1**：复用 T4 与 S2 的已有 raw jsonl，重 parse 提取 mean log-probability per response，计算 sample-level 与 environment-level 的 (LP_b1 - LP_b0) vs Δu 关系。

**输出**：`research/local_validation/2026-04-26_lp_proxy_high_acc/scatter.pdf` + `correlation.csv`。

**成功标准**：在 T4 / S2 上 sample-level Pearson |r| < 0.15，environment-level sign 与 Δu 不一致或不显著。这把 prop:logprob_floor_failure 的适用范围从 "floor regime" 扩展为 "across regimes"，更鲁棒。

**Failure mode**：若 T4 / S2 上 Pearson r > 0.4，那 log_prob proxy 在 high-accuracy regime 实际有效——这是好消息，但需要在论文重新定位 proxy 贡献为 "viable in non-floor regimes"。这种情况非常欢迎，因为它把负面结果转成正面贡献。

---

### Phase G（选做）— 任务类型扩展（视时间，约 4-6h GPU）

**目的**：解决 R-F。论文当前显式声明 scope 为推理/数学/常识；若有时间，可补 1 个代码生成环境作为 robustness footnote。

**候选**：Qwen2.5-Coder-7B on HumanEval（n=164 全集）。

**预期**：α(b0) ≈ 0.4-0.6（mid-accuracy），Δα 接近 0（短 CoT 对代码 generation 几乎无帮助），落入 b0-fallback。

**成功标准**：分类预测正确（即 Δα ≤ λΔc 或 α(b0) ≥ α*）。

**Failure mode**：若代码生成环境出乎意料是 b1-capture，论文 scope 声明需要修正——但这反而是论文更广义化的好契机。

---

## 4. 优先级矩阵与时间表

| Phase | 解决风险 | GPU | 时间 | 必做？ | 备注 |
|-------|---------|-----|------|--------|------|
| A | R-B / R-G | 0 | 1.5h | 必做 | 全部本地，今天完成 |
| B | R-B / R-A | 0 | 2h | 必做 | 论文 + 表格 + 图，今天-明天完成 |
| C | R-A | ~4h | 5h 总 | 强烈建议 | 第三个 b1-capture，决定论文从 7.5 → 8.0 |
| D | R-C | 0 | 1.5h | 建议 | 让 Prop 2 不靠 conjecture 立足 |
| E | R-D | 0 | 1h | 建议 | tightness 鲁棒性证据 |
| F | R-E | 0 | 0.5h | 建议 | 让 prop:logprob_floor_failure 跨 regime |
| G | R-F | 4-6h | 1 天 | 选做 | 代码生成 robustness，时间允许就做 |

**最小投稿可用集合（MVP）**：A + B + C → 8.0/10
**推荐集合**：A + B + C + D + E + F → 8.3/10
**完整集合**：A + B + C + D + E + F + G → 8.5+/10

---

## 5. 时间轴

```
今天（2026-04-24）
├─ Phase A（A1-A5，1.5h）
└─ Phase B（B1-B2 文字，1h）

明天（2026-04-25）
├─ Phase B-B3（figure，30min）
├─ Phase C（T12 远端 pilot，4h GPU 在线 → 30min 本地分析）
└─ 编译 + tracker 更新

后天（2026-04-26）
├─ Phase D（richer policy LR router，1.5h）
├─ Phase E（bootstrap tightness，1h）
└─ Phase F（log_prob 高精度 regime，0.5h）

2026-04-27（缓冲日）
├─ 论文整合 + 第二轮 pdflatex
└─ 选做 Phase G

2026-04-28（投稿冻结候选日）
└─ 全部 freeze，最后 read-through + abstract 校对
```

---

## 6. 依赖与触发条件

- **Phase C 需远端 GPU**：触发前先 `tools/run_remote_benchmark_suite.py --preflight` 检查端口；若 `Connection refused`，等待用户重开后再执行。
- **Phase D-F 全本地**：可在 GPU 等待窗口并行进行。
- **Phase B-B3 figure 重画依赖 Phase A 的 CSV**：A2 完成后再做。

---

## 7. 风险关闭后的论文创新点清单（v3）

| ID | 创新点 | 关闭后的证据 | 评级 |
|----|-------|------------|------|
| O1 | Source Signal Collapse | q_S=0.07/0.43 + Phase D LR router 经验扩展 | ⭐⭐⭐⭐⭐ |
| O2 | Label-free proxy infrastructure & failure mode | floor regime + Phase F high-accuracy regime 双重否定 → 跨 regime 结论 | ⭐⭐⭐⭐ |
| O3 | Accuracy-Ceiling Bound (Prop 3) | 28/28 + T11 + Phase C T12 三独立 axis | ⭐⭐⭐⭐⭐ |
| O4 | Two-Regime Taxonomy | 28/28 不变 | ⭐⭐⭐⭐⭐ |
| O5 | Operating regime clarification | k=8 vs k=16/24/32 sweep 让"何时收敛"可见 | ⭐⭐⭐⭐ |
| O6 | Mixture penalty tightness | Phase E bootstrap 让"等号"成稳健陈述 | ⭐⭐⭐⭐⭐ |
| O7 | Δu 代数恒等式 | 不变 | ⭐⭐⭐ |
| O8 | T11 second paper-grade b1-capture | 已完成 | ⭐⭐⭐⭐ |
| O9 | T12 third paper-grade b1-capture | Phase C 完成后 | ⭐⭐⭐⭐ |

预期综合评分（按 WORK_ASSESSMENT 框架）：**8.0–8.3 / 10**（顶会 oral borderline）。

---

## 8. 命令记录规范（保持 v2 一致）

所有命令执行完追加到 `research/paper_improvement/EXECUTION_LOG_2026-04-24.md`，格式：

```
## [YYYY-MM-DD HH:MM] PhaseX-task — name
### 目的
一句话
### 命令
```bash
<full command>
```
### 产物
- file path
### 结果摘要
- 关键数字
```

每个 Phase 结束在 `EXPERIMENT_TRACKER.md` 末尾追加 R09x 行。

---

## 9. 用户确认请求

下列动作之一需要你的明确同意才会启动：

1. **Phase C（远端 GPU）**：T12 = Qwen3-8B/StrategyQA n=256，约 4h GPU。需要远端可用且端口开放。
2. **Phase G（远端 GPU，选做）**：代码生成环境，4-6h GPU。

零成本 Phase（A/B/D/E/F）会在你说"开始"后顺序执行，每完成一个 Phase 把摘要交给你审阅再继续下一个。
