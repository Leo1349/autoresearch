# 最新 Broad Benchmark 结果分析（2026-04-02）

## 结果来源

- 结果包目录：[2026-04-02_163308_extended_bench](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-02_163308_extended_bench)
- 主表：[extended_main_table.md](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-02_163308_extended_bench/tables/extended_main_table.md)
- manifest：[benchmark_manifest.json](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-02_163308_extended_bench/benchmark_manifest.json)

本轮最新 broad benchmark 使用：
- 模型：`Qwen3-8B`、`Phi-4-mini`
- 数据集：`GSM8K`、`MATH-500`、`StrategyQA`、`CommonsenseQA`、`BBH-4`
- 指标：`Utility / Regret / Fallback-Safe / Capture-Rate`

## 宏观结论

新结果**继续支持主叙事**，但要求把口径改得更克制。

仍然成立的部分：
- `source-target structure matters`
- 不存在“一个 target-agnostic policy 在所有数据集和模型上都赢”的现象
- `High-Compute` 继续经常提升 raw capability，但在 `utility/regret` 上明显吃亏
- `Tiny Calibration` 仍然显著优于多类 target-agnostic transfer family

必须改口的部分：
- 不能再写成 “Tiny Calibration 在 broad benchmark 上宏观全面领先”
- 不能再写成 “Tiny Calibration delivers the strongest macro-average utility/regret overall”
- 新结果里，`Short-CoT` 已经成为一个真正强的外部 baseline

## 宏观平均

跨全部 `10` 个 dataset-model case 的宏观平均：

| Method | Utility | Regret |
| --- | ---: | ---: |
| Direct | -0.112 | 0.293 |
| Short-CoT | 0.021 | 0.161 |
| High-Compute | -0.234 | 0.415 |
| Difficulty Router | -0.122 | 0.303 |
| Confidence / Early-stop | -0.093 | 0.274 |
| Unified Value Transfer | -0.112 | 0.293 |
| Ours: Tiny Calibration | 0.021 | 0.166 |

解释：
- `Tiny Calibration` 与 `Short-CoT` 在宏观 `utility` 上**基本打平**
- `Short-CoT` 的宏观 `regret` 略低于 `Tiny Calibration`
- 但 `Tiny Calibration` 依然明显优于：
  - `Direct`
  - `Difficulty Router`
  - `Confidence / Early-stop`
  - `Unified Value Transfer`
  - `High-Compute`

因此新的安全口径应是：

> 最新 broad benchmark 不再支持“Tiny Calibration 宏观全面领先”，但继续支持“无统一赢家、结构决定预算行为、Tiny Calibration 仍然优于 target-agnostic transfer family”。

## 分模型结果

### Qwen3-8B

| Method | Utility | Regret |
| --- | ---: | ---: |
| Direct | -0.097 | 0.323 |
| Short-CoT | 0.076 | 0.151 |
| High-Compute | -0.215 | 0.441 |
| Difficulty Router | -0.097 | 0.323 |
| Confidence / Early-stop | -0.069 | 0.295 |
| Unified Value Transfer | -0.097 | 0.323 |
| Ours: Tiny Calibration | 0.085 | 0.150 |

解释：
- 在 `Qwen3-8B` 上，`Tiny Calibration` 仍然是最接近旧主叙事的结果
- 它在宏观 `utility` 上略高于 `Short-CoT`
- 宏观 `regret` 与 `Short-CoT` 基本持平

### Phi-4-mini

| Method | Utility | Regret |
| --- | ---: | ---: |
| Direct | -0.127 | 0.262 |
| Short-CoT | -0.035 | 0.170 |
| High-Compute | -0.254 | 0.390 |
| Difficulty Router | -0.148 | 0.283 |
| Confidence / Early-stop | -0.117 | 0.252 |
| Unified Value Transfer | -0.127 | 0.262 |
| Ours: Tiny Calibration | -0.043 | 0.182 |

解释：
- 在 `Phi-4-mini` 上，`Short-CoT` 是更强的整体 baseline
- `Tiny Calibration` 仍然有竞争力，但不再是 aggregate winner
- 这恰好说明预算偏好随模型家族变化，不适合追求一个“无条件统一赢家”

## 分 case 胜者

按 `utility` 看每个 dataset-model case 的最佳方法：

- `Qwen3-8B`
  - `GSM8K`: `Tiny Calibration`
  - `MATH-500`: `Direct / Difficulty / Confidence / Unified` 并列
  - `StrategyQA`: `Tiny Calibration`
  - `CommonsenseQA`: `Short-CoT`
  - `BBH-4`: `Tiny Calibration`

- `Phi-4-mini`
  - `GSM8K`: `Short-CoT`
  - `MATH-500`: `Direct / Difficulty / Unified` 并列
  - `StrategyQA`: `High-Compute`
  - `CommonsenseQA`: `Direct / Difficulty / Unified` 并列
  - `BBH-4`: `Short-CoT`

这说明：
- winner 会随 `dataset × model family` 变化
- 最新 broad benchmark 更强地支持“结构决定最优预算”这一叙事
- 它不支持“一个统一 policy 在所有情形下都占优”

## 论文应该如何改口

### 应继续保留的说法

- `source-target structure matters`
- `target-agnostic transfer remains brittle`
- `more compute is not uniformly helpful`
- `tiny calibration beats target-agnostic transfer`

### 应删除或改写的说法

- `Tiny Calibration delivers the strongest macro-average utility/regret overall`
- `three open-access model families`
- 暗示 broad benchmark 证明了 `Tiny Calibration` 在所有最新模型上都更强的句子

### 新的建议口径

推荐正文使用下面这一版意思：

> On the newer broad-benchmark extension over Qwen3-8B and Phi-4-mini, tiny calibration remains highly competitive and clearly outperforms target-agnostic transfer families in aggregate utility, but it no longer dominates every baseline. Short-CoT is effectively tied on macro utility and slightly better on macro regret, and the winning method flips across dataset-model pairs. This strengthens the paper's structural conclusion rather than a universal leaderboard claim.

## 对主叙事的最终判断

新模型 broad benchmark **继续支持主叙事**，而且支持的是更成熟、更顶会化的版本：

- 不是 “ours universally wins”
- 而是 “the best compute policy depends on source-target structure”
- `Tiny Calibration` 的价值在于：
  - 它比 target-agnostic transfer 更稳
  - 它能在结构合适的 case 上抓住收益
  - 它不需要再被写成一个对所有模型都宏观第一的方法

所以这轮 broad benchmark 的正确作用是：
- **削弱 universal-winner 叙事**
- **强化结构性叙事**

