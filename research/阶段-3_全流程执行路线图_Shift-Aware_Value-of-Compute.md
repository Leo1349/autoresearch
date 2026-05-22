# 阶段 3：全流程执行路线图

## 项目名

**Shift-Aware Value-of-Compute Prediction for Robust Test-Time Compute Allocation**

## 适用范围

本路线图用于把当前 proposal：

- [阶段-1_文献防御与顶会故事线.md](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/阶段-1_文献防御与顶会故事线.md)
- [阶段-1_参考文献表.md](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/阶段-1_参考文献表.md)
- [阶段-2_首推赛道_Shift-Aware_Value-of-Compute_研究方案.md](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/阶段-2_首推赛道_Shift-Aware_Value-of-Compute_研究方案.md)

推进成一套完整、可执行、可写成论文的研究工程。

这份文档不是概念性说明，而是**按执行顺序拆开的任务清单**。你可以按阶段推进，也可以回滚，但每个阶段都必须有明确输出和过关标准。

---

## 总体流程总览

整个项目建议按下面 12 个阶段推进：

1. `P0` 课题冻结与问题边界锁定
2. `P1` 文献梳理与 novelty defense 收尾
3. `P2` 理论目标与方法定义
4. `P3` 实验基础设施搭建
5. `P4` 数据集与 environment 构造
6. `P5` 预算标注与数据生成
7. `P6` 特征提取与训练样本构造
8. `P7` 模型训练与策略实现
9. `P8` 主实验评测
10. `P9` 分析、消融与失败案例
11. `P10` 论文写作与图表生成
12. `P11` 自动 review、修稿与投稿准备

建议的执行原则：

- 每个阶段都要有**产物**
- 每个阶段都要有**继续/停止条件**
- 任何一个核心假设被证伪，都要尽早止损，不要硬堆实验

---

## P0：课题冻结与问题边界锁定

### 目标

在开始工程和实验前，把“这篇论文到底研究什么、不研究什么”冻结下来，避免后期漂移回拥挤赛道。

### 必做任务

1. 把论文的 canonical problem statement 固定成一句话。
   - 推荐版本：
   - `We study whether a budget decision remains reliable under distribution shift, rather than merely whether adaptive reasoning saves compute in-distribution.`

2. 把 canonical Chinese statement 也固定下来。
   - 推荐版本：
   - `我们研究的不是如何更省 token，而是预算策略在分布偏移下何时失灵，以及如何稳住这种预算决策。`

3. 写清楚三条明确非目标。
   - 不做 token compression
   - 不做 generic difficulty estimation
   - 不做复杂 verifier / PRM / RL 系统

4. 冻结论文主贡献数。
   - 主贡献：1 个
   - supporting contribution：最多 1 个

5. 冻结预算阶梯。
   - `B0`: direct answer
   - `B1`: short CoT
   - `B2`: best-of-N / self-consistency

6. 冻结主要分布偏移类型。
   - prompt shift
   - domain shift
   - model shift

### 输出物

- 一个固定版问题锚点文件，建议命名：
  - `research/problem_anchor.md`

### 过关标准

- 你能用 3 句话内说明：
  - 这篇文章研究什么
  - 和 difficulty estimation 有什么不同
  - 和 token efficiency 有什么不同

### 风险提示

- 如果 P0 没锁住，后面很容易又滑回：
  - “hidden state 预测难度”
  - “更短 reasoning 更省”
  - “generic early stopping”

---

## P1：文献梳理与 Novelty Defense 收尾

### 目标

把文献工作从“看过一些论文”提升到“能 defend 为什么你的问题不是已有方法的简单变体”。

### 1.1 文献分桶

把现有参考文献分成 5 类：

1. **总体 framing**
   - Snell et al. 2024
   - s1 2025

2. **adaptive trigger / scaling**
   - AdaCoT
   - T²
   - CoRefine

3. **hidden-state / probe / calibration**
   - Thought Calibration
   - InnerThoughts
   - The LLM Already Knows

4. **early stopping**
   - REFRAIN
   - 相关 stopping / halting work

5. **robustness / shift / transfer**
   - 专门补查 compute policy 在 shift 下的稳健性工作
   - 如果没有直接同题论文，要记录“最近邻”而不是空喊没人做

### 1.2 每篇文献要提取的字段

对每篇核心文献，都要提取以下字段：

- 论文要解决的问题
- 预算/推理控制发生在什么时间点
  - prefill-time
  - decoding-time
  - post-hoc
- 输入信号是什么
  - hidden states
  - logits
  - reasoning trace
  - verifier score
- 预测的对象是什么
  - difficulty
  - confidence
  - answer correctness
  - stopping criterion
  - compute utility
- 训练方式是什么
  - supervised
  - RL
  - training-free
- 评测关注什么
  - accuracy
  - tokens
  - latency
  - calibration
  - transfer / OOD
- 与你课题的重叠点
- 与你课题的关键差异

### 1.3 必须完成的文献产物

建议新增以下文件：

- `research/lit_review_matrix.csv`
- `research/lit_reading_notes.md`
- `research/closest_work_comparison.md`

其中 `closest_work_comparison.md` 至少要有三组明确对比：

1. 与 `The LLM Already Knows`
2. 与 `Thought Calibration`
3. 与 `AdaCoT` / `T²`

### 1.4 文献阶段必须回答的 6 个问题

1. 现有方法大多在什么 setting 下学预算策略？
2. 现有方法有没有把“预算判断的可靠性”作为主对象？
3. 现有方法有没有把 shift robustness 作为主结果？
4. 现有方法是否主要用 in-distribution 指标？
5. 现有方法的决策是在 prefill-time 还是 reasoning 过程中？
6. 你这篇文章最小但本质的 delta 究竟是什么？

### 输出物

- 完整的文献对比矩阵
- novelty defense 笔记
- 论文 related work 初版骨架

### 过关标准

- 你能在不看笔记的情况下，明确说出：
  - “为什么我们不是 difficulty paper”
  - “为什么我们不是 stopping paper”
  - “为什么我们的 main result 必须是 OOD regret，而不是 token saving”

### 风险提示

- 文献阶段最常见错误不是漏读论文，而是**没有抽象出真正的比较维度**

---

## P2：理论目标与方法定义

### 目标

把 proposal 中的概念写成真正可训练、可评估、可在论文里推导的对象。

### 2.1 形式化对象

必须形式化定义以下内容：

1. `Query`
   - 输入问题 `x`

2. `Environment`
   - `e = (model, prompt_template, domain, answer_format)`

3. `Budget ladder`
   - `B0, B1, B2`

4. `Cost`
   - `c(B0), c(B1), c(B2)`

5. `Outcome`
   - `y_b(x,e)`：预算 `b` 下是否正确

6. `Utility`
   - `u_b(x,e) = y_b(x,e) - λ * c_b(x,e)`

7. `Oracle budget`
   - `b*(x,e) = argmax_b u_b(x,e)`

8. `Policy`
   - `π(x) -> B`

9. `Policy regret`
   - `Regret(x,e) = u_{b*}(x,e) - u_{π(x)}(x,e)`

### 2.2 必须写清楚的理论问题

至少把下面 4 个问题写成清楚的假设或 proposition：

1. **H1**
   - prefill-time representation 中包含 compute-value signal

2. **H2**
   - 单纯 value prediction 在 shift 下会退化

3. **H3**
   - 引入 group-robust objective 可以降低 worst-group regret

4. **H4**
   - risk-aware fallback 可以减少 catastrophic under-thinking

### 2.3 理论推导要做到什么程度

这个项目不必强行做大定理，但至少要完成下面三类推导：

1. **定义推导**
   - utility, regret, catastrophic under-thinking 的数学定义

2. **目标函数推导**
   - 为什么训练 `value + margin + group + risk` 是合理的

3. **策略推导**
   - 为什么高风险时使用 conservative fallback 比纯贪心预算策略更稳

### 2.4 可以写进论文的最小理论 statement

建议至少准备一个“弱但有用”的命题：

> 如果某预算策略在环境组上存在系统性偏置，则只优化平均 utility 会掩盖 worst-group failure；最差组驱动的训练和高风险 fallback 能减少平均指标相同情况下的高 regret 长尾错误。

如果推不出严格 theorem，就把它写成：

- proposition
- intuition
- empirical justification

不要强行写不稳的数学证明。

### 2.5 理论阶段的产物

建议新增：

- `research/theory_notes.md`
- `research/notation_table.md`
- `research/core_objectives.md`

### 输出物

- 数学符号表
- 目标函数文档
- 主假设与命题列表

### 过关标准

- 不靠口头描述，仅凭公式就能说明：
  - 训练目标
  - 评测目标
  - 和 difficulty estimation 的差异

### 风险提示

- 理论阶段最大的坑是概念混用：
  - difficulty
  - correctness confidence
  - budget confidence
  - compute utility

这四个不能混成一个东西。

---

## P3：实验基础设施搭建

### 目标

在跑数据前，把实验工程搭好，保证后面不是一边堆脚本一边修逻辑。

### 3.1 项目目录建议

建议在研究代码目录中拆成：

```text
eco_thinker/
  configs/
  data/
  prompts/
  scripts/
  runners/
  features/
  labels/
  policies/
  analysis/
  figures/
  tables/
  logs/
```

### 3.2 必做基础模块

1. **统一配置系统**
   - 模型名
   - prompt 模板
   - 预算定义
   - dataset split
   - sampling 参数

2. **统一推理 runner**
   - 同一接口支持 `B0/B1/B2`

3. **统一答案解析器**
   - 支持不同 benchmark 的 answer extraction

4. **统一成本记录器**
   - token 数
   - latency
   - optional memory / FLOPs proxy

5. **统一 feature dump**
   - 只存需要的 hidden states
   - 不存整段 activation

6. **统一结果存储格式**
   - jsonl / parquet 二选一

### 3.3 工程规范

必须做到：

- 所有实验可复现
- 每个实验有唯一 config
- 结果文件命名规则固定
- 每次运行都带 seed
- 所有 parser 和 evaluator 单独测试

### 3.4 建议先写的脚本

1. `run_budget_eval.py`
2. `extract_prefill_features.py`
3. `build_utility_labels.py`
4. `train_value_router.py`
5. `train_shift_risk.py`
6. `evaluate_policy.py`
7. `analyze_regret.py`

### 输出物

- 一套可运行的脚本骨架
- 最小化 config 样例
- 一次 toy run 的成功日志

### 过关标准

- 能对 20 个样本跑完 `B0/B1/B2`
- 正确保存答案、cost、hidden features、parser 结果

### 风险提示

- 不要在这个阶段就开始大规模跑实验
- 先保证 pipeline 正确，再开始烧卡

---

## P4：数据集与 Environment 构造

### 目标

构造 source/target environments，并让 environment shift 成为一个可控、可复现实验对象。

### 4.1 数据集选择

建议初版：

- `GSM8K`
- `MATH-500`
- `BBH` 中 2-4 个子任务

### 4.2 选择原则

每个数据集必须回答：

- 是否有标准答案
- 是否容易解析
- 是否能稳定复现 B0/B1/B2 的预算收益差异
- 是否能形成真实 shift，而不是纯噪声

### 4.3 Prompt Template 设计

至少准备 3 类 prompt：

1. `Direct`
   - 直接作答

2. `Short-CoT`
   - 简短推理后作答

3. `Structured-CoT`
   - 明确要求逐步推理

必要时再加：

4. `Format-Constrained`
   - 要求输出 boxed answer 或 strict final format

### 4.4 Answer Format 设计

为不同环境设计标准化 answer parser：

- final numeric
- boxed expression
- yes/no
- multiple-choice

### 4.5 Environment Split 设计

至少做三类 split：

1. **Prompt shift**
   - train: Direct + Short-CoT
   - test: Structured-CoT / unseen template

2. **Domain shift**
   - train: GSM8K + 部分 BBH
   - test: MATH-500 或 unseen BBH subset

3. **Model shift**
   - train policy features from `Llama-3-8B`
   - test on `Qwen2.5-7B/8B`

### 4.6 数据清洗任务

1. 去除答案字段缺失项
2. 去除 parser 无法稳定抽取答案的题目
3. 检查重复样本
4. 检查异常长样本
5. 为每条样本生成唯一 ID

### 4.7 先做小样本 pilot

每个 environment 先抽：

- 50 到 100 个样本

先验证：

- parser 正确率
- 预算差异是否存在
- 模型是否稳定输出

### 输出物

- `research/dataset_plan.md`
- `research/environment_matrix.md`
- `research/parser_spec.md`

### 过关标准

- 每个 environment 都有明确：
  - 数据来源
  - prompt
  - answer format
  - cost config

### 风险提示

- environment 不要设计得过多，否则实验会失控
- 初版宁可少而干净，也不要多而混乱

---

## P5：预算标注与数据生成

### 目标

为每条 query 生成 `B0/B1/B2` 下的真实表现和成本，形成训练与评测的底层监督数据。

### 5.1 对每条样本必须生成的内容

对每个 `(x,e)`，至少保存：

- `answer_B0`
- `answer_B1`
- `answer_B2`
- `correct_B0`
- `correct_B1`
- `correct_B2`
- `cost_B0`
- `cost_B1`
- `cost_B2`
- optional:
  - sampled traces
  - entropy
  - parser metadata

### 5.2 预算配置固定

必须在实验开始前写死：

- `B0` 的 token 上限
- `B1` 的 prompt 和 token 上限
- `B2` 的 sample 数、temperature、aggregation rule

不要中途偷偷改 budget，否则 utility 定义会漂移。

### 5.3 标注流程

1. 先跑 `B0`
2. 再跑 `B1`
3. 再跑 `B2`
4. 统一解析答案
5. 统一记录 cost
6. 统一计算 utility

### 5.4 B2 的稳定性处理

由于 `B2` 含随机采样，必须额外做两件事：

1. 对小子集重复运行 `B2`
2. 测量 utility variance

如果 variance 很大：

- 降低 `N`
- 固定 temperature
- 对边际收益接近 0 的样本降权

### 5.5 必做数据质量检查

1. parser 抽取失败率
2. `B0/B1/B2` 的平均成本是否单调递增
3. `B0/B1/B2` 的平均正确率是否符合直觉
4. 是否存在异常样本：
   - `B2` 比 `B0` 更差很多
   - 解析器将明显正确答案判错

### 输出物

- `labels/budget_runs_*.jsonl`
- `labels/utility_labels_*.jsonl`
- `research/label_quality_report.md`

### 过关标准

- 至少 500 条训练样本和 200 条验证样本的预算标注完成
- 数据质量检查通过

### 风险提示

- 标注阶段最贵，必须先做 pilot
- 不要一上来跑 2 万条

---

## P6：特征提取与训练样本构造

### 目标

把原始预算结果转成可训练的 router 输入和监督信号。

### 6.1 Feature 提取任务

从 `prefill-time` 提取：

1. multi-layer last-token hidden states
2. logit entropy
3. top-1 / top-2 margin
4. prompt length
5. optional:
   - tokenizer stats
   - instruction type ID

### 6.2 存储规范

每条样本建议保存：

- `sample_id`
- `environment_id`
- `feature_vector`
- `utility_B0`
- `utility_B1`
- `utility_B2`
- `oracle_budget`
- `delta_01`
- `delta_12`

### 6.3 Risk 标签构造

这是本项目最关键也最容易做错的部分。

建议至少尝试 3 种 risk label 定义：

1. **Cross-environment inconsistency**
   - 同类样本在不同 source environments 下最佳预算翻转

2. **Near-tie instability**
   - 不同预算 utility 很接近，margin 小

3. **Held-out regret event**
   - 在 held-out environment 上 value-only policy 的高 regret 样本

之后比较哪一种定义更有效。

### 6.4 数据集切分

训练 / 验证 / 测试必须分开到：

- query 级
- environment 级

不能只随机打散 query，否则 shift 评测会泄漏。

### 输出物

- `features/*.pt` 或 `features/*.npy`
- `research/feature_spec.md`
- `research/risk_label_design.md`

### 过关标准

- feature dump 正确
- risk label 定义明确
- split 不泄漏

### 风险提示

- 如果 risk label 只是另一个 difficulty label，这个项目会失焦

---

## P7：模型训练与策略实现

### 目标

实现从最简单 baseline 到完整方法的全链条训练。

### 7.1 训练顺序

必须按以下顺序来，不要跳：

1. 固定预算 baseline
2. difficulty baseline
3. value-only router
4. value + group-robust training
5. value + risk head
6. full policy with conservative fallback

### 7.2 Baseline 定义

至少要训练 / 实现这些 baseline：

1. `Always-B0`
2. `Always-B1`
3. `Always-B2`
4. `Difficulty Router`
5. `Value Router`
6. `Value Router + Group Robust`
7. `Value Router + Risk Head + Fallback`

### 7.3 Value Head 训练

要尝试两种目标：

1. 直接回归 `u_B0, u_B1, u_B2`
2. 回归 `delta_01, delta_12`

看哪种在 policy regret 上更稳。

### 7.4 Group-Robust 训练

可尝试两类实现：

1. group DRO
2. worst-group reweighting

不要一开始就做太复杂的 domain generalization 模型。

### 7.5 Risk Head 训练

风险头初版保持简单：

- 输入与 value head 共用特征
- 输出标量 risk
- BCE loss

必要时再试：

- shared trunk + two heads
- separate MLP

### 7.6 Conservative Fallback 策略

至少比较三种推理策略：

1. pure argmax utility
2. thresholded argmax
3. risk-aware fallback

### 输出物

- 所有 baseline 的训练日志
- router checkpoint
- `research/training_report.md`

### 过关标准

- 在验证集上完整跑通所有 baseline
- 结果表能自动生成

### 风险提示

- 不要把过多精力放在调 router 容量上
- 这篇文章的核心不是“谁的 MLP 更大”

---

## P8：主实验评测

### 目标

用最小但有力的实验，证明主 claims。

### 8.1 主结果分三组

#### A. In-distribution

看：

- accuracy-cost tradeoff
- average regret

#### B. OOD / Shift

看：

- prompt shift
- domain shift
- model shift

#### C. Reliability

看：

- budget calibration
- catastrophic under-thinking
- worst-group regret

### 8.2 必做指标

1. `Accuracy`
2. `Normalized cost`
3. `Policy regret`
4. `Worst-group regret`
5. `Budget calibration ECE`
6. `Catastrophic under-thinking rate`
7. `Over-allocation rate`
8. `Router overhead`

### 8.3 必做表格

1. **主结果表**
   - ID / OOD 各 baseline 对比

2. **Shift breakdown 表**
   - prompt / domain / model shift 分开报告

3. **Ablation 表**
   - no group
   - no risk
   - difficulty target
   - hidden-only vs hidden+cheap features

### 8.4 必做图

1. `Accuracy vs Cost` 曲线
2. `OOD Pareto Frontier`
3. `Regret distribution histogram`
4. `Budget calibration curve`
5. `Worst-group comparison`

### 8.5 统计稳定性

至少做：

- 3 个随机种子
- 关键结果的 mean ± std

如果算力有限，至少对主结果表和主图做多 seed。

### 输出物

- `results/main_results.csv`
- `results/ood_results.csv`
- `figures/*.pdf`
- `tables/*.tex`

### 过关标准

- 主 claim 至少有 2 个被强支持
- OOD 下确实看到了 value-only baseline 的退化

### 风险提示

- 如果 OOD 下所有方法都一起崩，说明 environment 设计或特征设计可能有问题

---

## P9：分析、消融与失败案例

### 目标

把“结果有效”升级成“为什么有效、何时失效、边界在哪”。

### 9.1 必做消融

1. 去掉 group-robust loss
2. 去掉 risk head
3. 只预测 oracle budget，不预测 utility
4. 只用 hidden states
5. hidden states + entropy features
6. 不同 risk label 定义

### 9.2 必做误差分析

把错误分成：

1. **False Cheap**
   - 应该升级预算但没升级

2. **False Expensive**
   - 不需要高预算却升级了

3. **Shift-induced policy flip**
   - 训练时稳定，测试时预算翻转

4. **Parser / annotation noise**
   - 不是模型问题，而是标签质量问题

### 9.3 必做可解释性分析

至少做一个轻量分析：

- 哪些 cheap uncertainty features 与 risk 最相关
- 哪些层的 hidden features 对预算效用最有用

不要在这里陷入大规模 mechanistic interpretability。

### 9.4 必做边界分析

明确回答：

- 哪类 shift 最难
- 哪类题最容易出现 catastrophic under-thinking
- risk-aware fallback 的代价是什么

### 输出物

- `research/error_taxonomy.md`
- `research/ablation_summary.md`
- `research/failure_cases.md`

### 过关标准

- 能给出 8-12 个高质量案例
- 每类失败都能有解释而不是只截图

### 风险提示

- 分析部分不要沦为“再多画几张图”
- 所有分析都要服务于主叙事

---

## P10：论文写作与图表生成

### 目标

把实验结果组织成一个顶会可读的故事，而不是实验日志堆砌。

### 10.1 论文故事线固定

建议论文按下面顺序组织：

1. **问题**
   - adaptive reasoning policy 在 shift 下并不可靠

2. **观察**
   - in-distribution 下看起来优秀的预算策略，在 shift 下会有明显 regret

3. **方法**
   - shift-aware value-of-compute + risk-aware fallback

4. **结果**
   - 降低 OOD regret，而不仅是降低 token

5. **分析**
   - 哪些 shift 最危险，risk head 在哪里起作用

### 10.2 论文章节拆分

#### 引言

必须回答：

- 现有 adaptive reasoning 方法缺什么
- 为什么这个问题重要
- 你的方法的单一句子贡献是什么

#### Related Work

分 4 小节：

1. test-time scaling
2. adaptive reasoning / CoT trigger
3. hidden-state confidence / difficulty estimation
4. distribution shift / robust decision policies

#### Method

要写清楚：

- environment
- utility
- regret
- value head
- risk head
- fallback rule

#### Experiments

按 claim 组织，不按 benchmark 堆积。

#### Analysis

放：

- calibration
- error taxonomy
- ablation

### 10.3 必做图表映射

建议主文图表如下：

1. Figure 1：Problem illustration
2. Figure 2：Method overview
3. Figure 3：ID/OOD Pareto curves
4. Figure 4：Budget calibration / regret under shift
5. Table 1：Main results
6. Table 2：Ablations
7. Table 3：Shift breakdown

### 10.4 写作前必须先完成的材料

- 结果表最终版
- 图表最终版
- 误差分析精选案例
- related work notes

### 输出物

- `paper_outline.md`
- `paper_draft_v1.md` 或 LaTeX 版本
- 图表与表格最终文件

### 过关标准

- 论文主线可以在 1 页内讲清楚
- 每个主图主表都对应一个 claim

### 风险提示

- 不要让引言仍然以“节省算力”作为主问题
- 主问题必须是“shift 下预算判断是否可靠”

---

## P11：自动 Review、修稿与投稿准备

### 目标

在论文写完后，用自动 review 流程把弱点尽量提前暴露出来。

### 11.1 Review 顺序

建议至少做 3 轮 review：

1. **Method review**
   - 方法是否清楚
   - 是否仍然像 difficulty paper

2. **Experiment review**
   - 是否真的支持主 claim
   - 是否缺关键 baseline

3. **Writing review**
   - 叙事是否集中
   - 是否有歧义或过度宣称

### 11.2 必须检查的问题

1. 是否过度 claim 了 novelty
2. 是否把结果解释成 token efficiency paper
3. 是否真的证明了 shift-aware 的必要性
4. 是否有 baseline unfairness
5. 是否有 parser / label noise 没交代

### 11.3 投稿准备清单

1. 主文长度控制
2. 附录补充：
   - parser 细节
   - prompt 模板
   - hyperparameters
   - extra shift splits
3. 代码整理
4. README
5. 结果复现实验脚本

### 输出物

- rebuttal-style 自检文档
- 投稿版 PDF
- artifact checklist

### 过关标准

- reviewer-style 问题至少被内部回答一遍
- 主要缺陷要么修掉，要么在论文里诚实交代

### 风险提示

- 最后阶段最常见错误是改文风，不改证据
- 如果证据链不够，必须回到实验，不要只修措辞

---

## 最关键的三个止损点

整个项目中，有 3 个地方必须设置止损检查。

### 止损点 1：Pilot 后

如果在小规模 pilot 上看不到：

- `B0/B1/B2` 存在明显 utility 差异
- prefill features 对 utility 完全无信息

则应立即缩小任务范围或重定义 budget。

### 止损点 2：Value Router 后

如果 value-based router 连 in-distribution 都不能超过 difficulty baseline：

- 说明任务定义可能不成立
- 或 utility 设计不合理

不要继续堆 risk head。

### 止损点 3：OOD 评测后

如果 OOD 下 value-only baseline 根本没有明显退化：

- 说明“shift-aware”问题设定不够强
- 需要重新设计 environment shift

否则整篇论文的问题动机会变弱。

---

## 推荐时间线

如果按单人推进，建议按 6 周节奏执行：

### 第 1 周

- 完成 P0-P2
- 文献、问题定义、目标函数冻结

### 第 2 周

- 完成 P3-P4
- 工程跑通、dataset 和 environment 固定

### 第 3 周

- 完成 P5 的 pilot
- 小规模生成预算标注

### 第 4 周

- 完成 P6-P7
- 跑通 difficulty / value / full policy

### 第 5 周

- 完成 P8-P9
- 主实验、消融、失败分析

### 第 6 周

- 完成 P10-P11
- 写作、review、修稿

---

## 最终交付清单

项目结束时，至少应有以下内容：

### 研究文件

- 问题锚点
- 文献矩阵
- 理论目标与公式说明
- 数据计划
- 实验计划
- 错误分析与失败案例

### 实验文件

- configs
- 预算标注数据
- 特征文件
- 训练日志
- 主结果表
- 图表

### 论文文件

- paper draft
- bibliography
- appendix
- artifact README

---

## 一句话执行建议

如果你真的要做这篇文章，最重要的不是“先把所有实验都跑了”，而是严格按下面顺序推进：

> **先锁问题，再锁 environment，再锁 utility，再做 pilot，再扩实验，再写论文。**

一旦顺序反了，这个项目会很容易退化成一个普通的“adaptive reasoning 小技巧”工程，而不是一篇有明确问题意识和创新边界的论文。
