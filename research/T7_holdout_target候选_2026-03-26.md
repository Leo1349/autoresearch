# `T7` Holdout Target 候选

- 日期：2026-03-26
- 目的：为当前 `pool2 = {always_b0, always_b1}` 的 `few-shot target calibration` 主线补一个全新 holdout target
- 约束：
  - 优先使用已缓存模型或已有 prompt 变体
  - 不重复 `T1/T2/T4/T5/T6`
  - 要能直接服务于当前论文主线，而不是引入新的大变量

---

## 排名 1：`T7 = Mistral-7B + Structured-CoT + GSM8K`

### 设计

- 模型：`mistralai/Mistral-7B-Instruct-v0.3`
- 任务：`eco_gsm8k_structured_cot`
- prompt：`Structured-CoT`
- domain：`GSM8K`
- shift 类型：`cross-family model + prompt compositional shift`

### 为什么是第一选择

1. **最省资源**
   - `Mistral-7B-Instruct-v0.3` 已经在 `T6` 用过，优先假设远端仍有缓存
   - `Structured-CoT` 模板也已经在 `T1/T5` 用过
   - 这意味着几乎只是在现有系统里换一个新组合，不需要引入新模型或新任务实现

2. **它是“真正新的 target”，但不偏离主线**
   - 不是 `T6`，因为 `T6` 是 `Mistral + Direct`
   - 不是 `T5`，因为 `T5` 是 `Qwen + Structured-CoT`
   - 它测试的是：当 cross-family conservative-failure target 再叠加一个 prompt shift 时，`pool2` calibration 是否仍然能稳定选出 `always_b0`

3. **最适合当 holdout**
   - 当前已经知道：
     - `T4` 更接近 `b1-capture`
     - `T6` 更接近 `b0-fallback`
   - 新的 `T7` 如果仍然表现为明显 `b0-fallback`，就能说明：
     - 当前方法不是只对 `T6` 这个单例有效
     - 它确实抓住了 conservative-failure 这一类 target 的一般规律

### 我对它的预期类型

**更可能是 `b0-fallback`**

理由：

- `T6 = Mistral + Direct` 已经是强 `b0`-dominant
- `Structured-CoT` 在你当前矩阵里通常不会把失败 target 变成更强的 `b1` target
- 对 cross-family target 来说，额外 prompt structure 更可能放大保守 fallback 的必要性，而不是创造新的 `b1` opportunity

### 这个 target 最能回答什么问题

> 当前 `pool2` calibration 的成功，是不是只对 `T6` 这种已有 target 成立，还是对“新的 conservative-failure cross-family target”也成立？

---

## 排名 2：`T7 = Qwen-7B + Short-CoT + GSM8K`

### 设计

- 模型：`Qwen/Qwen2.5-7B-Instruct`
- 任务：`eco_gsm8k_short_cot`
- prompt：`Short-CoT`
- domain：`GSM8K`
- shift 类型：`model-side positive target holdout`

### 为什么它排第二

1. **同样省资源**
   - `Qwen2.5-7B-Instruct` 已经在 `T4/T5` 用过
   - `Short-CoT` 模板已经在 `S2` 用过
   - 代码和 prompt 都是现成的

2. **它补的是另一侧证据**
   - 当前 mixed-target 行为分析已经显示：
     - 大多数 target 都稳定落在 `always_b0`
     - 真正拉开 calibration gain 的是 `T4`
   - 这会让审稿人有一个自然疑问：
     - `b1-capture` target 会不会其实只有 `T4` 这一个特例？
   - 这个候选的价值就在于回答这个问题

3. **它是一个干净的“正向 holdout”**
   - 不引入新 domain
   - 不引入新模型下载
   - 只是在当前 target-side 再补一个可能偏 `b1` 的新 target

### 我对它的预期类型

**更可能是 `b1-capture` 或至少 `b1-leaning`**

理由：

- `Qwen` 家族在你现有结果里已经出现过正向 `b1` 信号
- `Short-CoT` 比 `Structured-CoT` 更克制，更像“适度推理”而不是“重格式化推理”
- 如果它确实落在 `always_b1` 一侧，就能证明 `T4` 不是唯一的正向 target

### 这个 target 最能回答什么问题

> `pool2` calibration 的正向一侧，是不是不只存在于 `T4`，而是可以在新的 Qwen-side holdout target 上复现？

---

## 最终建议

如果只跑一个，我建议先跑：

> **`T7 = Mistral-7B + Structured-CoT + GSM8K`**

原因：

- 成本最低
- 最不需要改系统
- 最像真正的 holdout
- 最适合先完成“方法能否泛化到新 conservative-failure target”的验证

如果这一步成功，再补第二个：

> **`Qwen-7B + Short-CoT + GSM8K`**

这样正负两侧都会有新的 holdout 证据。

---

## 一句话收敛

当前 `T7` 设计最优先考虑的是：

1. **先用 `Mistral + Structured-CoT` 验证新的 `b0-fallback` holdout**
2. **再用 `Qwen + Short-CoT` 验证新的 `b1-capture` holdout**
