# 论文创新性评价：教授 / 顶会评审视角

Date: 2026-05-19

Scope: 基于当前论文草稿、前一轮 P0 修订结果、项目内实验记录，以及一次针对近期 test-time compute / routing 文献的快速 spot-check。本评价关注“创新性是否足以支撑顶会投稿”，而不是重新复述实验结果。

## 1. 总体判断

我的总体判断是：**创新性中上，但不是算法范式级突破**。

如果这篇论文被包装成“提出一个新的强 routing 算法并击败外部 SOTA”，创新性会显得不足，甚至容易被评为 weak reject。因为 adaptive test-time compute、difficulty routing、budget-aware routing、model/query routing、best-of-N compute routing 已经是拥挤方向，单纯提出一个小校准器或预算选择器并不稀缺。

但如果论文被准确定位为：

> **一个关于 shift-robust test-time compute 的诊断型经验研究：证明统一的 source-trained compute router 在异质目标分布下会系统性失效，并展示极小 target-side evidence 可以比更复杂的 source-only router 更可靠。**

那么它有明确创新点，且有潜力成为一篇有价值的顶会 empirical / diagnostic paper。

综合创新性评分：**7.0 / 10**。

这不是“弱创新”，而是“需要正确包装的中强创新”：问题意识和诊断视角强，方法本身偏简单，理论贡献偏会计分解，实证贡献有价值但仍需更多外部复现与规模支撑。

## 2. 分项评分

| 维度 | 评分 | 评价 |
|---|---:|---|
| 问题创新性 | 8.0 / 10 | shift-robust test-time compute under heterogeneous targets 是真实且及时的问题；比普通预算路由更有研究价值。 |
| 概念创新性 | 7.5 / 10 | source composition、target type taxonomy、mixture penalty 组合起来形成了清晰的新视角。 |
| 方法创新性 | 5.5 / 10 | SASC / tiny target calibration 科学上有力，但算法上很简单；不能主打“复杂新方法”。 |
| 理论创新性 | 5.0 / 10 | mixture penalty 更像 diagnostic accounting，不是深理论；适合作为解释工具，而非主要 theorem。 |
| 实证创新性 | 7.0 / 10 | controlled source-target protocols、proxy failure、broad benchmark 支撑了一条不错的经验研究线；但环境数和 broad benchmark 样本仍偏小。 |
| baseline / 复现创新性 | 5.5 / 10 | 外部 baseline 的 adapted diagnostic 定位是诚实的，但不等同于完整 native reproduction。 |
| 顶会叙事潜力 | 7.0 / 10 | 若压缩为“异质 shift 下统一 compute routing 不可迁移”的故事，有较强讨论价值。 |

## 3. 真正有创新性的地方

### 3.1 把问题从“学一个更好的 router”转成“router 是否可迁移”

当前 TTC / adaptive compute 文献通常默认可以根据 difficulty、confidence、budget 或 query features 学一个较通用的 compute policy。本文的价值在于反问：**source 上学到的 compute signal 到 target 上还成立吗？**

这比“又一个 adaptive compute controller”更有创新性。它把研究对象从 policy 本身转移到 **policy transfer under heterogeneous shift**。

### 3.2 target taxonomy 是论文最值得保留的概念贡献

把 target 区分为 `b1_capture` 与 `b0_fallback`，并通过 cost-sensitive utility / `lambda_flip` 描述边界，是当前论文中最有解释力的设计。

它让论文不只是报告“某些环境好，某些环境坏”，而是给出一种可复用的结构语言：不同 target 对 compute 的价值曲线不同，混合后统一策略会牺牲一类 target。

### 3.3 mixture penalty 的价值在“诊断”，不在“定理”

mixture penalty 的公式本身不应被包装成深理论。它的创新性来自使用方式：把 target-agnostic policy 的损失分解成“哪些 target 类型被牺牲、牺牲多少、在 mixture 中占多少权重”。

这是一种有用的实验诊断工具。它可以帮助审稿人理解为什么统一 router 在平均指标上看似合理，但在异质 target 上结构性失败。

### 3.4 tiny target calibration 的科学意义大于算法意义

SASC / tiny target calibration 的算法复杂度不高，但科学意义很强：如果只用少量 target labels 在 `always_b0` 与 `always_b1` 之间选择，就能超过 source-only transfer，那么这说明问题的关键不是 router 太弱，而是 **source-to-target transfer assumption 本身不稳定**。

因此 SASC 应被写成“minimal remedy / diagnostic control”，而不是“主要算法突破”。

### 3.5 negative proxy results 是论文的诚实亮点

disagreement、logprob、prompt complexity、vote proxy 等 label-free proxy 的失败结果，反而增强论文可信度。它们说明本文没有轻率宣称 label-free deployment 已解决，而是指出：当前真正难点在于 target structure 难以从弱 proxy 中可靠识别。

这类负结果在顶会中可以有价值，前提是主文清楚解释其科学含义。

## 4. 创新性不足与审稿风险

### 4.1 方法本身太简单

若审稿人只看 SASC，会认为它接近 labeled validation / model selection：拿少量 target labels 选择 fixed budget。这不是强算法创新。

解决方案：不要把 SASC 写成主要 novelty。主 novelty 应是“发现并度量异质 target 下 source-only routing 的不可迁移性”，SASC 是最小修复。

### 4.2 理论贡献容易被认为是 tautology

如果 mixture penalty 被写成 theorem 且强调 residual 接近 0，审稿人会质疑：这是定义后的代数恒等式，不是预测性理论。

解决方案：统一称为 diagnostic decomposition，并补充它如何指导实验解释或 future screening。

### 4.3 正向证据仍有 T4 依赖风险

当前主协议里 `lambda=0.001` 下稳定的 `b1_capture` 主要依赖 T4。T11/T12 scale-up 可以缓解“单点异常”质疑，但需要在论文中明确它们是 supporting evidence，而不是混入主协议制造更强结论。

### 4.4 外部 baseline 复现仍不够“硬”

BEST-Route-BO1、Lewis-Lim-style confidence 等目前更像 adapted diagnostic baselines。它们有用，但不能声称完整复现外部方法。

解决方案：论文中继续保持 adapted baseline 的诚实边界；若远端资源允许，下一步应优先做更接近 native 的外部 baseline reproduction，至少补齐输入特征、训练目标、调参协议与 label budget 对齐。

### 4.5 broad benchmark 仍是方向性支持

当前 broad benchmark 的价值是说明现象不是完全局限于 GSM8K/MATH 小协议，但样本量和 case 数仍不足以支撑 universal leaderboard claim。

解决方案：继续写成 directional support；若要增强创新性，选择 2-3 个关键 case 扩到 `n=256` 更有价值。

## 5. 与近期文献的相对定位

快速 spot-check 显示，以下方向已经很活跃：

- adaptive / controllable test-time compute survey 已经系统化整理 fixed-budget control 与 dynamic adaptiveness。
- BEST-Route 已经明确做“根据 query difficulty 与 quality threshold 选择模型和 response 数量”的 test-time optimal compute routing。
- 大规模 TTS 研究已经观察到 no single strategy universally dominates，并把 model type、difficulty、budget 纳入策略选择。

因此本文不能把“adaptive compute routing”本身作为创新点。本文应强调的相对缺口是：

> 现有工作多研究如何在一个评测分布或统一 difficulty abstraction 下分配 test-time compute；本文研究的是当 source 与 target 结构不一致时，compute routing 的迁移假设何时崩溃，以及最小 target evidence 如何修复这种崩溃。

这个定位是成立的，也是本文最有希望被认可的创新边界。

## 6. 建议的创新性表述

建议主 claim 压缩为三条：

1. **Phenomenon:** heterogeneous target distributions create a measurable mixture penalty for target-agnostic test-time-compute policies.
2. **Mechanism:** source composition and target type determine whether a compute signal transfers or collapses.
3. **Remedy:** tiny labeled target calibration is a strong minimal intervention, while label-free proxies remain unreliable under the tested shifts.

不建议使用以下表述作为主 claim：

- “We propose a new SOTA adaptive compute router.”
- “We solve label-free test-time compute deployment.”
- “The mixture penalty theorem explains all failures.”
- “Our broad benchmark proves universal superiority.”

## 7. 顶会接收前景判断

如果按“新算法 paper”投稿：**Weak Reject 风险较高**。

如果按“diagnostic empirical paper + minimal calibration remedy”投稿：**Borderline 到 Weak Accept 有机会**。

如果继续补强以下三点，则创新性和说服力会明显上升：

1. 增加更 native 的外部 baseline reproduction，尤其是 difficulty/confidence/routing 类方法。
2. 增加 target 环境数量或至少扩充 T11/T12 类支持实验，降低 T4 依赖。
3. 把 label-free proxy failure 写成明确科学发现，而不是方法短板的被动辩解。

## 8. 最终教授式评价

这篇工作最强的地方不是“发明了一个复杂算法”，而是抓住了一个被许多 test-time compute 工作默认跳过的前提：**compute policy 的最优性不一定能跨 target 迁移**。

这个问题意识是有创新性的。当前论文已经有足够材料支撑一篇严肃的经验诊断论文，但必须克制方法包装，避免把简单 calibration、代数分解和方向性 broad benchmark 写成过强贡献。

最理想的论文气质应是：**冷静、结构化、证据约束强**。让审稿人觉得作者发现了一个真实失败模式，并用最小工具把它剖开，而不是在已有 adaptive routing 赛道里声称又赢了一个排行榜。

## 9. 本轮操作记录

- Skill / workflow:
  - Read `C:\Users\Administrator\.codex\skills\using-superpowers\SKILL.md`.
- Local paper context inspected:
  - `paper/sections/0_abstract.tex`
  - `paper/sections/1_introduction.tex`
  - `paper/sections/2_related_work.tex`
  - `paper/sections/3_problem_setup.tex`
  - `paper/sections/4_results.tex`
  - `paper/sections/5_conclusion.tex`
- Project log context inspected:
  - `research/运行命令与实验记录.md`
  - `research/项目已完成工作记录.md`
  - `research/PAPER_TOPCONF_REVIEW_2026-05-18.md`
- External literature spot-check queries:
  - `site:arxiv.org adaptive test-time compute language models routing budget`
  - `site:arxiv.org test-time compute scaling language models reasoning budget allocation`
  - `site:arxiv.org Best-of-N test-time compute language models routing`
  - `site:arxiv.org confidence based routing chain-of-thought budget language models`
  - `"BEST-Route" LLM arxiv`
  - `"BEST-Route" "test-time" compute`
  - `"budget" "routing" "chain-of-thought" LLM "arXiv"`
- Main external references checked:
  - `https://arxiv.org/abs/2507.02076`
  - `https://arxiv.org/abs/2506.22716`
  - `https://arxiv.org/abs/2512.02008`
  - `https://arxiv.org/abs/2505.16122`
- Code changes:
  - None.
- Documentation changes:
  - Added `research/PAPER_INNOVATION_EVALUATION_2026-05-19.md`.
  - Appended this evaluation to project operation / completion records.
