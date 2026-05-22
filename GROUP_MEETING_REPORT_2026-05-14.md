# 组会汇报总结：Source-Target Structure Matters for Shift-Robust Test-Time Compute

> 日期：2026-05-14  
> 汇报对象：组会 / 论文进展汇报  
> 论文状态：主线和实验基本收口，当前重点是复现包、claim 边界和投稿前风险清理  
> 建议汇报时长：15-25 分钟  

---

## 0. 一句话讲清楚

这篇论文研究 **LLM 在测试时应该如何分配推理预算**。核心结论不是“训练一个更强的统一路由器就能解决问题”，而是：**在 prompt、domain、model 都发生异构迁移时，source 是否含有可迁移信号、target 属于哪种预算偏好结构，才决定 test-time compute 是否有效；一旦结构被识别，少量 target-side calibration 就能恢复大部分损失。**

更短的口头版：

> 自适应推理预算迁移失败，不主要是因为 router 不够强，而是因为 source-target 结构被忽略了；只要识别目标环境是 `b1-capture` 还是 `b0-fallback`，用 `k=8` 个目标样本就能做出有效修正。

---

## 1. 研究背景：为什么要做这个问题

现在大模型部署时经常有多个推理预算选项：

- `b0`：直接回答，成本最低。
- `b1`：短 CoT，中等成本。
- `b2`：更高成本推理或投票集成。

传统 adaptive test-time compute 的常见问题是：

> 给定一个输入，什么时候值得多花 token 做推理？

但这篇论文换了一个角度：

> 当训练/开发环境和部署环境发生 prompt、domain、model shift 时，一个统一的预算路由策略为什么会失败？这种失败有没有可诊断的结构？能否用很小的 target 代价修复？

这就把问题从“更强 router”转成了“shift-robust compute allocation”。

---

## 2. 论文主线：三幕故事

### 第一幕：Source 端并不都含有可迁移信号

论文区分两个 source：

| Source | 设置 | 关键现象 |
|---|---|---|
| `S1` | GSM8K direct prompt | `b1` oracle rate 只有 `q_S1=0.070`，几乎没有学习何时启用 `b1` 的信号。 |
| `S2` | GSM8K short-CoT prompt | `q_S2=0.434`，保留了更有用的 `b0/b1` 对比信号。 |

理论上，在两策略池 `{always_b0, always_b1}` 中，如果 source 里 oracle 选择 `b1` 的比例 `q_S < 0.5`，ERM 会退化到常数 `always_b0`。这解释了为什么 `S1-only` 很弱：它不是样本少，而是结构上缺少可迁移的预算选择信号。

### 第二幕：Target 端不是同质群体

目标环境被分成两类：

| Target 类型 | 含义 | 例子 |
|---|---|---|
| `b1-capture` | 从 `b0` 切到 `b1` 后净效用上升 | `T4`、`T11`、`T12` |
| `b0-fallback` | 额外推理带来的准确率增益抵不过成本 | `T1/T2/T5/T6/T7` 等 |

核心判断式是：

```text
Delta u(b1 - b0) = Delta accuracy - lambda * Delta cost
```

当 `Delta accuracy <= lambda * Delta cost` 时，目标就是 `b0-fallback`。

论文还提出 accuracy-ceiling bound：

```text
如果 alpha_e(b0) >= 1 - lambda * Delta c，则 target 必然是 b0-fallback
```

在本文设置中阈值约为 `alpha* ~= 0.904`。直觉是：如果模型直接回答已经很准，短 CoT 最多只能带来很小准确率增益，但成本一定上升，所以不值得。

### 第三幕：异构 target 会带来 mixture penalty，小校准可以修复

如果 target 集合里同时存在 `b1-capture` 和 `b0-fallback`，一个统一策略就会付出结构性代价。论文称之为 **mixture penalty**：

```text
mixture penalty = target-wise oracle split - best unified policy
```

主实验中：

| Protocol | Mixture penalty |
|---|---:|
| Holdout `S2 -> T4+T6+T7` | utility/regret gap `0.026 / 0.026`，95% CI `[0.012, 0.040]`，`p < 0.001` |
| Mixed `S1+S2 -> T1+T2+T4+T5+T6` | utility/regret gap 约 `0.023 / 0.023` |

论文进一步证明，在两策略池里 mixture penalty 有精确表达：

```text
Delta_mix = q * mean(delta_D)
```

其中 `q` 是被统一策略牺牲的 target 比例，`delta_D` 是这些 target 上两策略的效用差。这个表达在 36 个数据点上验证，最大残差小于 `2e-17`，所以它不是经验拟合，而是代数恒等式。

---

## 3. 方法：SASC，小而有意的 target-side calibration

方法名：**Structure-Aware Sequential Calibration, SASC**。

它非常克制，只在两个固定策略里选：

```text
pool = {always_b0, always_b1}
```

给新 target 少量 labeled calibration examples，计算两个策略在这些样本上的平均 utility，选择更好的策略。序列版本会在证据足够时停止：

```text
达到 k_min=8 后，如果平均 margin 足够大，或者统计置信度足够高，就停止。
```

它不是要成为最强通用 router，而是要验证一个更核心的假设：

> 如果 source-target 结构才是关键，那么少量 target 证据应该比复杂但 target-agnostic 的 zero-shot transfer 更可靠。

关键结果：

| Protocol | Baseline | SASC k=8 | 收益 |
|---|---:|---:|---:|
| Holdout utility | best target-agnostic pool2 | `-0.061` | `+0.036` |
| Holdout regret | best target-agnostic pool2 | `0.110` | `-0.019` |
| Mixed utility | best target-agnostic pool2 | `-0.063` | `+0.016` |
| Mixed regret | best target-agnostic pool2 | `0.092` | 下降约 `0.005` |

为什么 `k=8` 不是拍脑袋：

| 检验方式 | k=8 检出功率 | 达到 90% power 所需样本 |
|---|---:|---:|
| 本文 margin-threshold stopping rule | `72.7%` |
| 标准 one-sided z-test | `20.2%` | 约 `129` |

结论：本文的 stopping rule 是为小样本 target calibration 设计的，而不是照搬传统显著性检验。

---

## 4. 实验设置

### 主实验环境

主实验有 8 个核心环境，每个环境 256 个样本：

| 环境 | 类型 | 数据/模型/shift | 角色 |
|---|---|---|---|
| `S1` | Source | GSM8K direct | 信号坍塌 source |
| `S2` | Source | GSM8K short-CoT | 有效 source |
| `T1` | Target | GSM8K structured-CoT prompt shift | `b0-fallback` |
| `T2` | Target | MATH-500 domain shift | `b0-fallback` |
| `T4` | Target | Qwen2.5-3B GSM8K direct | `b1-capture` |
| `T5` | Target | Qwen2.5-7B structured-CoT | `b0-fallback` |
| `T6` | Target | Mistral-7B direct | `b0-fallback` |
| `T7` | Target | Mistral-7B structured-CoT | `b0-fallback` |

两个主协议：

| Protocol | Train source | Eval target |
|---|---|---|
| Holdout | `S2` | `T4+T6+T7` |
| Mixed | `S1+S2` | `T1+T2+T4+T5+T6` |

### Broad benchmark

外部验证覆盖：

- 数据集：GSM8K、MATH-500、StrategyQA、CommonsenseQA、BBH-4。
- 模型：Qwen3-8B、Phi-4-mini、Gemma-3-4B。
- 共 15 个 dataset-model case，每个 case 是较轻量的 32-example target split。

注意：broad benchmark 是外部方向性验证，不替代主协议。

---

## 5. 最重要的结果

### 5.1 主表结果

| Protocol | Method | Utility | Regret |
|---|---|---:|---:|
| Holdout | Best unified | `-0.079` | `0.128` |
| Holdout | BEST-Route-BO1 | `-0.151` | `0.183` |
| Holdout | Oracle split | `-0.054` | `0.103` |
| Holdout | SASC k=8 | `-0.061` | `0.110` |
| Mixed | Best unified | `-0.076` | `0.104` |
| Mixed | BEST-Route-BO1 | `-0.140` | `0.158` |
| Mixed | Oracle split | `-0.054` | `0.082` |
| Mixed | SASC k=8 | `-0.063` | `0.092` |

讲解重点：

- `Oracle split` 代表如果每个 target 能单独选策略，可以达到的结构上界。
- `Best unified` 代表一个 target-agnostic 统一策略。
- `SASC` 只用很小的 target calibration，却接近 oracle split。
- `BEST-Route-BO1` 是预算轴上的保守适配，不是完整 BEST-Route 原文复现；结果显示仅换更强 target-agnostic router 仍不能消除 target heterogeneity。

### 5.2 T12 是当前最重要的新增主证据

根据 `research/FINAL_CLAIM_SET_2026-05-06.md`，当前主 evidence boundary 应这样讲：

| Run | 用途 | 结论边界 |
|---|---|---|
| R099 | 主论文证据 | Qwen3-8B on StrategyQA at `n=256` 是第三个独立构造的 `b1-capture` 环境。 |
| R104 | 当前代码复现证据 | 证明当前 remote stack、raw generation、label building 和 tiny calibration 路径仍能复现 StrategyQA `b1-capture`，但不替换 R099。 |
| R106 | 附录边界 baseline | answer-confidence Lewis-Lim 风格 gate 有提升，但因为 closed-option confidence coverage 稀疏，大多 fallback；只能 appendix-only。 |

R099/T12 关键数字：

| Metric | Always-B0 | Always-B1 | Delta |
|---|---:|---:|---:|
| Utility | `-0.086` | `0.224` | `+0.310` |
| Accuracy | `0.020` | `0.426` | `+0.406` |
| Tiny calibration k=8 | - | utility `0.224`, std `0.006` | 基本匹配 Always-B1 |

口头解释：

> T4 是模型能力差异导致的 `b1-capture`，T11 是 Phi-4-mini/BBH-4 的 task-type 轴，T12 是 Qwen3-8B/StrategyQA 的新模型族加新任务轴。三者一起说明 `b1-capture` 不是单个异常点。

### 5.3 Two-regime taxonomy 达到 28/28 分类

论文把 `b0-fallback` 分成两种机制：

| Regime | 机制 | 例子 |
|---|---|---|
| Accuracy-ceiling | `b0` 已经很准，`b1` 没有足够提升空间 | 主实验里的强模型 high-accuracy targets |
| Accuracy-floor | `b0` 很差，但 `b1` 也没真正解决任务，准确率增益仍小于成本 | broad benchmark 中部分 MATH-500 / CommonsenseQA |

最终分类表现：

| 证据集 | 环境数 | 结论 |
|---|---:|---|
| 主实验 | 8 | 分类正确 |
| Broad benchmark | 15 | 分类正确 |
| Low-accuracy robustness holdout | 5 | exact/loose 两种 scoring 下都稳定 |
| 合计 | 28 | `28/28` correct classifications |

### 5.4 Label-free proxy 是结构化负结果

论文没有声称已经解决 label-free deployment。相反，它证明常见 generation-statistic proxy 会结构性失败。

最典型的是 log-prob proxy：

| 环境 | `Delta logprob` | `Delta u` | 现象 |
|---|---:|---:|---|
| 5/5 low-accuracy envs | 全部 `>0` | 4/5 `<0` | log-prob 系统性偏向更高预算 |

原因：

> `b1` 的 CoT 生成更“确定”，mean token log-prob 更高，但这不等于答案更正确。proxy 捕捉到的是生成熵差，不是 utility 差。

所以这部分应当讲成：

> 这是一个 structured negative result，而不是一个可部署的 label-free 方法。

---

## 6. 论文贡献总结

| 编号 | 贡献 | 组会讲法 |
|---|---|---|
| C1 | Source composition | 不是所有 source 都能训练 router；`q_S` 低会导致 source signal collapse。 |
| C2 | Target taxonomy | target 分成 `b1-capture` 和 `b0-fallback`，预算偏好不是同质的。 |
| C3 | Mixture penalty | 异构 target 下统一策略必然付出结构性代价，并且两策略池里有精确表达。 |
| C4 | Target screening | accuracy-ceiling bound 给出可事前筛查的 `b0-fallback` 条件。 |
| C5 | SASC | `k=8` target calibration 就能恢复大部分 target-agnostic transfer 损失。 |
| C6 | Proxy failure | 常见 label-free proxy 失败不是噪声，而是有可解释的结构性偏差。 |
| C7 | Broad validation | 5 数据集、3 模型族验证结构诊断；没有 universal winner。 |

---

## 7. 组会建议 PPT 结构

### 15 分钟版本

1. **标题页**：Shift-Robust Test-Time Compute。
2. **背景问题**：LLM 推理预算不是越多越好，部署时要决定什么时候用 CoT。
3. **核心挑战**：source-target shift 下，一个统一 router 会失效。
4. **Source diagnosis**：`S1` signal collapse vs `S2` 有效信号。
5. **Target taxonomy**：`b1-capture` vs `b0-fallback`。
6. **Mixture penalty**：统一策略为什么有结构损失。
7. **SASC 方法**：`k=8` target calibration。
8. **主结果表**：Holdout/Mixed + BEST-Route-BO1 + SASC。
9. **T12/R099 新证据**：Qwen3-8B StrategyQA 强 `b1-capture`。
10. **Broad benchmark**：28/28 taxonomy + 没有 universal winner。
11. **Proxy negative result**：log-prob/answer disagreement 为什么不够。
12. **不足和下一步**：复现包、claim 边界、label-free gap。

### 25 分钟版本可额外加

- Mixture penalty exact formula 的推导页。
- `k=8` stopping-rule power analysis。
- T4/T11/T12 三个 `b1-capture` 轴的对比页。
- R106 Lewis-Lim-style confidence gate 的 appendix-only 边界页。

---

## 8. 汇报时要强调的边界

这些边界很重要，避免把论文讲成过强 claim：

1. **不要说 SASC 是所有任务上的最强 router。**  
   正确说法：SASC 是一个最小 target-side calibration remedy，用来证明结构识别后少量 target evidence 很有效。

2. **不要说 BEST-Route 被完整复现并击败。**  
   正确说法：本文实现的是 `BEST-Route-BO1`，是预算轴、BO1、基于现有 aggregate budget labels 的保守适配，不是原文 full model-and-best-of-n reproduction。

3. **不要说 label-free calibration 已解决。**  
   正确说法：proxy ablations 是 structured negative results，指出 log-prob 和 disagreement 这类生成统计量为什么结构性失败。

4. **不要把 R104 当成主证据替换 R099。**  
   正确说法：R099 是 T12 paper-grade 主证据；R104 只是当前代码路径的复现检查。

5. **R106 只放附录或答疑。**  
   正确说法：answer-confidence Lewis-Lim-style gate 在 Round14 上改善旧 proxy，但 fallback rate `62/64 = 0.969`，不是完整原文复现，不进主表。

---

## 9. 当前不足和风险

### 科学问题层面

- 主协议仍是受控三预算菜单 `{b0,b1,b2}`，还不是任意 test-time compute 连续分配。
- Broad benchmark 每 case 只有 32 target examples，适合作方向性验证，不适合作精确 leaderboard。
- Label-free deployment 还没有解决，当前更像是把失败机制讲清楚。
- BEST-Route、Lewis-Lim、DiffAdapt 等外部方法的 full reproduction 仍有限。

### 工程和复现层面

- `tools/`、`templates/` 当前缺失，但 README 仍引用它们。
- `third_party/lm-eval` 缺失，`check_stack` 会失败。
- 当前没有 pytest 测试目录。
- 代码环境注册和论文附录里 T4 模型定义需要再次统一。
- 历史实验命令记录里出现过明文密码参数，投稿/共享前必须脱敏和轮换凭据。

---

## 10. 可能被问到的问题

### Q1：为什么不用更强 router，而用这么简单的 SASC？

因为论文核心不是提出一个最大化 leaderboard 的 router，而是证明 target heterogeneity 会让 target-agnostic transfer 付出结构性代价。SASC 故意使用最小两策略池，说明只要识别目标结构，少量 target evidence 就足以修复很大一部分损失。

### Q2：`k=8` 会不会太小，不可靠？

论文做了 stopping-rule power analysis。对 canonical `b1-capture` target，margin-threshold rule 在 `k=8` 时约有 `72.7%` detection power，而标准 z-test 只有 `20.2%`，要达到 90% power 大约需要 129 个样本。本文强调的是面向小样本 calibration 的停止规则，而不是传统显著性检验。

### Q3：如果 broad benchmark 上 Short-CoT regret 更低，为什么还说 SASC 有价值？

Broad benchmark 的结论不是 SASC 绝对赢，而是没有 universal winner。Tiny calibration 的 macro utility 最好，但 Short-CoT macro regret 略低；这反而支持论文主张：异构 deployment 不应该用单一 leaderboard 总结，结构诊断更重要。

### Q4：T4 是不是单个异常点？

不是。最终 claim set 把 T12 作为主证据：Qwen3-8B on StrategyQA `n=256`，Always-B1 比 Always-B0 提升 `Delta u=+0.310`、`Delta accuracy=+0.406`。再加上 T11 Phi-4-mini/BBH-4 和 T4 Qwen2.5-3B/GSM8K，`b1-capture` 已经覆盖三个独立构造轴。

### Q5：为什么 log-prob proxy 失败？

因为 log-prob 更多反映生成分布的熵，而不是答案正确性。短 CoT 的生成常常更稳定、更高置信，所以 mean token log-prob 更高；但如果两个预算都答错，或者 `b1` 没有带来足够 accuracy gain，它仍然会错误偏向更高预算。

### Q6：这篇论文最终能 claim 到什么强度？

稳妥 claim 是：

> Shift-robust test-time compute 由 source-target structure 支配；异构 target 会让统一策略产生可量化 mixture penalty；少量 target-side calibration 可以显著缓解；常见 label-free generation proxy 存在结构性失败模式。

不建议 claim：

> 我们提出了一个在所有任务上超过所有 adaptive compute 方法的通用 router。

---

## 11. 汇报结尾建议

可以用下面这段结束：

> 这篇工作的主要价值不是把路由器做复杂，而是把 adaptive test-time compute 的迁移失败拆成了可诊断的结构问题：source 端有没有预算选择信号，target 端是 `b1-capture` 还是 `b0-fallback`。在这个视角下，统一策略失败不是偶然，而是有 mixture penalty；而修复也不一定需要大模型或复杂 router，`k=8` 的 target-side calibration 已经足以恢复很多损失。后续最重要的是把复现包清理好，并继续寻找不会被生成熵偏差误导的 label-free target signal。

---

## 12. 参考文件

- `paper/main.tex`
- `paper/sections/0_abstract.tex`
- `paper/sections/1_introduction.tex`
- `paper/sections/3_problem_setup.tex`
- `paper/sections/4_results.tex`
- `paper/sections/5_conclusion.tex`
- `research/FINAL_CLAIM_SET_2026-05-06.md`
- `GROUP_MEETING_SUMMARY_2026-04-27.md`
- `PAPER_OVERVIEW_2026-04-23.md`
- `research/PROJECT_AUDIT_2026-05-14.md`

