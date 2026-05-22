# Problem Anchor

- 日期：2026-03-23
- 项目：`Shift-Aware Value-of-Compute Prediction for Robust Test-Time Compute Allocation`

## Canonical Problem Statement

We study whether a budget decision remains reliable under distribution shift, rather than merely whether adaptive reasoning saves compute in-distribution.

## Canonical Chinese Statement

我们研究的不是如何更省 token，而是预算策略在分布偏移下何时失灵，以及如何稳住这种预算决策。

## Bottom-Line Problem

现有 adaptive reasoning / test-time scaling 方法大多默认：在 source setting 下学到的预算决策规则，可以直接泛化到新的 prompt、任务或 backbone。

但现实中，同一个 budget policy 往往会在分布偏移下发生系统性误判：

- 本来应该升级预算，却错误保持低预算
- 本来不需要高预算，却盲目追加计算

因此，这篇文章要解决的根本问题是：

> **如何在分布偏移下，仍然稳定地决定一条 query 是否值得追加 test-time compute。**

## Must-Solve Bottleneck

必须解决的瓶颈是：

> 当前方法通常只学习“哪个预算在训练分布上更好”，却没有建模“这个预算判断在当前样本上是否可靠”，因此在 shift 下会出现高 regret 的错误分配。

## Non-Goals

本项目明确不做：

1. token compression / KV cache compression / speculative decoding
2. generic difficulty estimation
3. reasoning 过程中的动态 early stopping 作为主问题
4. 大规模 verifier / PRM / RL 系统
5. 新 backbone / 新架构设计

## Constraints

- 硬件：单张 `24GB RTX 3090`
- 模型：优先 `7B-8B` 开源模型
- 方法：
  - backbone 尽量冻结
  - trainable 新模块不超过 2 个
  - 优先 prefill-time 决策
- 实验：
  - 先做 text-only reasoning
  - 先做小规模 pilot
  - 主指标必须是 `OOD regret`

## Dominant Contribution

唯一主贡献：

> **Shift-aware value-of-compute prediction**

即：

- 预测不同预算档位的净效用
- 显式预测该预算判断在当前样本上的失效风险
- 在高风险样本上采取保守 fallback

## Supporting Contribution

可接受的 supporting contribution 只有一个：

> 一套面向 compute policy 的 OOD evaluation 协议，包括 `utility`, `policy regret`, `worst-group regret`, `budget calibration`

## Anti-Claims To Rule Out

实验中必须排除以下解释：

1. 增益只是来自“更多 token”
2. 增益只是来自“又一个 difficulty classifier”
3. 增益只在单一 prompt / 单一 benchmark / 单一模型上成立
4. risk head 只是另一个 correctness confidence predictor

## Minimum Convincing Evidence

至少需要下面 4 类证据：

1. value target 优于 difficulty target
2. 普通 adaptive policy 在 shift 下明显退化
3. group-robust 训练降低 worst-group regret
4. risk-aware fallback 降低 catastrophic under-thinking，且额外成本有限

## Must-Prove Claims

### C1

`prefill-time` 表征中包含与 budget utility 相关的稳定信号，不只是 difficulty signal。

### C2

普通 adaptive reasoning policy 在 distribution shift 下会发生明显的预算误判。

### C3

同时建模 `value-of-compute` 与 `budget-decision risk`，可以降低 OOD regret。

## Main Metrics

主指标：

- `OOD regret`
- `worst-group regret`

关键辅助指标：

- `Accuracy-Cost Pareto`
- `budget calibration ECE`
- `catastrophic under-thinking rate`
- `router overhead`

非主指标：

- token saving
- average latency

## Closest Work Boundaries

### vs The LLM Already Knows

- 他们：difficulty estimation for efficient inference
- 我们：shift-aware compute-value estimation for robust budget decisions

### vs Thought Calibration

- 他们：reasoning-time dynamic stopping
- 我们：prefill-time robust budget allocation

## Success Condition

这个项目成立的最低标准是：

1. 在 source setting 下，full policy 能形成优于 fixed budgets 的 `accuracy-cost` tradeoff
2. 在至少两类 shift 下，`OOD regret` 明显低于：
   - difficulty router
   - value-only router
3. risk-aware fallback 显著减少 catastrophic under-thinking
4. router 自身开销很小，不会把方法变成另一个复杂系统

## Stop / Go Gates

### Gate 1

如果 pilot 阶段看不到 `B0/B1/B2` 明显 utility 差异，则停下来重设 budgets。

### Gate 2

如果 value router 连 in-distribution 都无法超过 difficulty baseline，则停下来重审 utility 定义。

### Gate 3

如果 OOD 下 baseline 没有明显退化，则重新设计 environment shift，否则主问题动机不足。
