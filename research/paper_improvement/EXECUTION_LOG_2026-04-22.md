# 执行日志 2026-04-22

> 规范：见 `PAPER_IMPROVEMENT_PLAN_v2.md` 第 5 节
> 每次命令执行 / 每次对 `eco_thinker/` 或 `research/` 的写入均追加条目

---

## 0. 会话上下文

- 前置文档：`PAPER_IMPROVEMENT_PLAN_v2.md`（2026-04-22 生成）
- 本轮目标：完成 v2 计划中"今天"段的 4 项任务
  - 任务 A：E2-C（parser-based accuracy rebuild）
  - 任务 B：任务 3.2（log_prob 散点分析）
  - 任务 C：CHANGES.md Round 8
  - 任务 D：INNOVATION_ANALYSIS.md 加 O5/O6/O7
- Python 环境：`/e/anaconda3/python.exe`（Python 3.13.5）
- 工作目录：`E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep`

---

## 条目列表

---

## [2026-04-22 阶段 A 步骤 1] 环境探索 / parser 能力验证

### 目的

确认 `eco_thinker/parsers/numeric.py::extract_final_numeric` 能用于 E2-C 的 loose
accuracy rebuild；确认原 `remote_runs` jsonl 的字段 schema。

### 命令

```bash
/e/anaconda3/python.exe -c "import json; ..."  # 字段探索
/e/anaconda3/python.exe -c "from eco_thinker.parsers.numeric import extract_final_numeric; ..."
```

### 产物

- 无新文件；仅验证 parser 在 4 条样本上的行为。

### 结果摘要

- 原 `parsed_prediction` 字段由 `extract_final_answer_key` 生成（对 b0 常回落为扁平化整句，会造成过严的 exact match）。
- `extract_final_numeric` 能正确从 `raw_prediction` 中提取：
  - b1 rec0: `18` ✓（matches target）
  - b1 rec4: `3`  ✓（原 parsed_prediction 是 `3human:inaclassroom,there`）
  - b0 rec0: `16`（被截断前出现的数字；非 target 18）
  - b0 rec12: `None`（合理）

---

## [2026-04-22 阶段 A 步骤 2] 新建 rebuild_labels_loose 脚本

### 目的

产出 E2-C 所需的 "exact vs loose accuracy" 比对数据。

### 修改

- 新增文件：`research/local_validation/2026-04-22_parsed_rebuild/rebuild_labels_loose.py`
- 脚本定位：**一次性分析**，放在 `research/local_validation/` 下，不进入 `eco_thinker/scripts`。
- 产物预计：
  - 每 env 2 个输出（`{env}.loose.records.jsonl`、`{env}.loose.summary.json`）
  - 汇总 `compare_taxonomy.json`、`compare_taxonomy.md`

### 运行

```bash
/e/anaconda3/python.exe research/local_validation/2026-04-22_parsed_rebuild/rebuild_labels_loose.py
```

### 结果摘要（exact vs loose 核心对比）

| Env | α(b0) exact | α(b0) loose | α(b1) exact | α(b1) loose | Δu exact | Δu loose | label exact | label loose |
|-----|------|------|------|------|------|------|------|------|
| S2 | 0.000 | 0.000 | 0.047 | **0.570** | -0.049 | **+0.474** | b0_fallback | target_b1_capture |
| T4 | 0.008 | 0.016 | 0.117 | **0.215** | +0.014 | **+0.104** | target_mixed | target_b1_capture |
| T6 | 0.055 | 0.078 | 0.070 | 0.086 | -0.055 | -0.063 | b0_fallback | b0_fallback |
| T7 | 0.000 | 0.000 | 0.070 | 0.082 | -0.024 | -0.013 | b0_fallback | target_mixed |
| T8 | 0.004 | 0.023 | 0.023 | 0.035 | -0.057 | -0.065 | b0_fallback | b0_fallback |

**Universal condition (Δα ≤ λΔc → b0_fallback) 在 loose 下仍 5/5 正确**。

### 4-target holdout mixture penalty（exact vs loose）

| Mode | best unified | mixture penalty | p | δc_min | lower bound | tightness |
|---|---|---:|---:|---:|---:|---:|
| exact | always_b0 | +0.0035 | 0.250 | +0.0140 | +0.0035 | **1.000x** |
| loose | always_b0 | +0.0260 | 0.250 | +0.1038 | +0.0260 | **1.000x** |

**`cor:mixture_penalty_lower_bound` 在 exact 和 loose 两种 accuracy 定义下同时精确成立**
（O6 进一步强化）。

### 结论（事实型）

1. T4 在 loose accuracy 下恢复 b1-capture 强度（Δu=+0.104），接近原论文 +0.118。
2. T8 在任何 accuracy 定义下都是 b0_fallback — 原 v1 的 "T8 第二 b1-capture" 假设确定失败，与 accuracy 无关。
3. S2 在 loose 下从 control_b0_source 翻转为 b1_capture — 如后续沿用 S2 作 source，需重新审视 source 角色的定义前提。
4. Universal condition 5/5 一致（exact 和 loose 下都成立）。
5. Mixture penalty tightness = 1.000x 在两种 accuracy 定义下同时成立，这是独立的双重验证。

---

## [2026-04-22 阶段 B] Task 3.2 — log_prob 散点分析

### 目的

为 v2 计划 Proposition（Log-Prob Proxy Failure in Floor Regime）收集定量证据。

### 修改

- 新增文件：`research/local_validation/2026-04-22_log_prob_analysis/analyze_log_prob_vs_delta_u.py`
- 产物：
  - `per_env_summary.json`
  - `per_example_scatter.jsonl`
  - `scatter_report.md`

### 运行

```bash
/e/anaconda3/python.exe research/local_validation/2026-04-22_log_prob_analysis/analyze_log_prob_vs_delta_u.py
```

### 结果摘要

**Per-env（每 env 各 n=256 examples）**：

| Env | mean ΔLP | mean Δu | Pearson r(ΔLP,Δu) | sign-align | %ΔLP>0 | %Δu>0 |
|---|---:|---:|---:|---:|---:|---:|
| S2 | +0.029 | -0.049 | **+0.193** | 0.387 | 0.660 | 0.047 |
| T4 | +0.080 | +0.014 | **−0.184** | 0.215 | 0.840 | 0.109 |
| T6 | +0.134 | -0.055 | **−0.328** | 0.027 | 0.766 | 0.016 |
| T7 | +0.012 | -0.024 | **+0.051** | 0.422 | 0.609 | 0.070 |
| T8 | +0.164 | -0.057 | **−0.178** | 0.031 | 0.824 | 0.020 |

**lp_proxy 政策（若 ΔLP>0 选 b1 否则 b0）相对 best_unified(always_b0) 的 utility gain**：

| Env | gain vs best_unified |
|---|---:|
| S2 | **−0.0165** |
| T4 | **−0.0123** |
| T6 | **−0.0581** |
| T7 | **−0.0068** |
| T8 | **−0.0563** |

### 关键洞察（O2+O5 定量证据）

1. **方向性误校准**：5/5 环境下 mean ΔLP 为正（模型对 b1 更自信），但 mean Δu 在 4/5 环境下为负。→ **log_prob 系统性地 over-confident on b1**。
2. **Anti-correlation for b0_fallback**：T6 和 T8 的 Pearson r 为负（-0.33 / -0.18），说明 log_prob **反向**于 utility。
3. **lp_proxy strict loss 5/5**：每个环境 lp_proxy 都严格劣于 always_b0。
4. 这定量支撑 v2 计划中的命题草案："Log-Prob Proxy Failure in Floor Regime"。

### 产物清单

- `per_env_summary.json`：每 env 的汇总统计
- `per_example_scatter.jsonl`：768 条 per-example (ΔLP, Δu) 散点坐标（5 env × 256 example，仅保留 b0/b1 配对样本）
- `scatter_report.md`：human-readable 报告（含 ASCII 分箱散点）

---

## [2026-04-22 阶段 C] 文档更新 — CHANGES.md Round 8

### 目的

按 v2 计划 trace 规则，把 2026-04-21 实验结果 + 2026-04-22 本地分析固化进
`CHANGES.md`，以便审稿人在阅读论文时能从 changelog 反查证据。

### 修改（Edit）

- 文件：`CHANGES.md`
- 位置：Round 7 之后追加 Round 8 全章节（约 190 行新内容）
- 顶部 "改动总览" 表：6 项创新 → 9 项（新增 O7/O8/O9）
- 顶部 "待验证实验计划" 表：E1 标为 "Round 8 已覆盖"，E2 标为 "证伪"，新增 E2-B/E2-C 行

### 不动论文

本次修改仅触及 `CHANGES.md`，未触及 `paper/`。

---

## [2026-04-22 阶段 D] 文档更新 — INNOVATION_ANALYSIS.md

### 修改（Edit）

- 文件：`INNOVATION_ANALYSIS.md`
- 修改位置：
  - 文件头部注明 Round 8 更新日期（2026-04-22）
  - 备注 1 双机制章节：23/23 → 28/28，追加 Round 8 新 5 环境分类表
  - 新增"推论 cor:mixture_penalty_lower_bound 紧性的双重精确验证（Round 8 O8）"子节
  - 第三章 "实验观察创新"：追加 O7 / O8 / O9 三个完整子节
  - 第五章 "已验证 vs 待验证矩阵"：追加 O7/O8/O9 行；Prop 3/1 更新状态；O2 从"零实验"改为"failure mode 已定量化"
  - 第七章 "创新点强度综合评级"：10 项；命题 1 升为 ⭐⭐⭐⭐⭐，O7 新增 ⭐⭐⭐⭐
  - 第八章 "下一步行动"：E1 标记为已被 task 3.2 覆盖；E2 重定位；新增 Round 8 论文修改建议

### 不动论文

本次修改仅触及 `INNOVATION_ANALYSIS.md`，未触及 `paper/`。

---

## [2026-04-22 阶段 E] 文档更新 — research/EXPERIMENT_TRACKER.md

### 修改（Edit）

- 文件：`research/EXPERIMENT_TRACKER.md`
- 新增行：R084（远端主批跑）、R085（E2-C 本地 rebuild）、R086（task 3.2 log_prob 分析）
- 对应 Milestone：新增 `M7 = paper-improvement phase-2/3 post-hoc analysis`

---

## 闭环自查（按 v2 计划附录 A 六条逐项核对）

| 项 | v2 要求 | 本日状态 |
|---|---|---|
| 1 | 读取最新实验记录 | ✓ 读取 `补充记录_2026-04-21_PAPER_IMPROVEMENT_PLAN实验结果.md` 及 phase23_analysis JSON |
| 2 | 不动论文 | ✓ 未 Edit 任何 `paper/` 文件 |
| 3 | 写出计划文档 | ✓ `PAPER_IMPROVEMENT_PLAN_v2.md`（前一session）+ 本 execution log |
| 4 | 命令自动执行但记录 | ✓ 本文件记录全部命令 |
| 5 | 代码与文档修改记录 | ✓ CHANGES.md Round 8、INNOVATION_ANALYSIS.md、EXPERIMENT_TRACKER.md R084-R086 |
| 6 | 不断完善创新点 | ✓ O1-O6 → O1-O9（新增 O7/O8/O9，Round 8 强化 O3/O4/Prop 1）|

## 产出产品清单（2026-04-22 完整）

### 新建文件
- `research/local_validation/2026-04-22_parsed_rebuild/rebuild_labels_loose.py`（分析脚本）
- `research/local_validation/2026-04-22_parsed_rebuild/{S2,T4,T6,T7,T8}.loose.records.jsonl`
- `research/local_validation/2026-04-22_parsed_rebuild/{S2,T4,T6,T7,T8}.loose.summary.json`
- `research/local_validation/2026-04-22_parsed_rebuild/compare_taxonomy.json`
- `research/local_validation/2026-04-22_parsed_rebuild/compare_taxonomy.md`
- `research/local_validation/2026-04-22_log_prob_analysis/analyze_log_prob_vs_delta_u.py`
- `research/local_validation/2026-04-22_log_prob_analysis/per_env_summary.json`
- `research/local_validation/2026-04-22_log_prob_analysis/per_example_scatter.jsonl`
- `research/local_validation/2026-04-22_log_prob_analysis/scatter_report.md`
- `research/paper_improvement/EXECUTION_LOG_2026-04-22.md`（本文件）

### 修改文件
- `CHANGES.md`（追加 Round 8 + 更新顶部总览表）
- `INNOVATION_ANALYSIS.md`（6 处修改，覆盖 O7/O8/O9 新增与 28/28 更新）
- `research/EXPERIMENT_TRACKER.md`（追加 R084/R085/R086）

### 未动文件（刻意）
- `paper/` 下任何 `.tex` / `.bib`
- `eco_thinker/` 下任何生产代码（E2-C/task 3.2 的脚本放在 `research/local_validation/`，不污染 prod）

---

## [2026-04-21 阶段 F] E2-B 远端候选实验准备与起跑

### 说明

- 本节延续截图中 `2026-04-22 Round 8` 的下一步分支：`E2-B`。
- 系统当前实际执行日期为 `2026-04-21`，因此启动时间按 `2026-04-21` 记录。
- 继续遵守“**不修改论文**”约束；本阶段只增加远端实验脚本、执行日志和结果产物。

### 目的

在远端 GPU 上启动第一个 `E2-B` 候选：

- 候选环境标签：`T9`
- 候选模型：`Qwen/Qwen2.5-0.5B-Instruct`
- 任务：`eco_gsm8k_direct`
- 评估口径：远端仍保存原始 `run_smoke` JSONL，本地自动做 `exact labels + parser-based loose accuracy`，用以判断是否出现第二个 `b1-capture`。

### 修改

- 新增工具：`tools/run_e2b_remote_probe.py`
  - 功能：同步代码、远端 screen 起跑、轮询、下载 JSONL/日志、本地 `build_labels`、loose-accuracy 分析、可选自动关机。
  - 不修改 `eco_thinker/` 生产逻辑；只作为远端实验 orchestration 工具。

### 启动命令

```bash
python tools/run_e2b_remote_probe.py \
  --host connect.cqa1.seetacloud.com \
  --port 35435 \
  --user root \
  --environment-label T9 \
  --task eco_gsm8k_direct \
  --model Qwen/Qwen2.5-0.5B-Instruct \
  --remote-code-dir /root/autodl-tmp/Auto-claude-code-research-in-sleep \
  --remote-python /root/miniconda3/bin/python \
  --hf-cache-dir /root/autodl-tmp/hf_cache \
  --dataset-cache-dir /root/autodl-tmp/dataset_cache \
  --limit 256 \
  --poll-seconds 20 \
  --name-suffix l256e2b \
  --shutdown-after
```

### 预期产物

- 本地运行目录：
  - `research/paper_improvement/2026-04-21_e2b_t9_qwen25_05b_instruct_vote_l256e2b/`
- 目录内关键文件：
  - `command_log.txt`
  - `probe_status.json`
  - `remote_pilot_t9_qwen25_05b_instruct_vote_l256e2b.log`
  - `remote_pilot_t9_qwen25_05b_instruct_vote_l256e2b.jsonl`
  - `remote_pilot_t9_qwen25_05b_instruct_vote_l256e2b.labels.jsonl`
  - `loose_analysis/t9.loose.summary.json`
  - `loose_analysis/t9.candidate_report.md`

### 结果摘要（启动时）

- 远端预检：`NVIDIA GeForce RTX 4090` 空闲（`1 MiB / 24564 MiB`）。
- SSH 与 paramiko key-based 连接均已验证可用。
- 结果尚未生成；本节先记录 launch 和产物路径，完成后以 `probe_status.json` / `t9.candidate_report.md` 为准。

### 结果摘要（完成后）

- 完成时间：`2026-04-21 19:04:20` 前后（本地 watcher 确认 `phase=done`）。
- 远端状态：结果已下载，本地后处理已完成，并已执行自动关机；`shutdown_confirmed = true`。
- 结果目录：
  - `research/paper_improvement/2026-04-21_e2b_t9_qwen25_05b_instruct_vote_l256e2b/`
- 关键结果文件：
  - `remote_pilot_t9_qwen25_05b_instruct_vote_l256e2b.jsonl`
  - `remote_pilot_t9_qwen25_05b_instruct_vote_l256e2b.labels.jsonl`
  - `loose_analysis/t9.loose.summary.json`
  - `loose_analysis/t9.candidate_report.md`
  - `command_log.txt`
  - `probe_status.json`

### T9 核心数字

| Budget | α exact | α loose | utility exact | utility loose | mean cost |
|---|---:|---:|---:|---:|---:|
| b0 | 0.0000 | 0.0000 | -0.1126 | -0.1126 | 112.5820 |
| b1 | 0.0312 | 0.0508 | -0.1773 | -0.1578 | 208.5820 |
| b2 | 0.0312 | 0.0938 | -0.5613 | -0.4988 | 592.5820 |

| Metric | Exact | Loose |
|---|---:|---:|
| Δα(b1-b0) | +0.0312 | +0.0508 |
| Δu(b1-b0) | -0.0647 | -0.0452 |
| λΔc | +0.0960 | +0.0960 |

### 结论

1. `T9` 在 `exact` 和 `loose` 两种口径下都不是第二个 `b1-capture`，而是 `b0_fallback`。
2. `Δα_loose = 0.0508 < λΔc = 0.0960`，因此备注 1 的通用条件继续正确预测 `b0_fallback`。
3. `oracle_budget_rate` 以 `b0` 为主：`b0 = 0.9375`，`b1 = 0.03125`，`b2 = 0.03125`，说明该候选整体仍是保守 `b0` 环境。
4. `E2-B` 的首个候选（`Qwen/Qwen2.5-0.5B-Instruct`）未能提供第二个 `b1-capture` 证据；当前更稳的论文叙事仍应围绕 `two-regime taxonomy` 和 `operating-regime clarification`。

---

## [2026-04-21 阶段 G] 生成 Paper Improvement 实验总表

### 目的

把 `R084-R087` 统一汇总成一份可直接阅读的总表文档，便于后续论文写作、汇报和审稿问答时快速引用。

### 修改（Edit）

- 新增文件：`research/补充记录_2026-04-21_PAPER_IMPROVEMENT实验总表.md`

### 内容范围

- `R084`：`S2 -> T4+T6+T7+T8` exact 结果、`T8` 筛查、4-target exact mixture penalty
- `R085`：exact vs loose taxonomy rebuild 与双重 tightness
- `R086`：log_prob proxy failure 的 per-env 数值
- `R087`：`T9 / Qwen2.5-0.5B-Instruct` 候选实验结果与自动关机状态

### 结果摘要

1. 文档已把 `2026-04-21` 远端实验、`2026-04-22` 本地后处理和后续 `T9` 候选实验串成一份统一总表。
2. 总表最终固定的实验结论是：`T8/T9` 均不是第二个 `b1-capture`；`T4` 仅在 loose 口径下恢复强正增益；`log_prob` 在当前 low-accuracy regime 上系统性失败；mixture penalty tightness 在 exact/loose 下双重精确成立。
3. 本步骤只新增结果汇总文档，不修改论文。
