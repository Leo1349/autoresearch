# 阶段 4：代码起点选择标准与推荐 Repo

- 日期：2026-03-23
- 面向课题：`Shift-Aware Value-of-Compute Prediction for Robust Test-Time Compute Allocation`
- 目的：为该研究确定**最合适的可复用代码起点**，避免从零重写所有推理、评测、数据读取和结果落盘逻辑

---

## 1. 先说结论

### 最推荐的主代码起点

**主仓库：`EleutherAI/lm-evaluation-harness`**  
https://github.com/EleutherAI/lm-evaluation-harness

### 最推荐的后端

**后端：`huggingface/transformers`**
https://github.com/huggingface/transformers

### 推荐使用方式

不要把某个仓库直接拿来“原样做研究”，而要采用下面这个结构：

> **以 `lm-evaluation-harness` 作为任务、prompt、评测和结果管理骨架，以 `transformers` 作为你自己的 hidden-state 与预算控制后端。**

换句话说：

- `lm-evaluation-harness` 负责：
  - benchmark
  - prompt
  - parser
  - metrics
  - 本地模型 / 本地 benchmark 接口
  - 结果组织

- `transformers` 负责：
  - 精确控制 `B0 / B1 / B2`
  - 提取 `prefill hidden states`
  - 提取 entropy / logits
  - 实现你自己的 `Value Head` / `Risk Head`

### 不推荐作为主起点的仓库

1. `vllm-project/vllm`
2. `huggingface/lighteval`
3. `openai/simple-evals`

它们各有价值，但不适合作为这个课题的**主研究底座**。

---

## 2. 你的课题真正需要什么代码能力

这个课题不是普通 benchmark eval，也不是单纯的 serving 工程。它要求代码起点同时满足下面 5 个条件。

### 标准 S1：必须容易拿到 hidden states

这是硬性条件，因为你的核心输入就是：

- `prefill-time` hidden representation
- logit entropy
- margin 等 cheap uncertainty signals

如果一个框架很快，但 hidden states 获取麻烦、脆弱或 API 不稳定，它就不适合作为主起点。

### 标准 S2：必须能精确控制预算阶梯

你需要稳定复现：

- `B0`: direct answer
- `B1`: short CoT
- `B2`: best-of-N / self-consistency

所以必须能明确控制：

- prompt template
- `max_new_tokens`
- `temperature`
- `num_return_sequences`
- aggregation

### 标准 S3：必须方便做 environment shift

你的主问题是 shift-aware policy，因此代码起点必须容易切换：

- model
- prompt template
- dataset
- answer format

如果这些东西被写死，后面会非常痛苦。

### 标准 S4：必须方便加入自定义指标

你不是只看 accuracy。你还要算：

- utility
- policy regret
- catastrophic under-thinking
- worst-group regret
- budget calibration

所以评测框架必须允许你定义自有指标与结果表。

### 标准 S5：必须足够轻

你是单人 + 单卡推进。一个“什么都能做”的巨型框架，不一定适合你。

最合适的起点应该是：

- 功能够用
- 易改
- 易插你自己的模块
- 不强迫你接受一整套复杂生态

---

## 3. 候选仓库筛选结果

## 候选 A：EleutherAI/lm-evaluation-harness

仓库：
https://github.com/EleutherAI/lm-evaluation-harness

### 它适合你的地方

官方 README 明确说明它提供：

- “a unified framework to test generative language models on a large number of different evaluation tasks”
- 支持 `transformers`
- 支持本地模型和 benchmark
- 支持自定义 prompt 与 evaluation metrics

具体可见：

- 支持本地模型和 benchmark：[EleutherAI/lm-evaluation-harness README](https://github.com/EleutherAI/lm-evaluation-harness) 第 318-320 行附近
- 支持自定义 prompt 与 metrics：[EleutherAI/lm-evaluation-harness README](https://github.com/EleutherAI/lm-evaluation-harness) 第 297-300, 318-320 行附近
- 支持本地 Hugging Face 模型路径：[EleutherAI/lm-evaluation-harness README](https://github.com/EleutherAI/lm-evaluation-harness) 第 393-395 行附近

这个仓库最适合你的原因是：

1. **benchmark 和任务层很成熟**
   - 它本来就是评测框架，不需要你自己重写大半套任务读取和打分逻辑。

2. **对 reasoning benchmark 友好**
   - GSM8K、BBH 一类任务生态成熟。

3. **自定义 prompt / extraction / 多 generation 能力较强**
   - 这正好对应你的 `B0/B1/B2`。

4. **本地模型与 Hugging Face 后端兼容好**
   - 这让你能在同一骨架里接开源模型。

5. **论文圈接受度高**
   - README 明确写到它被 Hugging Face Open LLM Leaderboard 使用，并被许多组织内部使用。

### 它不够好的地方

它本身**不是为 hidden-state research 设计的**。

也就是说：

- 它擅长 eval
- 但不直接替你做好 prefill hidden-state 提取

所以它不应该被当成“唯一框架”，而应该被当成：

> **任务与评测层骨架**

---

## 候选 B：huggingface/transformers

仓库：
https://github.com/huggingface/transformers

文档：
https://huggingface.co/docs/transformers/main/en/main_classes/text_generation

### 它适合你的地方

`transformers` 文档明确支持在 `generate()` 时返回：

- `output_hidden_states`
- `output_scores`
- `return_dict_in_generate`

可见：

- [Transformers Generation docs](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation) 第 161-167 行附近

这意味着它天然适合做你的核心研究逻辑：

1. 控制生成预算
2. 取 hidden states
3. 取 logits / entropy
4. 自定义采样和 aggregation

### 它不够好的地方

如果只用 `transformers` 从零搭全套实验，会导致你必须自己重写：

- benchmark 数据读取
- prompt 组织
- parser
- metrics
- 结果表

这会消耗大量时间，而且这些工作本身不是论文贡献。

所以：

> `transformers` 非常适合做研究核心后端，但不适合单独作为整套实验框架。

---

## 候选 C：huggingface/lighteval

仓库：
https://github.com/huggingface/lighteval

### 它的优点

它是一个很强的现代 eval 工具，支持很多后端和很多 benchmark。

README 提到：

- 支持 1000+ tasks
- 支持多 backend
- 支持 custom task / custom metric

### 它为什么不是你的最佳主起点

最关键的问题不是功能，而是环境契合度。

它在 README 里明确写了：

- **“lighteval is currently completely untested on Windows, and we don't support it yet.”**

来源：

- [lighteval README / installation](https://github.com/huggingface/lighteval) 第 321-325 行附近

你当前工作环境是 Windows / PowerShell，这个点已经足以让它降级为“候选备选”，而不是主起点。

此外，它更偏“all-in-one eval toolkit”，对你这种要做 hidden-state 研究、要插入自定义 controller 的场景，不如 `lm-eval-harness + transformers` 简洁。

### 结论

`lighteval` 适合作为：

- 参考实现
- 未来 Linux 环境下的备选评测框架

但不适合作为你当前主线底座。

---

## 候选 D：vllm-project/vllm

仓库：
https://github.com/vllm-project/vllm

### 它的优点

`vLLM` 的优势非常明确：

- 高吞吐推理
- 内存效率高
- serving 很强

官方 README 写得很清楚，它是：

- “a fast and easy-to-use library for LLM inference and serving”
- 支持高吞吐、parallel sampling、OpenAI-compatible API 等

来源：

- [vLLM README](https://github.com/vllm-project/vllm) 第 382-401 行附近

### 它为什么不适合作为你的主研究底座

原因只有一个，但足够致命：

> **hidden-state 获取不够自然。**

官方 issue / RFC 很能说明问题：

1. 2023-11-30 的 issue `#1857`，用户询问如何拿到最后 token hidden state，最后是 **closed as not planned**。  
   来源：
   - [vLLM issue #1857](https://github.com/vllm-project/vllm/issues/1857)

2. 2025-01-21 的 RFC `#12249` 明确写道，当前 hidden states 的抽取方式**still not user-friendly enough**。  
   来源：
   - [vLLM RFC #12249](https://github.com/vllm-project/vllm/issues/12249)

这并不意味着 vLLM 不能做，而是意味着：

- 用它做 serving 很好
- 用它做 hidden-state research 会增加很多额外工程摩擦

### 结论

`vLLM` 最适合在这个项目里扮演：

- **后期加速器**

比如：

- 当你已经用 `transformers` 验证完方法
- 想批量跑 `B2`
- 想扩主实验吞吐

这时可以考虑引入 vLLM。

但它不适合作为第一阶段主起点。

---

## 候选 E：openai/simple-evals

仓库：
https://github.com/openai/simple-evals

### 它的优点

这个仓库非常轻，结构简单，适合做：

- API-based eval
- 小规模 benchmark 脚手架

### 它为什么不适合你

有两个直接原因：

1. 它在 README 里明确写了：
   - **“July 2025: simple-evals will no longer be updated for new models or benchmark results.”**
   - 来源：
   - [openai/simple-evals README](https://github.com/openai/simple-evals) 第 290-293 行附近

2. 它主要面向 API eval，不是面向本地开源模型 hidden-state 研究。

因此它可以借鉴“轻量组织方式”，但不适合作为主工程底座。

---

## 4. 代码起点选择评分

评分维度：

- `H`: hidden-state 易用性
- `B`: budget 控制能力
- `E`: eval / benchmark 复用能力
- `W`: Windows / 当前环境适配度
- `M`: 可维护性与轻量性

满分 10。

| Repo | H | B | E | W | M | 总评 |
| --- | --- | --- | --- | --- | --- | --- |
| `EleutherAI/lm-evaluation-harness` | 6 | 8 | 10 | 8 | 8 | **8.0** |
| `huggingface/transformers` | 10 | 10 | 4 | 9 | 7 | **8.0** |
| `huggingface/lighteval` | 6 | 7 | 9 | 3 | 7 | **6.4** |
| `vllm-project/vllm` | 4 | 8 | 5 | 7 | 7 | **6.2** |
| `openai/simple-evals` | 2 | 4 | 5 | 8 | 8 | **5.4** |

解释：

- `lm-evaluation-harness` 和 `transformers` 各有强项，但**合起来最合适**
- 单独选任何一个，都不如“两层结构”稳

---

## 5. 最推荐的实际架构

## 方案：双层架构

### Layer 1：任务与评测层

使用：

- `EleutherAI/lm-evaluation-harness`

负责：

- benchmark 读取
- task config
- prompt template 管理
- parser / answer extraction
- 标准结果输出
- baseline eval

### Layer 2：研究方法层

使用：

- `transformers`

负责：

- 精确运行 `B0/B1/B2`
- 提取 hidden states / logits / entropy
- 计算 utility
- 训练 `Value Head`
- 训练 `Shift-Risk Head`
- 实现 conservative fallback policy

### Layer 3：可选加速层

后期可选：

- `vLLM`

仅用于：

- 批量跑高成本预算
- 扩大 `B2` 数据生成吞吐

不要在项目最前面就引入。

---

## 6. 你应该怎么 fork / 组织代码

建议不要直接改 `lm-evaluation-harness` 内核太多，而是采用下面组织方式：

```text
your-research-repo/
  third_party/
    lm-evaluation-harness/
  eco_thinker/
    budgets/
    features/
    labels/
    models/
    policies/
    analysis/
    scripts/
  configs/
  results/
  research/
```

### 推荐原则

1. `lm-evaluation-harness` 尽量少改
   - 只做必要的 task / prompt / parser 扩展

2. 你的研究逻辑全部放进 `eco_thinker/`
   - 预算
   - 特征
   - utility
   - regret
   - controller

3. 所有 baseline 与你的方法都走同一套 runner
   - 避免不公平对比

4. 评测脚本和训练脚本分开
   - 训练只服务 controller
   - 推理由统一 runner 负责

---

## 7. 最小起步版本

如果你现在就开始，建议按这个顺序：

### 第一步

先拿 `lm-evaluation-harness` 作为 benchmark / task 起点。

### 第二步

先不要接 vLLM，直接用 `transformers` 跑一个最小 pipeline：

- 20 条样本
- 1 个模型
- 2 个 prompt
- `B0/B1/B2`

### 第三步

确认下面四件事都能跑通：

1. parser 正确
2. utility 正确
3. hidden-state dump 正确
4. baseline eval 正确

### 第四步

再扩到：

- full pilot
- value router
- risk head

---

## 8. 最终建议

如果只给一个明确建议，就是：

> **主起点选 `EleutherAI/lm-evaluation-harness`，但研究核心后端必须自己用 `transformers` 实现；不要把 `vLLM` 当主研究底座。**

这是最符合你当前课题和资源条件的方案，因为它同时满足：

- 不从零重写 benchmark/eval 基础设施
- 保留 hidden-state research 的自由度
- 保持工程复杂度可控
- 方便后期加速

---

## 9. 下一步建议

如果继续推进，下一步最有价值的不是再搜 repo，而是直接做两件事：

1. 把推荐架构落成一份**本地项目骨架设计**
2. 选定 `lm-evaluation-harness` 的具体 fork 方式，并写出第一批脚本接口

建议下一份文档：

- `research/阶段-5_实验代码骨架设计.md`

内容包括：

- 目录结构
- 核心类设计
- runner 接口
- feature dump 接口
- policy eval 接口
- 结果文件格式
