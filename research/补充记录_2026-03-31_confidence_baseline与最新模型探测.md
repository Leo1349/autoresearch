# 补充记录：Confidence / Early-stop 基线与最新模型探测

- 时间：2026-03-31
- 目标：
  - 补上 `Confidence / Early-stop family` 这条外部可比 baseline
  - 将 broad benchmark 的模型覆盖尽量切到更接近 2025/2026 的开源模型
  - 保持所有命令、过程和结果可复盘

## 一、代码接线

- 新增基线实现：
  - [eco_thinker/policies/stub.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/stub.py)
  - 新类：`ConfidenceEarlyStopRouter`
- 导出更新：
  - [eco_thinker/policies/__init__.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/__init__.py)
- source-target 协议接入：
  - [eco_thinker/scripts/run_source_target_router.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_source_target_router.py)
  - 新策略名：`confidence_early_stop_b0_b1_b2`
- broad benchmark 主表接入：
  - [eco_thinker/scripts/build_extended_main_table.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/build_extended_main_table.py)
  - 新主表行名：`Confidence / Early-stop`
- 远端 benchmark suite 模型注册更新：
  - [tools/run_remote_benchmark_suite.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/tools/run_remote_benchmark_suite.py)
  - 新增 alias：
    - `qwen3_8b`
    - `phi4_mini`
    - `granite33_8b`
    - `gemma3_4b`

## 二、本地最小自检

- 语法检查：
  - `python -m py_compile eco_thinker\policies\stub.py eco_thinker\policies\__init__.py eco_thinker\scripts\run_source_target_router.py eco_thinker\scripts\build_extended_main_table.py tools\run_remote_benchmark_suite.py`
  - 结果：通过
- 单 case 自检：
  - `gsm8k / qwen25_7b`
  - `strategyqa / qwen25_7b`
  - 结果：新基线已进入 source-target 输出，不是漏接线

## 三、最新模型远端探测

### 1. 可拿到 config / tokenizer 的模型

- `Qwen/Qwen3-8B`
- `microsoft/Phi-4-mini-instruct`
- `ibm-granite/granite-3.3-8b-instruct`

对应远端轻量探测结果：
- `AutoConfig.from_pretrained(...)` 成功
- `AutoTokenizer.from_pretrained(...)` 成功

### 2. 受限模型

- `google/gemma-3-4b-it`
  - 结果：失败
  - 原因：需要 authenticated access，且当前远端未配置可用凭据

### 3. 实际阻塞点

真正阻塞 broad benchmark 扩到最新模型的，不是 tokenizer/config，而是**大权重下载链路**：

- 远端在尝试下载 `Qwen3-8B` 较大文件时，出现：
  - `Connection reset by peer`
  - `Network is unreachable`
  - `Cannot send a request, as the client has been closed`
- 对 `Phi-4-mini-instruct` 和 `granite-3.3-8b-instruct` 做权重级 probe 时，同样出现：
  - `ConnectError('[Errno 101] Network is unreachable')`

结论：
- 当前远端**能访问小文件**（如 config/tokenizer）
- 当前远端**不能稳定拉取模型权重大文件**

## 四、远端数据集问题与修复

### 1. 首次远端 suite 失败原因

首次 `--bootstrap` 运行时，失败在：
- `StrategyQA`
- `CommonsenseQA`

原因：
- 这两个 dataset 的远端 HF cache 不完整
- 当前远端对 Hugging Face dataset 入口访问也不稳定

### 2. 采取的修复

- 本地补下载：
  - `python -m eco_thinker.scripts.prepare_datasets --datasets strategyqa commonsenseqa --cache-dir data\dataset_cache --manifest-path research\dataset_manifest_extended_tmp.json`
- 然后把本地新增 cache 目录同步到远端：
  - `tasksource___strategy-qa`
  - `tau___commonsense_qa`

### 3. 修复验证

远端重新验证：
- `load_dataset('tasksource/strategy-qa', cache_dir=...)` 成功
- `load_dataset('tau/commonsense_qa', cache_dir=...)` 成功

## 五、broad benchmark 本地重算

由于最新模型权重下载被远端网络阻塞，本轮先把**现有 15 个 broad benchmark case** 用新增基线全部重算。

新结果包目录：
- [2026-03-31_192345_extended_bench_confrefresh](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_192345_extended_bench_confrefresh)

核心文件：
- 新 manifest：
  - [benchmark_manifest.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_192345_extended_bench_confrefresh/benchmark_manifest.json)
- 新主表：
  - [extended_main_table.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_192345_extended_bench_confrefresh/tables/extended_main_table.md)
- 新附录表：
  - [extended_appendix_table.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-03-31_192345_extended_bench_confrefresh/tables/extended_appendix_table.md)

### 1. broad benchmark 宏观平均

- `Direct`: `-0.136 / 0.198`
- `Short-CoT`: `-0.050 / 0.113`
- `High-Compute`: `-0.403 / 0.465`
- `Difficulty Router`: `-0.124 / 0.187`
- `Confidence / Early-stop`: `-0.065 / 0.127`
- `Unified Value Transfer`: `-0.136 / 0.198`
- `Ours: Tiny Calibration`: `-0.028 / 0.092`

结论：
- 新增的 `Confidence / Early-stop` family 明显优于：
  - `Difficulty Router`
  - `Unified Value Transfer`
- 但仍然弱于：
  - `Ours: Tiny Calibration`
- 它没有把主叙事改回“统一 router 全面赢”，反而进一步支持：
  - `tiny calibration beats target-agnostic transfer`

### 2. family-level 观察

- `Qwen2.5-7B`：
  - 仍偏保守侧
  - `Direct / Confidence / Unified` 接近
- `Mistral-7B-v0.3`：
  - `Confidence / Early-stop` 比 `Difficulty Router / Unified` 更好
  - 但 `Tiny Calibration` 仍最强
- `Phi-3.5-mini`：
  - `Confidence / Early-stop` 已是正 utility
  - 但 `Tiny Calibration` 仍保持最优

## 六、论文接入

已更新：
- [paper/sections/4_results.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/4_results.tex)
- [paper/sections/A_appendix.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/A_appendix.tex)
- [paper/sections/5_conclusion.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/5_conclusion.tex)

更新内容：
- broad benchmark 主表新增 `Confidence / Early-stop`
- 宏观平均数字改为新的 `confrefresh` 结果
- 附录 full table 和 family-level macro table 同步更新
- `Gemma/Llama gated` 的旧说法已改成更准确的：
  - `Gemma` 需要 authenticated access
  - 新模型扩展整体还被远端大权重下载链路阻塞

## 七、如果要完成“最新模型 broad benchmark”还需要什么

目前你需要补的不是代码，而是**远端模型权重获取条件**。至少需要满足下面之一：

1. 让远端服务器能够稳定访问 Hugging Face 大文件下载
   - 当前问题是大权重下载时会 `Connection reset / Network is unreachable`

2. 或者你提前把模型权重上传到远端缓存目录
   - 例如上传到 `/root/autodl-tmp/hf_cache`

3. 如果要加 `Gemma-3-4B`
   - 你需要先在 Hugging Face 账号里接受模型使用条款
   - 然后在远端配置可用 `HF_TOKEN`

如果这些条件满足，下一轮就可以真正把 broad benchmark 扩展到：
- `Qwen3-8B`
- `Phi-4-mini-instruct`
- `Granite-3.3-8B-Instruct`
- 可选 `Gemma-3-4B`

## 八、当前收口判断

本轮已经完成：
- 缺失外部 baseline family 的补齐
- 主表 / 附录 / 论文的同步更新
- 对“为什么最新模型扩展没完成”的可复现定位

本轮未完全完成的唯一部分是：
- **最新模型 broad benchmark 正式结果**

而它的阻塞已经从“不知道为什么不行”变成了“明确是远端模型权重下载链路和认证条件问题”。
