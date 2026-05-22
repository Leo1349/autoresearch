# PAPER IMPROVEMENT 实验总表

日期：2026-04-21  
覆盖范围：汇总 `2026-04-21` 远端主批跑、`2026-04-22` 本地后处理，以及后续 `E2-B / T9` 候选实验。  
说明：本文档只做实验结果归并与结论汇总，不修改论文内容。

---

## 1. 覆盖实验

本文档统一汇总以下 4 组实验：

| Run ID | 实验 | 目的 | 主要产物 |
| --- | --- | --- | --- |
| R084 | `S2 -> T4+T6+T7+T8` exact-accuracy remote pilot | 重跑主协议并记录 `log_prob`，验证 `T8` | `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/` |
| R085 | E2-C parser-based accuracy rebuild | 比较 `exact` 与 `loose` accuracy 对 taxonomy 的影响 | `research/local_validation/2026-04-22_parsed_rebuild/` |
| R086 | task 3.2 log_prob proxy analysis | 定量分析 `ΔLP` 与 `Δu` 的关系 | `research/local_validation/2026-04-22_log_prob_analysis/` |
| R087 | E2-B candidate probe on `T9` | 用更弱模型寻找第二个 `b1-capture` | `research/paper_improvement/2026-04-21_e2b_t9_qwen25_05b_instruct_vote_l256e2b/` |

---

## 2. 时间线

| 时间 | 事件 |
| --- | --- |
| 2026-04-21 11:21:53 | `T8` 完成 |
| 2026-04-21 12:15:08 | `S2` 完成 |
| 2026-04-21 12:59:06 | `T4` 完成 |
| 2026-04-21 13:38:01 | `T6` 完成 |
| 2026-04-21 14:06:34 | `T7` 完成，主批跑输出 `ALL_DONE` |
| 2026-04-21 14:07:09 | 后处理输出 `POST_DONE` |
| 2026-04-22 | 完成 `E2-C` 本地重建与 `task 3.2` 本地分析 |
| 2026-04-21 19:04:20 左右 | `T9` 候选实验完成，本地下载与 loose-analysis 完成，远端自动关机确认离线 |

---

## 3. R084：新 4-target holdout exact 结果

来源：`research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/target_taxonomy/target_taxonomy_summary.json`

| Env | 角色 | best budget | pool2 label | utility(b0) | utility(b1) | Δu(b1-b0) | acc(b0) | acc(b1) |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| S2 | source | b0 | control_b0_source | -0.1266 | -0.1757 | -0.0491 | 0.0000 | 0.0469 |
| T4 | target | b1 | target_mixed | -0.1048 | -0.0908 | +0.0140 | 0.0078 | 0.1172 |
| T6 | target | b0 | b0_fallback | -0.0639 | -0.1190 | -0.0551 | 0.0547 | 0.0703 |
| T7 | target | b0 | b0_fallback | -0.1626 | -0.1870 | -0.0244 | 0.0000 | 0.0703 |
| T8 | target | b0 | b0_fallback | -0.1075 | -0.1650 | -0.0575 | 0.0039 | 0.0234 |

### 3.1 直接结论

- `T8` 没有成为第二个 `b1-capture`，而是明确的 `b0_fallback`。
- `T4` 仍然是唯一 `Δu(b1-b0) > 0` 的目标，但在 exact 口径下增益只有 `+0.0140`，因此只落在 `target_mixed`。
- 新 holdout `S2 -> T4+T6+T7+T8` 的 target taxonomy 变为：`T4` 边界化，`T6/T7/T8` 全部回落到 `b0_fallback`。

### 3.2 T8 专项筛查

来源：`t8_screening_summary.json`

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

结论：`below-ceiling` 不足以推出 `b1-capture`；`T8` 是“ceiling 不成立但仍是 b0-fallback”的主协议内清洁反例。

### 3.3 新 4-target holdout 的 mixture penalty

来源：`mixture_penalty_refresh.json`

| 指标 | 数值 |
| --- | ---: |
| Best unified policy | `always_b0` |
| Best unified utility | -0.1097 |
| Oracle split utility | -0.1062 |
| Mixture penalty | 0.0035 |
| `p_b1_capture` | 0.250 |
| lower bound | 0.0035 |
| tightness ratio | 1.000x |

结论：exact 口径下的 mixture penalty 只有 `0.0035`，且与理论下界精确相等。

---

## 4. R085：exact vs loose accuracy 重建

来源：`research/local_validation/2026-04-22_parsed_rebuild/compare_taxonomy.md`

| Env | α(b0) exact | α(b0) loose | α(b1) exact | α(b1) loose | Δu exact | Δu loose | label exact | label loose |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| S2 | 0.0000 | 0.0000 | 0.0469 | 0.5703 | -0.0491 | +0.4743 | b0_fallback | target_b1_capture |
| T4 | 0.0078 | 0.0156 | 0.1172 | 0.2148 | +0.0140 | +0.1038 | target_mixed | target_b1_capture |
| T6 | 0.0547 | 0.0781 | 0.0703 | 0.0859 | -0.0551 | -0.0629 | b0_fallback | b0_fallback |
| T7 | 0.0000 | 0.0000 | 0.0703 | 0.0820 | -0.0244 | -0.0127 | b0_fallback | target_mixed |
| T8 | 0.0039 | 0.0234 | 0.0234 | 0.0352 | -0.0575 | -0.0653 | b0_fallback | b0_fallback |

### 4.1 直接结论

- `T4` 在 loose 口径下恢复为明显 `b1-capture`，`Δu_loose = +0.1038`，接近原论文的 `+0.118`。
- `T8` 在 exact 与 loose 两种口径下都仍然是 `b0_fallback`。
- `Δα <= λΔc` 的通用条件在这 5 个环境上依旧 `5/5` 正确。

### 4.2 loose 口径下的 4-target mixture penalty

| Mode | best unified | best utility | oracle split | mixture penalty | p | δc_min | lower bound | tightness |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| exact | always_b0 | -0.1097 | -0.1062 | +0.0035 | 0.250 | +0.0140 | +0.0035 | 1.000x |
| loose | always_b0 | -0.0970 | -0.0710 | +0.0260 | 0.250 | +0.1038 | +0.0260 | 1.000x |

结论：mixture penalty tightness 在 exact 与 loose 两种 accuracy 定义下同时精确成立。

---

## 5. R086：log_prob proxy 失败模式

来源：`research/local_validation/2026-04-22_log_prob_analysis/scatter_report.md`

| Env | mean ΔLP | mean Δu | Pearson r(ΔLP,Δu) | gain vs best_unified |
| --- | ---: | ---: | ---: | ---: |
| S2 | +0.029 | -0.049 | +0.193 | -0.0165 |
| T4 | +0.080 | +0.014 | -0.184 | -0.0123 |
| T6 | +0.134 | -0.055 | -0.328 | -0.0581 |
| T7 | +0.012 | -0.024 | +0.051 | -0.0068 |
| T8 | +0.164 | -0.057 | -0.178 | -0.0563 |

### 5.1 直接结论

- `lp_proxy` 在 `5/5` 环境都严格差于 `best_unified`。
- `5/5` 环境里 `mean ΔLP > 0`，但 `4/5` 环境里 `mean Δu < 0`，说明 log-prob 对 `b1` 系统性过度自信。
- `T6/T8` 上 Pearson `r < 0`，说明在典型 `b0_fallback` 环境里，`log_prob` 与 utility 明显反相关。

---

## 6. R087：E2-B 候选 `T9` 结果

来源：`research/paper_improvement/2026-04-21_e2b_t9_qwen25_05b_instruct_vote_l256e2b/loose_analysis/t9.candidate_report.md`

### 6.1 预算级结果

| Budget | α exact | α loose | utility exact | utility loose | mean cost |
| --- | ---: | ---: | ---: | ---: | ---: |
| b0 | 0.0000 | 0.0000 | -0.1126 | -0.1126 | 112.5820 |
| b1 | 0.0312 | 0.0508 | -0.1773 | -0.1578 | 208.5820 |
| b2 | 0.0312 | 0.0938 | -0.5613 | -0.4988 | 592.5820 |

### 6.2 `b1` vs `b0`

| Metric | Exact | Loose |
| --- | ---: | ---: |
| `delta alpha` | +0.0312 | +0.0508 |
| `delta utility` | -0.0647 | -0.0452 |
| `lambda_delta_c` | +0.0960 | +0.0960 |

### 6.3 分类

- `pool2_label_exact = b0_fallback`
- `pool2_label_loose = b0_fallback`
- `universal_condition_predicts_b0_fallback = true`
- `universal_condition_consistent_loose = true`

### 6.4 直接结论

- `T9` 在 exact 与 loose 两种口径下都不是第二个 `b1-capture`，而是 `b0_fallback`。
- `Δα_loose = 0.0508 < λΔc = 0.0960`，因此通用条件继续正确预测 `b0_fallback`。
- `oracle_budget_rate` 仍以 `b0` 为主：`b0 = 0.9375`，`b1 = 0.03125`，`b2 = 0.03125`。
- 远端执行、下载、后处理和自动关机都已完成，见 `probe_status.json` 中 `shutdown_confirmed = true`。

---

## 7. 汇总结论

### 7.1 已经被实验固定的事实

1. `T8` 与 `T9` 都没有提供第二个 `b1-capture`；它们在 exact 与 loose 两种口径下都属于 `b0_fallback`。
2. `T4` 的正增益在 exact 下很弱（`+0.0140`），但在 loose 下恢复为显著正增益（`+0.1038`）。
3. `Δα <= λΔc` 的通用条件在 `S2/T4/T6/T7/T8/T9` 这些新分析点上仍然成立。
4. mixture penalty lower bound 的 tightness 在新 4-target holdout 上被 exact 与 loose 双重精确验证。
5. `log_prob` 代理在当前 low-accuracy regime 上已经被定量证明为系统性失败。

### 7.2 对论文叙事最稳的支持

- 最稳的主线仍是：`two-regime taxonomy`、`operating-regime clarification`、`mixture penalty lower bound` 的 tightness 验证。
- 目前证据**不支持**继续把“寻找第二个 b1-capture”作为论文主叙事中心。
- `E2-B` 的首个候选已经失败，因此若无新的强理由，不建议继续追加更多弱模型探测。

---

## 8. 关键路径

### 8.1 综合结果路径

- `research/paper_improvement/2026-04-21_remote_sync/2026-04-21_phase23_analysis/`
- `research/local_validation/2026-04-22_parsed_rebuild/`
- `research/local_validation/2026-04-22_log_prob_analysis/`
- `research/paper_improvement/2026-04-21_e2b_t9_qwen25_05b_instruct_vote_l256e2b/`

### 8.2 人类可读文档

- `research/补充记录_2026-04-21_PAPER_IMPROVEMENT_PLAN实验结果.md`
- `research/local_validation/2026-04-22_parsed_rebuild/compare_taxonomy.md`
- `research/local_validation/2026-04-22_log_prob_analysis/scatter_report.md`
- `research/paper_improvement/2026-04-21_e2b_t9_qwen25_05b_instruct_vote_l256e2b/loose_analysis/t9.candidate_report.md`
- `research/paper_improvement/EXECUTION_LOG_2026-04-22.md`

