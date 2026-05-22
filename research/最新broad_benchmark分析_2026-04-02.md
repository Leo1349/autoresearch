# 最新 broad benchmark 分析 2026-04-02

## 结果来源

- 结果包：
  - [benchmark_manifest.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-02_163308_extended_bench/benchmark_manifest.json)
  - [extended_main_table.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-02_163308_extended_bench/tables/extended_main_table.md)
  - [extended_appendix_table.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-02_163308_extended_bench/tables/extended_appendix_table.md)
- 模型：
  - `Qwen3-8B`
  - `Phi-4-mini`
- 数据集：
  - `GSM8K`
  - `MATH-500`
  - `StrategyQA`
  - `CommonsenseQA`
  - `BBH-4`

## 核心判断

这轮最新模型 broad benchmark **继续支持**当前论文的主叙事，但支持方式比旧版本更细：

- 强支持：
  - `source-target structure matters`
  - `tiny calibration beats target-agnostic transfer`
- 不再支持的强表述：
  - `tiny calibration universally beats every strong baseline`
  - `one adaptive method dominates every dataset-model case`

换句话说，**新结果没有推翻主线，但迫使论文把 broad benchmark 的叙事收得更精确。**

## 宏观结果

按 `5 datasets × 2 models = 10 cases` 做简单宏观平均：

| Method | Mean Utility | Mean Regret |
| --- | ---: | ---: |
| Direct | -0.112 | 0.293 |
| Short-CoT | 0.020 | 0.161 |
| High-Compute | -0.234 | 0.415 |
| Difficulty Router | -0.122 | 0.303 |
| Confidence / Early-stop | -0.093 | 0.274 |
| Unified Value Transfer | -0.112 | 0.293 |
| Ours: Tiny Calibration | 0.021 | 0.166 |

结论：
- `Ours` 的宏观 utility 最高：`0.021`
- `Short-CoT` 的宏观 regret 最低：`0.161`
- 二者几乎并列，差别很小
- 但二者都明显强于：
  - `Unified Value Transfer`
  - `Direct`
  - `Difficulty Router`
  - `Confidence / Early-stop`
  - `High-Compute`

因此，这轮 broad benchmark 最稳妥的结论不是“`Ours` 全面赢”，而是：

> `Ours` 与最强固定预算基线 `Short-CoT` 在宏观上基本同档，但 `Ours` 更稳定地优于 target-agnostic transfer family。

## 分模型结论

### Qwen3-8B

Qwen3-8B 上，`Ours` 是明确的正结果。

宏观平均：
- `Ours`: `0.085 / 0.150`
- `Short-CoT`: `0.076 / 0.151`
- `Unified Value Transfer`: `-0.097 / 0.323`
- `Confidence / Early-stop`: `-0.069 / 0.295`

结论：
- `Ours` 在 Qwen3 上是最强的整体方法
- 相对 `Unified Value Transfer`，`Ours` 提升：
  - utility `+0.182`
  - regret reduction `+0.173`
- 相对 `Short-CoT`，优势很小，但方向是正的：
  - utility `+0.009`
  - regret reduction `+0.0004`

按 dataset 看，Qwen3 上 `Ours` 在以下 case 强支持主叙事：
- `GSM8K`
- `StrategyQA`
- `BBH-4`

削弱项：
- `MATH-500` 上仍然是 `Direct` 最好
- `CommonsenseQA` 上仍然是 `Short-CoT` 更好

因此 Qwen3 的结论是：

> 当 source-target 结构允许时，tiny calibration 不仅能打赢 target-agnostic transfer，还能成为最强整体方法；但它仍然不是跨任务的统一赢家。

### Phi-4-mini

Phi-4-mini 上，结果更保守。

宏观平均：
- `Short-CoT`: `-0.035 / 0.170`
- `Ours`: `-0.043 / 0.182`
- `Unified Value Transfer`: `-0.127 / 0.262`
- `Confidence / Early-stop`: `-0.117 / 0.252`

结论：
- `Ours` **没有**成为 Phi-4 上的最强整体方法
- 但它依然明显优于 target-agnostic transfer：
  - vs `Unified Value Transfer`: utility `+0.084`, regret reduction `+0.080`
  - vs `Confidence / Early-stop`: utility `+0.074`, regret reduction `+0.071`

按 dataset 看：
- `GSM8K`: `Short-CoT` 略优，`Ours` 基本同档
- `MATH-500`: `Direct` 最好
- `StrategyQA`: `High-Compute / Short-CoT / Confidence` 更强，`Ours` 明显落后
- `CommonsenseQA`: `Direct` 最好
- `BBH-4`: `Short-CoT` 最好

因此 Phi-4 的结论是：

> tiny calibration 仍然能稳定打赢 target-agnostic transfer，但这并不保证它能打赢最强 fixed-budget baseline。

## 对主叙事的影响

### 继续成立的部分

1. **`source-target structure matters` 继续成立。**
   赢家随着 dataset-model case 变化，这本身就在说明结构决定预算偏好。

2. **`tiny calibration beats target-agnostic transfer` 继续成立。**
   在 Qwen3 和 Phi-4 两个 family 上，`Ours` 都明显优于：
   - `Unified Value Transfer`
   - `Difficulty Router`
   - `Confidence / Early-stop`

3. **“更高 compute 不等于更好”继续成立。**
   `High-Compute` 在这轮最新 broad benchmark 里仍然整体最差一档。

### 需要收窄的部分

1. 不能再说：
   - `Ours is the strongest broad-benchmark method overall`
   除非明确补一句：
   - only in mean utility, and only by a negligible margin over `Short-CoT`

2. 不能再说：
   - `tiny calibration consistently outperforms the strongest fixed policy`
   这在 Phi-4 上不成立。

3. broad benchmark 段落必须明确区分：
   - beating **target-agnostic transfer**
   - beating the **best fixed-budget baseline**

## 论文里推荐的写法

### 推荐主句

> The refreshed broad benchmark continues to support the paper's main structural claim: the winner changes across dataset-model cases, and tiny calibration is most useful as a remedy to target-agnostic transfer rather than as a universal replacement for every strong fixed-budget baseline.

### 推荐结论句

> On Qwen3-8B, tiny calibration becomes the best overall method by both utility and regret; on Phi-4-mini, it remains clearly better than target-agnostic transfer but no longer beats the strongest fixed-budget baseline. This is consistent with the paper's central claim that compute control is governed by source-target structure rather than by one universally superior controller.

## 最后判断

这轮最新模型 broad benchmark 对论文的意义是：

- **不是削弱主叙事**
- 而是让主叙事变得更可信、更克制

最准确的收口应该是：

> 最新模型结果进一步说明，`tiny calibration` 的真正优势在于**修复 target-agnostic transfer**，而不是在任何模型、任何数据集上都无条件成为最强策略。
