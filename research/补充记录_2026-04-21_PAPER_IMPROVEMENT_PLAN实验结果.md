# PAPER_IMPROVEMENT_PLAN 实验结果补充记录

日期：2026-04-21  
说明：本文档只记录本轮远端实验、后处理、归档与结果结论，不修改论文内容。

---

## 1. 本轮执行概况

本轮按 `PAPER_IMPROVEMENT_PLAN.md` 执行了两个部分：

- Phase 2：新增 `T8`（`Qwen/Qwen2.5-1.5B-Instruct`）验证“第二个 b1-capture 目标”假设。
- Phase 3：重跑 `S2/T4/T6/T7` 以记录 `log_prob`，并在新 holdout `S2 -> T4+T6+T7+T8` 上完成 `utility / log_prob / prompt_complexity` 三类代理校准分析。

远端主批跑与后处理完成时间：

| 时间 | 事件 |
| --- | --- |
| 2026-04-21 11:21:53 | `T8` 完成 |
| 2026-04-21 12:15:08 | `S2` 完成 |
| 2026-04-21 12:59:06 | `T4` 完成 |
| 2026-04-21 13:38:01 | `T6` 完成 |
| 2026-04-21 14:06:34 | `T7` 完成，主批跑输出 `ALL_DONE` |
| 2026-04-21 14:07:09 | 后处理输出 `POST_DONE` |

远端结果和代码已保存到本地，远端随后已执行关机并确认离线。

---

## 2. 本地保存位置

### 2.1 可直接阅读的同步结果

- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis`
- `research/paper_improvement/2026-04-21_remote_sync/paper_improvement_2026-04-21.log`
- `research/paper_improvement/2026-04-21_remote_sync/paper_improvement_post_2026-04-21.log`

### 2.2 完整远端归档

- `research/paper_improvement/2026-04-21_remote_preservation/paper_improvement_2026-04-21_artifacts.tar.gz`
- `research/paper_improvement/2026-04-21_remote_preservation/paper_improvement_2026-04-21_artifacts.tar.gz.sha256`
- `research/paper_improvement/2026-04-21_remote_preservation/watcher_command_log.txt`

### 2.3 完整归档的短路径解包

- `E:\pi0421`

---

## 3. 环境级结果（基于 2026-04-21 新标签汇总）

以下表格来自 `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/target_taxonomy/target_taxonomy_summary.json`，`pool2_margin = 0.02`。

| Env | 角色 | best budget | pool2 label | utility(b0) | utility(b1) | Δu(b1-b0) | acc(b0) | acc(b1) |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| S2 | source | b0 | control_b0_source | -0.1266 | -0.1757 | -0.0491 | 0.0000 | 0.0469 |
| T4 | target | b1 | target_mixed | -0.1048 | -0.0908 | +0.0140 | 0.0078 | 0.1172 |
| T6 | target | b0 | b0_fallback | -0.0639 | -0.1190 | -0.0551 | 0.0547 | 0.0703 |
| T7 | target | b0 | b0_fallback | -0.1626 | -0.1870 | -0.0244 | 0.0000 | 0.0703 |
| T8 | target | b0 | b0_fallback | -0.1075 | -0.1650 | -0.0575 | 0.0039 | 0.0234 |

直接结论：

- `T8` 没有成为第二个 `b1-capture`，而是明显的 `b0_fallback`。
- `T4` 仍然是唯一 `b1` 方向有正增益的目标，但增益只有 `+0.0140`，低于 `0.02` 分类阈值，因此本轮被归为 `target_mixed`，不再是“稳定 b1-capture”。
- 新 protocol 下的 target taxonomy 变为：`T4` 边界化，`T6/T7/T8` 全部保守回落到 `b0_fallback`。

---

## 4. T8 专项结果

`T8` 的专项筛查结果来自 `t8_screening_summary.json`：

| 指标 | 数值 |
| --- | ---: |
| `alpha(b0)` | 0.0039 |
| `alpha(b1)` | 0.0234 |
| `oracle b1 rate` | 0.0195 |
| `delta u (b1-b0)` | -0.0575 |
| `delta c (b1-b0)` | 77.0039 |
| `alpha*` | 0.9230 |
| `ceiling distance` | +0.9191 |
| `ceiling prediction` | `b1_candidate_below_ceiling` |
| `observed type` | `b0_fallback` |
| `sign_consistent_with_ceiling` | `false` |

本轮最关键的负结果是：

- `T8` 的 `alpha(b0)` 极低，远低于 `alpha*`，但观察到的 `delta u(b1-b0)` 仍然是负值。
- 因此这轮数据给出了一个明确反例：`below-ceiling` 不足以推出 `b1-capture`。

---

## 5. 新 holdout：`S2 -> T4+T6+T7+T8`

`source_target_holdout` 的汇总结果：

| 指标 | 数值 |
| --- | ---: |
| Best unified policy | `always_b0` |
| Best unified utility | -0.1097 |
| Oracle split utility | -0.1062 |
| Mixture penalty (utility) | 0.0035 |
| Best unified regret | 0.0788 |
| Oracle split regret | 0.0753 |
| Mixture penalty (regret) | 0.0035 |
| `p_b1_capture` | 0.250 |
| lower bound | 0.0035 |
| bound formula | `p*delta_c = 0.250*0.0140` |
| tightness ratio | 1.000x |

分环境的 `always_b0` / `always_b1` 对比：

| Env | b0 utility | b1 utility | Δu(b1-b0) | oracle |
| --- | ---: | ---: | ---: | --- |
| T4 | -0.1048 | -0.0908 | +0.0140 | `always_b1` |
| T6 | -0.0639 | -0.1190 | -0.0551 | `always_b0` |
| T7 | -0.1626 | -0.1870 | -0.0244 | `always_b0` |
| T8 | -0.1075 | -0.1650 | -0.0575 | `always_b0` |

直接结论：

- 新 4-target holdout 上，mixture penalty 从先前的强信号塌缩到 `0.0035`。
- 该数值不仅很小，而且与理论下界精确相等，说明这一轮的结构性损失只剩“最小可证明量级”。
- 在这个 protocol 上，多数 source-transferred router 与 `always_b0` 几乎等价；后处理日志中 `always_b0 / confidence_early_stop / delta_support_guard / difficulty_router / source_composition_two_stage` 的整体结果完全一致（utility `-0.110`，regret `0.079`）。

---

## 6. 代理校准结果

`proxy_comparison_summary.json` 的结果如下。表内数值表示相对 `best_unified = always_b0` 的增益；正值才代表有效恢复。

### 6.1 `k=8` 的核心对比

| Proxy | mean utility | mean regret | utility gain vs unified | regret reduction vs unified |
| --- | ---: | ---: | ---: | ---: |
| utility | -0.1109 | 0.0800 | -0.0012 | -0.0012 |
| log_prob | -0.1392 | 0.1083 | -0.0295 | -0.0295 |
| prompt_complexity | -0.1219 | 0.0910 | -0.0122 | -0.0123 |

### 6.2 全部 `k` 的趋势摘要

- `utility`：`k = 2,4,8,16,24,32` 全部为负增益，范围约 `-0.0012 ~ -0.0017`
- `log_prob`：全部为显著负增益，范围约 `-0.0290 ~ -0.0295`
- `prompt_complexity`：全部为负增益，范围约 `-0.0122 ~ -0.0130`
- 三种代理在所有 `k` 上的 `utility_recovery_fraction / regret_recovery_fraction` 都是 `0.0`

直接结论：

- 本轮新 holdout 上，不只是 label-free `log_prob` 失败；
- 连 label-based `utility` calibration 也没有带来正增益；
- 因此新 protocol 下“tiny calibration 有效”这一点也不成立。

---

## 7. 本轮实验的事实性结论

只记录事实，不延伸到论文修改建议：

- `T8` 假设失败：`Qwen2.5-1.5B-Instruct` 对应的 `T8` 不是第二个 `b1-capture`，而是 `b0_fallback`。
- `T4` 从“稳定 b1-capture”弱化为“边界正增益目标”，在 `pool2_margin = 0.02` 下只得到 `target_mixed`。
- 新 holdout `S2 -> T4+T6+T7+T8` 的 mixture penalty 只有 `0.0035`，显著弱于原来三目标 holdout 的叙事强度。
- 本轮 4-target holdout 上，`utility / log_prob / prompt_complexity` 三类校准全部失败，没有任何一个 `k` 带来正向恢复。
- 远端实验、远端后处理、结果同步、本地归档和远端关机都已完成，相关日志与压缩归档已保存。

---

## 8. 对应产物清单

### 8.1 主要结果文件

- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/target_taxonomy/target_taxonomy_summary.json`
- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/t8_screening_summary.json`
- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/mixture_penalty_refresh.json`
- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/proxy_comparison_summary.json`
- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/source_target_holdout/source_target_summary.json`

### 8.2 运行日志

- `research/paper_improvement/2026-04-21_remote_sync/paper_improvement_2026-04-21.log`
- `research/paper_improvement/2026-04-21_remote_sync/paper_improvement_post_2026-04-21.log`

### 8.3 归档与校验

- `research/paper_improvement/2026-04-21_remote_preservation/paper_improvement_2026-04-21_artifacts.tar.gz`
- `research/paper_improvement/2026-04-21_remote_preservation/paper_improvement_2026-04-21_artifacts.tar.gz.sha256`
- `research/paper_improvement/2026-04-21_remote_preservation/watcher_command_log.txt`

