# 最后一层 Paper-Ready 实验总结

- 日期：2026-03-30
- 范围：
  - 把当前最终方向补成更接近顶会主文的正式实验块
  - 聚焦 `source composition`、`target taxonomy`、`few-shot target calibration`
  - 使用现有 `l128/l256/holdout` 预测结果做本地分析，不依赖新增远端 pilot

---

## 1. 本轮到底补了什么

这轮没有再盲目加新模型或新数据，而是把当前故事线里还不够 paper-ready 的三层补齐：

1. 把 taxonomy 从文档口头描述推进成代码和报告里的 first-class 结构
2. 把 `source composition` 从已有结论推进成正式对照表
3. 把 `few-shot target calibration` 补成更细的 `k` sweep、holdout/mixed 两套主表、以及策略池消融

对应新增代码：

- [analyze_target_taxonomy.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/analyze_target_taxonomy.py)
- [analyze_source_composition.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/analyze_source_composition.py)
- [build_paper_ready_bundle.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/build_paper_ready_bundle.py)

对应 metadata 也已经补进：

- [specs.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/tasks/specs.py)

---

## 2. 正式 taxonomy：现在 target split 被写实了

主报告在：

- [target_taxonomy_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/taxonomy_2026-03-30/target_taxonomy_report.md)

在 `pool2={b0,b1}` 的数据驱动定义下：

- `S1` 是 `control_b0_source`
- `S2` 是 `positive_b1_source`
- `T1/T2/T5/T6` 是明确的 `b0_fallback`
- `T4` 是明确的 `b1_capture`
- `T7` 是 `target_mixed`

最值得重视的地方不是 `T7` 没被硬分到 `b0_fallback`，而是：

- 它的 `b1-b0 utility gap = -0.009`
- 说明它在 `pool2` 平均 utility 上接近边界
- 但 selection behavior 里它仍然会在较大 `k` 下稳定偏向 `always_b0`

这反而增强了论文的可信度，因为它说明：

> `T7` 不是一个“人为挑出来的完美 conservative target”，而是一个更接近真实边界情况的 holdout。

当前 taxonomy 的最简结论是：

- `S2` 提供正 `b1` signal
- `T4` 吸收这类 signal
- `T1/T2/T5/T6` 明显偏保守
- `T7` 处在保守侧附近的边界区

这比之前“凭环境名字解释 target split”更正式。

---

## 3. 正式 source-composition：`S1` 的污染现在被量化了

主报告在：

- [source_composition_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/source_composition_2026-03-30/source_composition_report.md)

### 3.1 `T1+T2+T4+T5`

三种 source 的 best unified 结果是：

- `S2-only`：
  - `delta_support_guard_b0_b1`
  - `utility = -0.065`
  - `regret = 0.109`
- `S1+S2`：
  - `source_composition_two_stage_b0_b1`
  - `utility = -0.070`
  - `regret = 0.114`
- `S1-only`：
  - `always_b0`
  - `utility = -0.072`
  - `regret = 0.117`

也就是：

- `S1+S2` 相比 `S2-only` 差了 `0.005 utility / 0.005 regret`
- `S1-only` 相比 `S2-only` 差了 `0.008 / 0.008`

这把“`S1` 会稀释 `S2` 信号”从现象推进成了主表级证据。

### 3.2 最关键的是 `T4`

在 `T1+T2+T4+T5` 的 per-target 表里：

- `T4` 上 `S2-only` 的 selected utility gap to env oracle 是 `0.045`
- `T4` 上 `S1+S2` 的 gap 是 `0.104`
- `T4` 上 `S1-only` 的 gap 是 `0.115`

这组数字比 overall mean 更重要，因为它说明：

> `S2-only` 真正保住了 `T4` 这个 positive-transfer target 的预算机会，而 `S1` 会把这部分机会明显冲淡。

换句话说：

- `S1` 不是无害的额外数据
- 它会改变 router 对 `b1` 机会的判断风格

---

## 4. holdout 主方法块：`T4/T6/T7` 现在已经接近 paper-ready

主目录在：

- [paper_bundle_t4_t6_t7_2026-03-30](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/paper_bundle_t4_t6_t7_2026-03-30)

### 4.1 诊断层仍然成立

- best unified：`delta_support_guard_b0_b1`
  - `utility = -0.075`
  - `regret = 0.126`
- oracle split：
  - `utility = -0.047`
  - `regret = 0.098`
- `mixture penalty = 0.028 / 0.028`

见：

- [mixture_penalty_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/paper_bundle_t4_t6_t7_2026-03-30/mixture_penalty/mixture_penalty_report.md)

### 4.2 更细的 `k` sweep 说明了 calibration 从何时开始“真有效”

`pool2={always_b0, always_b1}`：

- `k=2`
  - `utility = -0.077`
  - `regret = 0.128`
  - 几乎没有收益
- `k=4`
  - `utility = -0.066`
  - `regret = 0.117`
  - 开始稳定回收 penalty
- `k=8`
  - `utility = -0.056`
  - `regret = 0.108`
  - 已进入稳定有效区
- `k=24`
  - `utility = -0.053`
  - `regret = 0.108`
  - 基本追到 oracle
- `k=32`
  - `utility = -0.054`
  - `regret = 0.109`
  - 已明显饱和

见：

- [pool2 calibration report](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/paper_bundle_t4_t6_t7_2026-03-30/pool2/target_calibration_report.md)

这意味着：

> 对 holdout split 来说，真正有用的 calibration 预算区间是 `k≈4-8` 开始，`k≈24` 左右基本饱和。

### 4.3 策略池越大并没有更强

同一个 holdout 上：

- `pool2={always_b0, always_b1}`
- `pool3={always_b0, always_b1, delta_threshold}`
- `smallpool={always_b0, always_b1, delta_threshold, support_guard, source_composition_two_stage}`

在 `k>=8` 后几乎同阶：

- `pool2@24`: `utility=-0.053`, `regret=0.108`
- `pool3@24`: `utility=-0.053`, `regret=0.108`
- `smallpool@24`: `utility=-0.054`, `regret=0.110`

这说明当前主方法真正有效的来源不是更复杂的 policy pool，而是：

> target calibration 本身识别了“这个 target 更像 `b0` 还是 `b1`”。

这会让论文主方法更简洁。

---

## 5. mixed-target 主方法块：`pool2` 依然够用

主目录在：

- [paper_bundle_mixed_targets_2026-03-30](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/paper_bundle_mixed_targets_2026-03-30)

### 5.1 诊断层继续成立

- best unified：`source_composition_two_stage_b0_b1`
  - `utility = -0.069`
  - `regret = 0.099`
- oracle split：
  - `utility = -0.046`
  - `regret = 0.076`
- `mixture penalty = 0.023 / 0.023`

### 5.2 `k` sweep 也更完整了

`pool2={always_b0, always_b1}`：

- `k=2`: `utility=-0.063`, `regret=0.094`
- `k=4`: `utility=-0.064`, `regret=0.095`
- `k=8`: `utility=-0.054`, `regret=0.085`
- `k=24`: `utility=-0.048`, `regret=0.080`
- `k=32`: `utility=-0.047`, `regret=0.078`

也就是：

- `k=2/4` 有小收益但不稳定
- `k=8` 开始进入稳定改进区
- `k=24/32` 已经非常接近 env-wise oracle split

### 5.3 pool2 / pool3 / smallpool 仍几乎没差

在 mixed-target setting 里同样如此：

- `pool2@32`: `utility=-0.047`, `regret=0.078`
- `pool3@32`: `utility=-0.047`, `regret=0.078`
- `smallpool@32`: `utility=-0.049`, `regret=0.081`

这进一步说明：

> calibration 的核心收益不是来自 learned router 更复杂，而是来自 target type 的识别。

---

## 6. why-it-works：行为层证据现在更完整了

最重要的行为报告是：

- [holdout pool2 selection behavior](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/paper_bundle_t4_t6_t7_2026-03-30/pool2/selection_behavior/selection_behavior_report.md)
- [mixed-target pool2 selection behavior](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/paper_bundle_mixed_targets_2026-03-30/pool2/selection_behavior/selection_behavior_report.md)

### 6.1 holdout 上的解释

- `T4` 在 `k>=8` 后稳定选 `always_b1`
- `T6` 几乎一直主要选 `always_b0`
- `T7` 则从边界状态逐步向 `always_b0` 收敛

这与 taxonomy 报告的结论完全一致：

- `T4` 是正迁移 target
- `T6` 是强保守 target
- `T7` 是靠近保守侧的边界 holdout

### 6.2 mixed-target 上的解释

- `T4` 是唯一会在 `k>=8` 后明显翻向 `always_b1` 的环境
- `T1/T2/T5/T6` 基本保持 `always_b0`
- 这说明 calibration 并不是“全局更激进”，而是只在真正有机会的 target 上提高预算

这一步非常关键，因为它直接回答：

> calibration 为什么有效？

答案不是：

- 它学到了一个更复杂的 router

而是：

- 它用很小的代价识别了 target 所处的预算侧别，然后只在 `b1_capture` 一侧做升级

---

## 7. 这轮对整篇论文的直接意义

本轮之后，当前方向已经比 2026-03-26 更接近顶会主文要求，因为它现在不仅有：

- 结构性诊断
- holdout 复现
- 一个最小有效方法

还多了：

- 正式 taxonomy
- 正式 source-composition 主表
- 更细 `k` sweep
- 更完整的策略池消融
- 更清晰的 why-it-works 行为证据

现在最合理的主论文叙事已经可以收敛为：

> **Compute-policy transfer under shift is controlled by source composition and target type. Unified policies therefore pay a measurable mixture penalty, while a tiny pool2 few-shot target calibration recovers most of that loss by identifying whether each target lies on the `b0` or `b1` side.**

---

## 8. 还缺什么

这轮补完后，最大的未补项已经明显缩小到两类：

1. 统计层：
   - bootstrap CI / paired significance
   - 更正式的 mean ± CI，而不只是 split-seed std

2. 结果组织层：
   - 把 taxonomy、source composition、calibration sweep、selection behavior 整成主文图表

换句话说：

> 现在继续盲目扩 environment 的边际价值已经不高；更值得做的是把现有 evidence 包成 paper-ready 的统计和图表。

