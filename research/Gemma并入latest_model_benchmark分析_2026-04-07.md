# Gemma 并入 latest-model benchmark 分析

日期：2026-04-07

## 1. 本轮完成了什么

- 恢复了远端已完成但本地后处理中断的 Gemma broad benchmark：
  - [2026-04-03_205446_extended_bench](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-03_205446_extended_bench)
- 将其与已完成的 `Qwen3-8B + Phi-4-mini` latest-model bundle 合并：
  - [2026-04-07_latest_models_plus_gemma](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-07_latest_models_plus_gemma)
- 重建 merged broad benchmark 主表：
  - [extended_main_table.md](e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables/extended_main_table.md)

## 2. 当前 merged 设置

- 模型：
  - `Qwen3-8B`
  - `Phi-4-mini`
  - `Gemma-3-4B`
- 数据集：
  - `GSM8K`
  - `MATH-500`
  - `StrategyQA`
  - `CommonsenseQA`
  - `BBH-4`
- 总 case 数：
  - `15` 个 `dataset × model` case

## 3. 宏平均结果

宏平均按 `15` 个 case 直接平均。

| Method | Macro Utility | Macro Regret |
| --- | ---: | ---: |
| Direct | -0.1182 | 0.2582 |
| Short-CoT | -0.0058 | 0.1458 |
| High-Compute | -0.2932 | 0.4332 |
| Difficulty Router | -0.1033 | 0.2433 |
| Confidence / Early-stop | -0.0770 | 0.2170 |
| Unified Value Transfer | -0.1043 | 0.2443 |
| Ours: Tiny Calibration | -0.0035 | 0.1477 |

直接解读：

- `Tiny Calibration` 仍然是宏平均 utility 最好的方法。
- 但它不再是宏平均 regret 最好的方法，`Short-CoT` 略好。
- 因此 broad benchmark 不能写成 “ours is the overall winner”。

## 4. Case-level 胜场统计

按每个 case 里 `(utility, -regret)` 选最优：

| Method | Wins |
| --- | ---: |
| Direct | 5 |
| Short-CoT | 4 |
| Ours: Tiny Calibration | 3 |
| Difficulty Router | 1 |
| High-Compute | 1 |
| Unified Value Transfer | 1 |

直接解读：

- 没有任何方法形成压倒性统治。
- `Direct / Short-CoT / Tiny Calibration` 都各自赢下一部分 case。
- 这正好支持结构性叙事，而不是统一赢家叙事。

## 5. Gemma 自身的 pattern

Gemma-3-4B 上最优方法按数据集分裂明显：

- `GSM8K`：`Difficulty Router` 最优
- `MATH-500`：`Direct` 最优
- `StrategyQA`：`Short-CoT` 最优
- `CommonsenseQA`：`Direct` 最优
- `BBH-4`：`Unified Value Transfer` 最优

这说明：

- Gemma 并没有简单复现 `Qwen3` 或 `Phi-4-mini` 的同一赢家格局。
- model family 的变化会直接改变最优 compute policy。
- 这进一步支持：
  - `source-target structure matters`
  - 不存在一个统一 target-agnostic policy 在所有环境上都最优

## 6. 对论文主叙事的影响

Gemma 加入后，主叙事应固定为：

1. `source-target structure matters`
2. broad benchmark 上不存在统一赢家
3. `Tiny Calibration` 的价值在于：
   - 它能保持很强的 macro utility
   - 它明显优于多类 target-agnostic transfer baseline
   - 但不应被写成“在所有维度都总体最优”

更安全的论文口径是：

> Across modern open model families, the best compute policy flips across datasets and backbones. This rules out a unified-winner story and instead supports a structure-aware view of test-time compute. Tiny target-side calibration remains competitive on macro utility, but its value lies in robustness under heterogeneous transfer rather than universal dominance.

## 7. 当前最合理的下一步

- 用这份 merged table 更新论文正文和附录
- 不再把 broad benchmark 写成 `Ours` 总体最强
- 把 `Gemma` 作为新的 supporting evidence：
  - model family 改变时，赢家也会改变
  - 进一步证明 unified target-agnostic transfer 不稳
