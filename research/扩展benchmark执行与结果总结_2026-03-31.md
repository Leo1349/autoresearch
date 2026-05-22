# 扩展 Benchmark 执行与结果总结（2026-03-31）

## 1. 目标

本轮工作的目标是把 [扩展baseline_数据集_模型与主表方案_2026-03-31.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/扩展baseline_数据集_模型与主表方案_2026-03-31.md) 里提出的扩展方案真正落地，重点完成 4 件事：

1. 补齐 paper-facing 的外部可比 baseline family。
2. 将数据集从 `GSM8K + MATH-500` 扩展到更广的文本推理覆盖面。
3. 将模型从原先偏 `Qwen` 的主线，扩展到多个可复现模型家族。
4. 生成一份真正可放进论文主文/附录的 `Dataset × Method × Model` 大表。

## 2. 本轮实际完成的扩展

### 2.1 外部可比 baseline family

本轮正式保留的主文方法族为：

- `Direct` = `always_b0`
- `Short-CoT` = `always_b1`
- `High-Compute` = `always_b2`
- `Difficulty Router` = `difficulty_router_b0_b1_b2`
- `Unified Value Transfer` = `delta_support_guard_b0_b1`
- `Ours: Tiny Calibration` = `pool2={always_b0, always_b1}` 上的 few-shot target calibration

附录方法族仍然保留：

- `Prompt Rule`
- `Delta Ridge`
- `Delta Threshold`
- `Source-Aware Two-Stage`
- `Value Ridge`
- `Value+Risk Fallback`

### 2.2 数据集扩展

本轮 broad benchmark 主表覆盖 5 个数据集：

- `gsm8k`
- `math500`
- `strategyqa`
- `commonsenseqa`
- `bbh4`

其中 `bbh4` 由 4 个 BBH 子任务聚合而成：

- `boolean_expressions`
- `object_counting`
- `logical_deduction_three_objects`
- `web_of_lies`

正式 benchmark 中，每个数据集都构造了：

- `direct`
- `short`
- `structured`

三种 prompt/budget 环境，随后再统一走：

- labels 构建
- source-target router evaluation
- target calibration
- main table construction

### 2.3 模型扩展

本轮主表最终成功纳入 3 个可复现实验家族：

- `Qwen/Qwen2.5-7B-Instruct`
- `mistralai/Mistral-7B-Instruct-v0.3`
- `microsoft/Phi-3.5-mini-instruct`

另外两条计划中的模型链路也做了真实尝试，但未纳入主表：

- `google/gemma-2-9b-it`
  - 失败原因：Hugging Face gated access / mirror 403
- `meta-llama/Meta-Llama-3.1-8B-Instruct`
  - 失败原因：Hugging Face gated access / mirror 403

因此，主文 broad benchmark 现在应表述为：

> 使用 3 个可稳定复现、可开放访问的模型家族做外部扩展验证；对 gated family 的尝试结果保留为复现性边界说明，而不作为主结论必要前提。

## 3. 产物

### 3.1 关键代码

- [eco_thinker/scripts/run_budget_suite.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_budget_suite.py)
- [eco_thinker/scripts/build_extended_main_table.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/build_extended_main_table.py)
- [tools/run_remote_benchmark_suite.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/tools/run_remote_benchmark_suite.py)
- [eco_thinker/policies/stub.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/stub.py)

### 3.2 关键结果目录

- `Qwen + Mistral` broad suite:
  - [2026-03-31_120728_extended_bench](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_120728_extended_bench)
- `Phi` broad suite:
  - [2026-03-31_142026_extended_bench](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_142026_extended_bench)
- 最终合并 manifest 与主表：
  - [2026-03-31_extended_bench_final](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_extended_bench_final)

### 3.3 最终主表与附录表

- 主表：
  - [extended_main_table.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_extended_bench_final/tables/extended_main_table.md)
  - [extended_main_table.csv](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_extended_bench_final/tables/extended_main_table.csv)
- 附录表：
  - [extended_appendix_table.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_extended_bench_final/tables/extended_appendix_table.md)
  - [extended_appendix_table.csv](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_extended_bench_final/tables/extended_appendix_table.csv)

## 4. 本轮最重要的结果

### 4.1 结构性异质性不仅存在于原主协议，在 broad benchmark 上也继续存在

从最终主表看，三种现象已经很清楚：

- 数学类 target（`gsm8k`, `math500`）仍然整体偏保守侧。
  - `Qwen` 上 `Direct / Unified Value Transfer` 最强。
  - `Mistral` 上 `Direct / Unified Value Transfer` 与 `Short-CoT` 接近，但仍没有出现统一高预算优势。
  - `Phi` 上 `gsm8k` 和 `math500` 都明显是 `b0` 主导。

- 常识问答类 target（`strategyqa`, `commonsenseqa`）在不同模型上会落向不同预算侧。
  - `Mistral` 与 `Phi` 在 `strategyqa` 上稳定偏 `b1`。
  - `Phi` 在 `commonsenseqa` 上也偏 `b1`。
  - `Qwen` 在 `commonsenseqa` 上仍更接近保守低预算。

- `bbh4` 是明显的 mixed target。
  - 三个模型都没有出现统一高预算最优。
  - `Short-CoT` 往往优于 `Direct`，但 `Tiny Calibration` 可以进一步在部分模型上收回损失。

### 4.2 “统一 transfer” 仍然不是主文应讲的最优故事

从 broad benchmark 主表看，`Unified Value Transfer` 并没有在这 5 个数据集 × 3 个模型上形成稳健统治。

反而更稳定的现象是：

- 在偏保守的 target 上，`Direct` 或 `Unified Value Transfer` 等价于保守 fallback。
- 在偏 `b1` 的 target 上，`Short-CoT` 往往更强。
- `Tiny Calibration` 的价值在于：它不假设所有 target 都服从同一个 unified transfer policy，而是允许用极小 target-side calibration 来决定该偏 `b0` 还是 `b1`。

这与主线论文结论一致：

> 真正重要的不是再造一个更强的统一 router，而是承认 `source-target structure` 和 `target heterogeneity` 会改变最优预算行为。

### 4.3 broad benchmark 的宏观平均结论

按三模型跨数据集宏平均看：

- `mistral_7b`
  - 最优主方法：`Ours: Tiny Calibration`
  - 次优：`Short-CoT`
- `phi35_mini`
  - 最优主方法：`Ours: Tiny Calibration`
  - 次优：`Short-CoT`
- `qwen25_7b`
  - 最优主方法：`Direct` / `Unified Value Transfer`
  - `Ours: Tiny Calibration` 非常接近，但不构成明显优势

这说明 broad benchmark 的主结论不是“我们永远最好”，而是：

- 在异质 target 更强、预算偏好分裂更明显的模型家族上，`Tiny Calibration` 的收益更明显。
- 在原本就偏保守的一侧，`Tiny Calibration` 至少不会系统性崩掉，但优势会变小甚至消失。

## 5. 本轮修掉的 paper-facing 风险

为了让这批 broad benchmark 结果能真正进入论文，而不只是内部 exploratory log，本轮还修了两类关键风险。

### 5.1 远端完成判据

此前 `run_remote_benchmark_suite.py` 主要依赖日志中的 `"suite complete"` 文本判断是否完成。本轮改成：

- 额外下载远端 `suite_summary.json`
- 只有 `completed_jobs == total_jobs` 时才算真正完成

这样可以避免仅凭日志尾部文本误判。

### 5.2 主表重建安全性

此前 `build_extended_main_table.py` 在 merged manifest 情况下，若出现重复 `dataset × model`，会有静默覆盖风险。本轮改成：

- 一旦遇到重复 `dataset × model` case，直接报错
- `pool2` calibration 还增加了 coverage 一致性检查

因此，当前最终主表是去重、同 held-out split、同评估口径下生成的。

## 6. 结论

到本轮为止，[扩展baseline_数据集_模型与主表方案_2026-03-31.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/扩展baseline_数据集_模型与主表方案_2026-03-31.md) 中的核心任务已经完成：

- 外部可比 baseline family 已补齐
- 新数据集已接入并完成 broad benchmark
- 新模型家族已扩到 3 个可复现家族
- 主表与附录表均已生成

因此，后续论文中可以把 broad benchmark 明确定位为：

> 对主结论的外部扩展验证，而不是新的 leaderboard。

最稳妥的论文表述应该是：

- `shift-robust test-time compute`
- `source-target structure matters`
- `tiny calibration beats target-agnostic transfer`

而不是：

- “统一 router 在所有 benchmark 和所有模型上全面取胜”

## 7. 2026-03-31 晚间补充更新：Confidence / Early-stop 与最新模型探测

- 本轮已补上外部可比 baseline family：`Confidence / Early-stop`。
- 新结果包：
  - [2026-03-31_192345_extended_bench_confrefresh](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_192345_extended_bench_confrefresh)
- 更新后的 broad benchmark 宏观平均为：
  - `Direct`: `-0.136 / 0.198`
  - `Short-CoT`: `-0.050 / 0.113`
  - `High-Compute`: `-0.403 / 0.465`
  - `Difficulty Router`: `-0.124 / 0.187`
  - `Confidence / Early-stop`: `-0.065 / 0.127`
  - `Unified Value Transfer`: `-0.136 / 0.198`
  - `Ours: Tiny Calibration`: `-0.028 / 0.092`
- 这说明 `Confidence / Early-stop` 明显强于 `Difficulty Router` 与 `Unified Value Transfer`，但仍弱于 `Tiny Calibration`，因此不会把论文主叙事改回“统一 transfer 全面赢”。
- 最新模型扩展已经真实尝试过：
  - `Qwen/Qwen3-8B`
  - `microsoft/Phi-4-mini-instruct`
  - `ibm-granite/granite-3.3-8b-instruct`
  - `google/gemma-3-4b-it`
- 当前未形成正式最新模型 broad benchmark 的原因已经定位清楚：
  - 远端 Hugging Face 大权重下载链路不稳定
  - `Gemma` 还需要 authenticated access / `HF_TOKEN`
- 这部分详细过程见：
  - [补充记录_2026-03-31_confidence_baseline与最新模型探测.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/补充记录_2026-03-31_confidence_baseline与最新模型探测.md)
