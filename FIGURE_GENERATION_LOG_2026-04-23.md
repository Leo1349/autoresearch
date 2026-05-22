# 图表重绘记录 2026-04-23

> 任务目标：参照顶会论文风格重绘全部图表，增加图数量，保存代码和结果。

---

## 一、执行概要

| 项目 | 内容 |
|------|------|
| 绘图脚本 | `research/figures_v2/plot_all_figures.py` |
| 输出目录 | `figures/paper_v2_2026-04-23/` |
| 生成图数 | **12 张**（每张 PDF + PNG，共 24 文件）|
| 执行命令 | `/e/anaconda3/python.exe research/figures_v2/plot_all_figures.py` |
| 执行时间 | 2026-04-23 16:55（约 8 秒）|
| 状态 | ✅ 全部成功，无报错 |

旧图（4 张 PDF/PNG，位于 `figures/paper_structure_aware_sequential_v2_2026-04-13/`）保留，不删除。

---

## 二、样式方案

### 2.1 颜色系统

使用 Nature 系列论文的色盲友好配色（参照 nmeth.1618）：

| 角色 | HEX | 用途 |
|------|-----|------|
| `teal`   | `#4DBBD5` | b1-capture、正向结果 |
| `coral`  | `#E64B35` | b0-fallback、负向结果 |
| `navy`   | `#3C5488` | 主要强调色、阈值线 |
| `green`  | `#00A087` | 最优方法 |
| `orange` | `#F39B7F` | 次要比较 |
| `purple` | `#8491B4` | 第三色 |
| `gray`   | `#A8A8A8` | 中性背景 |

### 2.2 字体和线条

- `font.family`: sans-serif，9pt（正文）、10pt（标题）
- 去掉顶/右边框（`spines.top/right=False`）
- 淡灰色网格（`#E5E5E5`）
- 误差棒：95% CI，灰色，cap_size=4

---

## 三、图表清单与说明

### Fig 01 — Source Composition Effect
**文件：** `fig01_source_composition.pdf/png`

**数据来源：** `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_summary.json` → `source_composition.target_signatures["T1+T2+T4+T5"]`

**图示内容：** 三组条形图（S1-only, S2-only, S1+S2）在 T1+T2+T4+T5 目标环境上的平均 utility，含 95% CI。

**关键数值：**
- S1-only: −0.0968 [−0.1114, −0.0810]
- S2-only: −0.0812 [−0.1046, −0.0566]
- S1+S2:  −0.0697 [−0.0913, −0.0467]（最优）

**改进点（vs 旧图）：** 去除深色系，增加 CI 误差棒，直接标注数值，添加 p 值注释。

---

### Fig 02 — Target Taxonomy Scatter
**文件：** `fig02_target_taxonomy.pdf/png`

**数据来源：** `research/local_validation/taxonomy_2026-03-30_balanced256/target_taxonomy_summary.json`

**图示内容：** 散点图，x 轴=α(b0)（oracle_b0 比例），y 轴=Δu=u(b1)−u(b0)，垂直虚线为天花板阈值 α*(b0)=0.904。三角形=b1-capture (T4)，圆点=b0-fallback。

**关键数值：**
| 环境 | oracle_b0 | Δu | 标签 |
|------|----------|-----|------|
| T4 | 0.602 | +0.118 | b1-capture |
| T1 | 0.891 | −0.057 | b0-fallback |
| T2 | 0.965 | −0.085 | b0-fallback (ceiling) |
| T6 | 0.957 | −0.055 | b0-fallback (ceiling) |
| T7 | 0.852 | −0.024 | b0-fallback (floor) |
| T8 | 0.851 | −0.058 | b0-fallback (floor) |

---

### Fig 03 — Mixture Penalty
**文件：** `fig03_mixture_penalty.pdf/png`

**数据来源：** `paper_significance_summary.json` → `mixture_penalty`

**图示内容：** 两列子图（Holdout 和 Mixed 协议），每列对比 Per-env Oracle vs. Best Unified，含双箭头标注 gap 和 CI。

**关键数值：**
- Holdout: gap=0.0255 [0.0119, 0.0398], p=3.5×10⁻⁴
- Mixed:   gap=0.0227 [0.0132, 0.0327], p=5.0×10⁻⁵

---

### Fig 04 — SASC k-Shot Calibration
**文件：** `fig04_sasc_calibration.pdf/png`

**数据来源：** `paper_significance_summary.json` → `calibration.holdout_pool2` / `mixed_pool2`

**图示内容：** 折线图 + 95% CI 阴影，x=k（校准样本量），y=utility gain vs. best-unified，两条线（Holdout/Mixed），k=8 垂直虚线标注。

**关键数值（k=8）：**
- Holdout: gain=0.0360 [0.0319, 0.0395], p<0.0001
- Mixed:   gain=0.0162 [0.0124, 0.0196], p<0.0001

---

### Fig 05 — Log-prob Failure Summary
**文件：** `fig05_logprob_failure_summary.pdf/png`

**数据来源：** `research/local_validation/2026-04-22_log_prob_analysis/per_env_summary.json`

**图示内容：** 5个环境（S2,T4,T6,T7,T8）的双分组条形图（Mean ΔLP 和 Mean Δu），右轴折线为 Pearson r。

**关键结论：** 5/5 环境 Mean ΔLP > 0，但 4/5 环境 Mean Δu < 0（T4 为正）。b0-fallback 目标的 Pearson r 为负（T6: −0.33, T8: −0.18）。

---

### Fig 06 — Task×Model Heatmap (Δu)
**文件：** `fig06_task_model_heatmap.pdf/png`

**数据来源：** `research/benchmark_runs/2026-04-07_latest_models_plus_gemma/tables_target_labeled_fairness/extended_main_table.json`

**图示内容：** 3×5 色块图（3 模型族 × 5 任务），颜色为 Δu=u(Short-CoT)−u(Direct)，绿色=b1-capture，红色=b0-fallback，每格标注数值和方向箭头。

**关键发现：**
- GSM8K: qwen3/phi4 b1-capture，gemma3 b0-fallback
- MATH-500: 全部 b0-fallback（3/3）
- StrategyQA: 全部 b1-capture（3/3）
- BBH-4: 全部 b1-capture（3/3）

---

### Fig 07 — Broad Benchmark Method Comparison
**文件：** `fig07_broad_benchmark_methods.pdf/png`

**数据来源：** `extended_main_table.json`，6种方法对比

**图示内容：** 3 子图（每模型一图），每图 x=任务（5 组），y=utility，6 种方法分组条形。我们的方法（Ours: Tiny-Cal）用深色边框突出。

**方法列表：** Direct(b0), Short-CoT(b1), Difficulty Router, Confidence/Early-stop, Unified Value Transfer, **Ours: Tiny Calibration**

---

### Fig 08 — Per-Environment Performance Summary
**文件：** `fig08_env_performance_summary.pdf/png`

**数据来源：** `taxonomy_2026-03-30_balanced256/target_taxonomy_summary.json` + 对数概率分析数据

**图示内容：** 两列子图。左图：每个目标环境（T1-T8）的 u(b0) vs u(b1) 对比；右图：Δu 单独展示，颜色区分 b1-capture(teal)/b0-fallback(coral)，含符号标注。

---

### Fig 09 — Calibration Convergence (详细)
**文件：** `fig09_calibration_convergence.pdf/png`

**数据来源：** `paper_significance_summary.json` → calibration

**图示内容：** 两子图（Holdout 和 Mixed），分别展示 SASC 随 k 的 utility gain 曲线，含 95% CI 阴影、k=8 垂直标注线、k=8 处增益数值箭头标注。

---

### Fig 10 — Ceiling Boundary (全局散点)
**文件：** `fig10_ceiling_boundary.pdf/png`

**数据来源：** 主协议 taxonomy 数据 + broad benchmark 数据（以 fallback_safe 为 α(b0) 代理）

**图示内容：** 综合散点图，三角形=主协议 7 个环境，叉号=15 个宽泛基准环境，天花板阈值虚线，三区域背景色（天花板区/地板区/b1-capture 区）。

**主要贡献：** 直观展示 Remark 1 的双机制分类：高 α(b0) 为天花板 b0-fallback，低 α(b0)+低 α(b1) 为地板 b0-fallback，中间为 b1-capture。

---

### Fig 11 — Source Signal Collapse
**文件：** `fig11_source_signal_collapse.pdf/png`

**数据来源：** 论文实验结果（S1: q_S=0.070, S2: q_S=0.434）

**图示内容：** 两条形对比 S1 vs S2 的 b1 选择率 q_S，水平虚线在 q_S=0.5（分类阈值），S1 明显低于阈值（坍塌），S2 接近阈值（正常）。对应 Prop. 2 (Source Signal Collapse)。

---

### Fig 12 — Method Comparison Regret Overview
**文件：** `fig12_method_comparison_regret.pdf/png`

**数据来源：** `extended_main_table.json`，跨 15 个宽泛基准环境平均

**图示内容：** 6 种方法的平均 regret 条形图，我们的方法（Ours: Tiny-Cal）边框突出，annotate 数值。

---

## 四、文件大小统计

| 文件 | PDF | PNG |
|------|-----|-----|
| fig01_source_composition | 28 KB | 54 KB |
| fig02_target_taxonomy | 19 KB | 66 KB |
| fig03_mixture_penalty | 24 KB | 94 KB |
| fig04_sasc_calibration | 19 KB | 104 KB |
| fig05_logprob_failure_summary | 18 KB | 103 KB |
| fig06_task_model_heatmap | 27 KB | 81 KB |
| fig07_broad_benchmark_methods | 23 KB | 80 KB |
| fig08_env_performance_summary | 19 KB | 80 KB |
| fig09_calibration_convergence | 20 KB | 121 KB |
| fig10_ceiling_boundary | 21 KB | 83 KB |
| fig11_source_signal_collapse | 24 KB | 63 KB |
| fig12_method_comparison_regret | 23 KB | 77 KB |
| **合计** | **285 KB** | **1,006 KB** |

---

## 五、与旧图对比

| 维度 | 旧版（4 张）| 新版（12 张）|
|------|------------|-------------|
| 图数量 | 4 | **12**（+8）|
| 配色 | 深棕/深绿（难区分）| Nature 色盲配色（4 主色）|
| 误差标注 | 无 | 所有关键图均有 95% CI |
| 标题字体 | 8pt | 10pt |
| 数值标注 | 无 | 关键数值直接标注在图中 |
| 新增图类 | — | heatmap、散点图、折线+CI、双轴图 |
| 文件格式 | PDF+PNG | PDF+PNG（同） |

---

## 六、如何将新图嵌入论文

新图与论文 TeX 的关联（待后续 Round 10 论文改写时使用）：

```latex
% 样例替换（fig02 → 目标 taxonomy 图）
\begin{figure}[t]
  \centering
  \includegraphics[width=\columnwidth]{../../figures/paper_v2_2026-04-23/fig02_target_taxonomy.pdf}
  \caption{Target environment taxonomy: b1-capture vs.\ b0-fallback.}
  \label{fig:target_taxonomy_v2}
\end{figure}
```

建议优先嵌入：
- **Fig 02** (target taxonomy) → 替换现有 fig:source_composition 或作为新的 §3 主图
- **Fig 04** (SASC calibration) → 替换现有 fig:calibration_gain
- **Fig 06** (task×model heatmap) → 新增到 §4 结果节或 Appendix
- **Fig 09** (calibration convergence) → 替换或补充现有校准图
- **Fig 10** (ceiling boundary) → 作为核心贡献图，展示双机制分类

---

*本文档：2026-04-23 生成。绘图脚本：`research/figures_v2/plot_all_figures.py`。*
