# `target calibration` 策略池消融与行为分析

- 日期：2026-03-26
- 目的：
  - 判断 `few-shot target calibration` 的增益到底来自哪里
  - 说明它是否真的需要复杂 policy pool
  - 量化不同 target 在 calibration 后的预算行为

---

## 1. 核心问题

当前主方法已经收敛到：

> 用极少量 target-specific calibration 样本，缓解 unified policy 在 heterogeneous targets 上的失灵。

但这里仍有一个重要问题：

> 增益到底来自“target calibration 本身”，还是来自“更复杂的 policy pool”？

如果必须依赖复杂策略池，这条方法线会更重、更难讲。  
如果最简单的 `always_b0 / always_b1` 就已经够强，那论文主线会更简洁。

---

## 2. 实验设置

本轮做了两类分析：

### 2.1 策略池消融

比较以下策略池：

- `pool2 = {always_b0, always_b1}`
- `pool3 = {always_b0, always_b1, delta_threshold_b0_b1}`
- `pool4 = {always_b0, always_b1, delta_threshold_b0_b1, delta_support_guard_b0_b1}`
- `full small-pool = pool4 + source_composition_two_stage_b0_b1`

评测设置：

- `T4/T6@256`
- 五环境 mixed-target：`T1+T2+T4+T5+T6`
- calibration size: `k in {8, 32}`
- seeds: `10`

### 2.2 行为分析

对 `pool2` 做 per-target selection behavior：

- 每个 target 在 calibration 后到底会选 `always_b0` 还是 `always_b1`
- 它相对于 unified-best 的 utility/regret 改善是多少
- 剩余到 oracle 的 gap 还有多少

---

## 3. 策略池消融结果

## 3.1 `T4/T6@256`

最重要的结论是：

> **最简单的 `pool2` 已经和更复杂的池一样强，甚至略好。**

关键数字：

- `pool2`
  - `k=8`: `utility=-0.029`, `regret=0.105`
  - `k=32`: `utility=-0.031`, `regret=0.106`
- `pool3`
  - `k=8`: `utility=-0.029`, `regret=0.105`
  - `k=32`: `utility=-0.031`, `regret=0.106`
- `pool4`
  - `k=8`: `utility=-0.038`, `regret=0.114`
  - `k=32`: `utility=-0.034`, `regret=0.109`
- `full small-pool`
  - `k=8`: `utility=-0.038`, `regret=0.114`
  - `k=32`: `utility=-0.034`, `regret=0.109`

解释：

- `delta_threshold` 并没有比简单的 `always_b0 / always_b1` 再带来明显增益
- 更复杂的 robust/two-stage 策略池反而略差
- 这说明 `T4/T6` 的主要冲突，本质上就是：
  - `T4` 更适合 `b1`
  - `T6` 更适合 `b0`

也就是说，这里的 gain 主要来自：

> **识别 target 属于哪种预算行为类型，而不是在 target 内部做更复杂的 learned routing。**

## 3.2 五环境 mixed-target

这个结论在更复杂 setting 里也成立。

关键数字：

- `pool2`
  - `k=8`: `utility=-0.054`, `regret=0.085`
  - `k=32`: `utility=-0.047`, `regret=0.078`
- `pool3`
  - `k=8`: `utility=-0.054`, `regret=0.085`
  - `k=32`: `utility=-0.047`, `regret=0.078`
- `pool4`
  - `k=8`: `utility=-0.054`, `regret=0.085`
  - `k=32`: `utility=-0.047`, `regret=0.078`
- `full small-pool`
  - `k=8`: `utility=-0.055`, `regret=0.086`
  - `k=32`: `utility=-0.049`, `regret=0.081`

解释：

- mixed-target 里的主要收益也不是来自复杂 learned policy
- `pool2` 已经几乎追到 oracle split
- 这让最终方法显著简化了

---

## 4. `pool2` 的行为证据

### 4.1 `T4/T6@256`

selection behavior 非常清楚：

- `T4`
  - `k=8`: `always_b1: 1.00`
  - `k=32`: `always_b1: 1.00`
- `T6`
  - `k=8`: `always_b0: 0.90`
  - `k=32`: `always_b0: 0.90`

对应的改进来源也很清楚：

- `T4` 本来 unified-best 就是 `always_b1`
  - calibration 对它几乎不再提升
- `T6` 在 unified-best=`always_b1` 下明显吃亏
  - calibration 把它切回 `always_b0` 后：
    - `utility gain ≈ 0.049`
    - `regret reduction ≈ 0.048-0.049`

所以 `T4/T6` 上的 calibration gain 几乎全部来自：

> **把 `T6` 从错误的统一 `b1` 策略里拉回到 `b0`。**

### 4.2 五环境 mixed-target

混合 setting 下，行为模式仍然非常稳定：

- `T4`
  - `k=8`: `always_b1: 0.90`
  - `k=32`: `always_b1: 1.00`
- `T1/T2/T5/T6`
  - 大多数 seed 下都偏向 `always_b0`
  - `k=32` 时几乎完全稳定到 `always_b0`

同时，mixed-target 里的主要 gain 也几乎完全由 `T4` 贡献：

- `T4@k=32`
  - `utility gain = 0.120`
  - `regret reduction = 0.113`
- 其他 target
  - 变化都很小
  - 大多只是保持 `always_b0` 即可

这说明 calibration 的主要作用不是“对所有 target 都做更聪明的 routing”，而是：

> **在一堆保守 target 中，把真正需要 `b1` 的 target 从统一保守策略中识别出来。**

---

## 5. 对最终论文方向的影响

这一轮结果很重要，因为它进一步改变了“最终方法应该是什么”。

之前的方向是：

- `few-shot target calibration` 作为一个通用、池子稍复杂的方法

现在更合理的方向变成：

> **最小主方法就是 `pool2` target calibration：只在 `{always_b0, always_b1}` 之间做极小成本的 per-target calibration。**

这样做有三个明显优点：

1. 方法更简洁
2. 解释更直观
3. 更容易写成顶会主文里的清晰主线

现在的主叙事可以直接写成：

1. target shift 是异质的
2. unified policy 因 target mixture 而失灵
3. 一个极小成本的 calibration 步骤就能把 target 分到更合适的预算行为类型上

---

## 6. 当前最重要的结论

如果只记三句话，应该记住：

1. `few-shot target calibration` 的主要收益不是来自更复杂的 policy pool。
2. 最简单的 `pool2={always_b0, always_b1}` 已经是当前最强、最简洁的方法版本。
3. calibration 的主要作用是把真正需要 `b1` 的 target 从统一保守策略中识别出来，尤其是 `T4`。

---

## 7. 对后续实验的直接建议

后续不应再优先扩复杂策略池，而应优先做：

- `pool2` 主方法的正式论文级消融
- `pool2` 在更多 target 上的验证
- 围绕 `T4` 这类 positive-transfer target 的更细分析

换句话说：

> **当前最合理的下一步，不是造更复杂 router，而是把最简单且最有效的 `pool2` calibration 证据做硬。**
