# Environment Matrix

- 日期：2026-03-23
- 目的：固定 source / target environments，避免后面 OOD 评测随意变动

---

## 1. Design Principles

environment 定义为：

```text
e = (model, prompt_template, domain, answer_format)
```

设计原则：

1. shift 必须真实可控
2. parser 必须稳定
3. `B0/B1/B2` 必须在该环境下形成有意义的 utility 差异
4. 初版 environment 数量要小，不要失控

---

## 2. Budget Ladder

| Budget | Prompt Style | Generation | Sampling | Cost Intent |
| --- | --- | --- | --- | --- |
| `B0` | Direct answer | `max_new_tokens=32` | greedy | 最低成本 |
| `B1` | Short CoT | `max_new_tokens=128` | greedy | 中等成本 |
| `B2` | CoT + Best-of-N | `max_new_tokens=128` | `N=4`, `temperature=0.7` | 最高成本 |

固定规则：

- `B2` 初版固定 `N=4`
- 所有环境共享同一 budget 定义
- 不允许后期为了追结果随意改 budget

---

## 3. Source Environments

## Source Group S1

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Direct`
- `domain`: `GSM8K`
- `answer_format`: `numeric`
- 角色：最基础 source environment
- 优先级：MUST-RUN

## Source Group S2

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Short-CoT`
- `domain`: `GSM8K`
- `answer_format`: `numeric`
- 角色：同 domain 的 prompt variation
- 优先级：MUST-RUN

## Source Group S3

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Direct`
- `domain`: `BBH-symbolic`
- `answer_format`: `short-text`
- 角色：跨 domain 的 source support
- 优先级：MUST-RUN

## Source Group S4

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Short-CoT`
- `domain`: `BBH-logical`
- `answer_format`: `short-text`
- 角色：补充 source 组多样性
- 优先级：NICE-TO-HAVE

---

## 4. Target Environments

## Target Group T1: Prompt Shift

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Structured-CoT`
- `domain`: `GSM8K`
- `answer_format`: `numeric`
- shift 类型：prompt shift
- 目标：检测 prompt 改写是否导致 budget policy 失灵
- 优先级：MUST-RUN

## Target Group T2: Domain Shift

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Direct`
- `domain`: `MATH-500`
- `answer_format`: `boxed / numeric`
- shift 类型：domain shift
- 目标：检测 source math-arithmetic 到 formal math 的迁移退化
- 优先级：MUST-RUN

## Target Group T3: Domain Shift

- `model`: `Llama-3-8B-Instruct`
- `prompt_template`: `Short-CoT`
- `domain`: `BBH-unseen-subset`
- `answer_format`: `short-text`
- shift 类型：task-family shift
- 目标：检测未见推理模式
- 优先级：MUST-RUN

## Target Group T4: Model Shift

- `model`: `Qwen2.5-7B-Instruct`
- `prompt_template`: `Direct`
- `domain`: `GSM8K`
- `answer_format`: `numeric`
- shift 类型：model shift
- 目标：检测跨 backbone 的 budget policy 稳定性
- 优先级：MUST-RUN

## Target Group T5: Model + Prompt Shift

- `model`: `Qwen2.5-7B-Instruct`
- `prompt_template`: `Structured-CoT`
- `domain`: `GSM8K`
- `answer_format`: `numeric`
- shift 类型：compositional shift
- 目标：检测双重 shift 下的 worst-case behavior
- 优先级：NICE-TO-HAVE

---

## 5. Prompt Template Sketch

## Template P0: Direct

目标：

- 最低额外结构
- 适配 `B0`

格式原则：

- 简洁
- 不鼓励思维链
- 直接输出答案

## Template P1: Short-CoT

目标：

- 适配 `B1`
- 控制 reasoning 长度

格式原则：

- 简短推理
- 最后单独输出答案

## Template P2: Structured-CoT

目标：

- 用于 prompt shift 测试
- 明显不同于 source 模板

格式原则：

- 明确逐步推理
- 增强格式约束

---

## 6. Parser Plan

| Answer Format | Parser | Risk |
| --- | --- | --- |
| `numeric` | regex + normalization | 低 |
| `boxed` | boxed extractor + fallback numeric extractor | 中 |
| `short-text` | exact / normalized string match | 中 |

Parser 必做事项：

1. 单元测试
2. 小样本人工核对
3. parser error 单独记录，不与模型错误混淆

---

## 7. Pilot Plan

每个 MUST-RUN environment 先抽：

- `50-100` 条样本

先完成：

1. `B0/B1/B2` 三档运行
2. parser 校验
3. utility 分布检查
4. 预算差异检查

只有 pilot 通过，才能放大规模。

---

## 8. Go / No-Go Conditions

### Continue If

1. `B0/B1/B2` 成本单调
2. 至少部分样本存在明显 budget utility 差异
3. parser 稳定
4. target environments 确实造成可观 shift

### Rework If

1. `B2` 质量波动过大
2. parser 错误率高
3. source 与 target 几乎没有差别
4. 预算设计导致 utility 定义不稳定

---

## 9. Final Recommended First Pass

第一轮只跑下面 4 个 environment：

1. `S1`: Llama-3 + Direct + GSM8K
2. `S2`: Llama-3 + Short-CoT + GSM8K
3. `T1`: Llama-3 + Structured-CoT + GSM8K
4. `T4`: Qwen2.5 + Direct + GSM8K

理由：

- 环境足够小
- parser 最稳定
- prompt shift 与 model shift 都具备
- 最容易先验证“shift-aware”问题是否真实存在
