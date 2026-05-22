# 2026-03-30 Paper-Ready 最后一层补强

- 日期：2026-03-30
- 当前目标：沿 `source composition + target type split + few-shot target calibration` 主线，把现有结果整理成更接近顶会主文的正式实验块。
- 本轮特点：
  - 不再扩新的大规模 GPU pilot
  - 优先把已经跑完的结果整理成正式主轴、taxonomy、ablation、why-it-works
  - 远端当前不可达，因此本轮工作全部在本地完成

---

## 1. 本轮新增产出

### 1.1 Source composition 正式分析

- 输出目录：
  - [source_composition_formal_2026-03-30](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/source_composition_formal_2026-03-30)
- 主报告：
  - [source_composition_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/source_composition_formal_2026-03-30/source_composition_report.md)

这份报告把 source composition 从“前面很多轮实验里反复出现的现象”收成了一个正式实验块。

核心结果：

1. 在 `T1+T2+T4+T5` 上：
   - `S1-only` 最优仍是 `always_b0`，`utility=-0.072`, `regret=0.117`
   - `S2-only` 最优是 `delta_support_guard_b0_b1`，`utility=-0.065`, `regret=0.109`
   - `S1+S2` 最优是 `source_composition_two_stage_b0_b1`，`utility=-0.065`, `regret=0.109`
2. 这说明：
   - `S1` 单独作为 source 不足以学到可迁移 signal
   - `S2` 才是主要信号来源
   - `S1+S2` 没有明显超过 `S2-only`，所以 `S1` 不是增益来源，最多只是可被显式处理的辅助 source
3. 在纯 `T4` 上三者差距很小：
   - `S1-only`: `always_b1`, `0.014 / 0.175`
   - `S2-only`: `delta_threshold_b0_b1`, `0.014 / 0.174`
   - `S1+S2`: `always_b1`, `0.014 / 0.175`
4. 这说明 source composition 的关键影响主要体现在 **mixed-target transfer**，而不是单一正 target 上的极限值提升。

一句话：

> `source composition` 的价值不在于让单个 target 的最优值更高，而在于决定 mixed-target 下能否保持可迁移预算信号。

---

### 1.2 Target taxonomy + calibration ablation 正式分析

- 输出目录：
  - [target_taxonomy_calibration_formal_2026-03-30](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/target_taxonomy_calibration_formal_2026-03-30)
- 主报告：
  - [target_taxonomy_calibration_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/target_taxonomy_calibration_formal_2026-03-30/target_taxonomy_calibration_report.md)

这份报告把此前分散在多份总结里的三件事合并成一个正式主表：

1. target taxonomy
2. calibration 策略池消融
3. calibration 为什么有效

---

## 2. 这轮正式化后的 target taxonomy

当前 taxonomy 已经很清楚：

### 2.1 `b1-capture / positive-transfer`

- `T4`
  - shift type: `model`
  - oracle pool2 policy: `always_b1`
  - `k=8` 与 `k=32` 的选择频率都稳定为 `always_b1:1.00`

这意味着 `T4` 不是 generic model shift，而是一个明确的 `b1` opportunity target。

### 2.2 `b0-fallback / conservative-failure`

- `T1`
  - `prompt`
  - `always_b0`
- `T2`
  - `domain`
  - `always_b0`
- `T5`
  - `model+prompt`
  - `always_b0`
- `T6`
  - `model_cross_family`
  - `always_b0`
- `T7`
  - `model_cross_family+prompt`
  - `always_b0`

这一步的意义是：

> 论文里现在已经可以不再笼统地说“different shifts behave differently”，而是明确说：**当前 target 可以分成 `b1-capture` 与 `b0-fallback` 两类，而 unified policy 的失败恰好来自把这两类 target 混在一起处理。**

---

## 3. 这轮正式化后的 pool ablation

本轮把 calibration pool 做成了真正的对照表，核心结论很稳：

### 3.1 在 `T4/T6` 上

- `pool2 = {always_b0, always_b1}` 与 fixed-only 实质持平，且已经最强
- `pool3 / thresholdpool` 没有带来额外收益
- `robustpool / smallpool` 反而更差

具体看 `k=8`：

- `t4t6_pool2`: utility recovery `0.863`, regret recovery `0.884`
- `t4t6_pool3`: utility recovery `0.849`, regret recovery `0.870`
- `t4t6_robustpool`: utility recovery `0.515`, regret recovery `0.536`

### 3.2 在 mixed-target 上

- `mixed_pool2`、`mixed_fixedonly`、`mixed_pool3`、`mixed_thresholdpool` 基本同档
- 到 `k=32` 时，`mixed_pool2` recovery 已接近完整：
  - utility recovery `0.958`
  - regret recovery `0.877`
- `mixed_smallpool` 反而略差

### 3.3 在 `T4/T6/T7` holdout 上

- `holdout_pool2_fullsweep`
  - `k=8`: utility recovery `0.850`, regret recovery `0.840`
  - `k=32`: utility recovery `0.919`, regret recovery `0.788`

这一轮消融的最重要结论是：

> 当前最有效的方法增益并不来自更复杂的 policy pool，而来自**把 target 判成 `b0` 还是 `b1`** 这件事本身。

也就是说，主方法应该继续收敛，而不是再扩复杂度。

---

## 4. 这轮 why-it-works 证据

过去我们已经知道 calibration 有效，但“为什么有效”还比较散。这轮正式分析后，逻辑更完整了。

### 4.1 它有效，不是因为学到了更复杂的 router

从 pool ablation 看，扩大策略池并不稳定提高结果，很多时候反而变差。

所以 gain 主要不是来自：

- more expressive router
- larger candidate pool
- more aggressive policy search

而是来自：

- 识别这个 target 更像 `b0-fallback`
- 还是更像 `b1-capture`

### 4.2 它有效，是因为 per-target selection 行为符合 taxonomy

最清楚的是 holdout：

- `T4`: `always_b1` 稳定占满
- `T6`: 基本稳定 `always_b0`
- `T7`: `k=8` 时仍有少量不稳定，但 `k=32` 已明显收敛到 `always_b0:0.90`

这说明 calibration 不是在“随机试策略”，而是在逐步恢复目标类型。

### 4.3 它为什么能减少 mixture penalty

因为 unified policy 的问题不是单个策略太弱，而是：

- `T4` 需要抓住 `b1`
- `T6/T7` 需要保守退回 `b0`

统一策略必须折中，而 calibration 则允许按 target 拆开。

所以：

> `few-shot target calibration` 的本质，是把 unified policy 被迫承担的 target mixture 冲突，转化成了极小成本的 per-target model selection。

---

## 5. 这轮对顶会主线的直接帮助

本轮工作最大的价值不是“再多几个数字”，而是把论文最后一层从“有结论”推进到“有正式实验块”：

### 5.1 `source composition` 现在已经可以独立成节

不再只是 scattered observation，而是有统一报告、统一对照和统一解释。

### 5.2 `target type split` 现在已经可以独立成节

不再只是 `T4` vs `T6` 的案例，而是完整 taxonomy：

- prompt fallback
- domain fallback
- compositional fallback
- cross-family fallback
- positive-transfer model-shift

### 5.3 `few-shot target calibration` 现在已经更像主方法

不再只是“有一个小技巧”，而是：

- 有 main table
- 有 holdout
- 有 pool ablation
- 有 selection behavior
- 有 mechanism explanation

---

## 6. 当前仍未补完的最后缺口

本轮之后，最重要的 GPU 外工作已经补了不少，但仍有两类缺口：

### 6.1 还缺的 paper-grade 稳健性

- 更多 seeds / variance 报告
- 更硬的 cross-family 正向 `b1` target，避免只有 `T4` 一类正 target
- 若想冲更高强度主会，还需要再补一个更广的 target family 扩展

### 6.2 还缺的呈现层工作

- 图表整理
- 主表压缩
- 把 `source composition / target taxonomy / calibration recovery` 组织成最终 paper outline

---

## 7. 远端状态

本轮尝试重新连接远端：

- 端口探测：超时
- Paramiko 握手：`Unable to connect to port 35435`

所以本轮没有新增远端 GPU run，也没有消耗远端算力。

---

## 8. 当前一句话状态

> **现在这条线已经不只是“方向对”，而是已经有了更接近顶会主文的三块正式实验主轴：`source composition`、`target type split`、`few-shot target calibration`。下一步最合理的动作，不是盲目再扩 pilot，而是等远端恢复后只补最关键的稳健性 run，然后转图表和论文组织。**
