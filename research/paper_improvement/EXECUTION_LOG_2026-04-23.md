# 执行日志 2026-04-23

> 规范：见 `PAPER_IMPROVEMENT_PLAN_v2.md` 第 5 节
> 本轮目标：执行 A 计划（A1/A2/A3），所有命令、代码、结果均需记录
> 本轮与前日差异：**允许修改 `paper/` tex 文件**（用户已批准）

---

## 0. 会话上下文

- 前置文档：
  - `PAPER_IMPROVEMENT_PLAN_v2.md`（2026-04-22 生成）
  - `research/补充记录_2026-04-21_PAPER_IMPROVEMENT实验总表.md`（R084-R087 汇总）
  - `research/paper_improvement/EXECUTION_LOG_2026-04-22.md`（前日日志）
- 本轮目标：
  - 任务 A1：正式化 log_prob failure proposition（写入草稿文档）
  - 任务 A2：生成 paper 改动提案，并**直接应用**到 `paper/sections/*.tex`
  - 任务 A3：补充 exact-vs-loose accuracy 方法论段落
- Python 环境：`/e/anaconda3/python.exe`（Python 3.13.5）
- 工作目录：`E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep`

---

## 条目列表

---

## [2026-04-23 A1] 正式化 log_prob failure proposition

### 目的

把 R086 `log_prob` 在 floor regime 系统性失败的定量观察升级为 paper appendix 可写入的 Proposition。

### 修改

- 新增目录：`research/paper_improvement/2026-04-23_logprob_failure_proposition/`
- 新增文件：`proposition_draft.md`

### 产物摘要

- 形式化陈述：**Proposition (Log-Prob Proxy Failure in Accuracy-Floor Regime)**
  - 第 1 条：在 floor regime 下，$\tilde\Delta_e^{\log}>0$ 几乎必然成立（熵机制）
  - 第 2 条：`lp_proxy` 在 `b0_fallback` 上选 `b1`，严格劣于 `best_unified`
- 实证支持：R086 `per_env_summary.json` 中 5/5 环境全部符合预测
- 叙事影响：O2 从"未做/承诺"升级为"已定量化 failure mode"

### 不动论文

本步仅创建 `research/paper_improvement/` 下的草稿文档，未编辑 `paper/`。下一步（A2）才写入 tex。

---

## [2026-04-23 A2] 生成并应用 paper 改动（Round 8 → paper/*.tex）

### 目的

把 Round 8 的四条定量证据（28/28 累计分类、mixture penalty tightness 双协议双度量、log_prob failure proposition、proxy-reliability 四象限）**直接写入** `paper/sections/*.tex`。

### 预备：备份

命令：`cp -r paper/sections paper/sections.pre_round8_backup_20260423`

备份位置：`paper/sections.pre_round8_backup_20260423/`（7 个 tex 文件）

### 编辑的文件与内容（相对备份）

| 文件 | diff 统计 | 主要改动 |
|---|---|---|
| `0_abstract.tex` | +1 −1 | proxy ablation 段补充"log-probability over-confident on b1 in 5/5 environments" |
| `1_introduction.tex` | +2 −2 | (a) 新 contribution bullet 引用 `\Cref{prop:logprob_floor_failure}`；(b) "23/23 → 28/28" 累计分类（+5 低准确率 holdout） |
| `3_problem_setup.tex` | +2 −2 | (a) `rem:two_regimes` 更新为 28/28，增加对 `tab:lowacc_robustness` 的引用；(b) mixture-penalty 推论增加"双协议双度量 tightness=1.000x"（$0.0237=p\delta_c$、$0.0035=p\delta_c$ 精确、$0.0260=p\delta_c$ loose） |
| `4_results.tex` | +27 −1 | (a) §4.1 新增 "Accuracy scoring convention" 段（A3）；(b) §4.6 重写 log_prob 段落，移除"open next step"语气，引入 `tab:logprob_failure` 与 `\Cref{prop:logprob_floor_failure}` |
| `5_conclusion.tex` | +3 −3 | (a) tightness 主张升级为"2 independent protocols × 2 accuracy conventions"；(b) Limitations 将 log_prob 从"open"升级为"structurally identified failure mode"；(c) Future work 删除 log_prob 承诺，改为"search outside generation-statistics family" |
| `A_appendix.tex` | +73 −4 | (a) `tab:env_inventory` 新增 T8 行；(b) `tab:mixture_lower_bound` 新增 S2→T4+T6+T7+T8 在 exact / loose 两种度量下的行（tightness 1.00x）；(c) 新小节 `\subsection{Low-accuracy robustness holdout}` 含 `tab:lowacc_robustness` / `tab:lowacc_tightness`；(d) 新小节 `\subsection{Log-probability proxy failure}` 含 `prop:logprob_floor_failure` 陈述+证明要点 +`tab:logprob_failure`；(e) 更新 proxy-boundary 段引用新命题；(f) 宽泛基准分类计数 "23/23" → "cumulative 28/28" |

合计：6 个 tex 文件，+108 / −13 行。

### 新增/新引用的 label 与交叉引用

新增 labels：
- `prop:logprob_floor_failure`
- `tab:logprob_failure`
- `tab:lowacc_robustness`
- `tab:lowacc_tightness`
- `sec:logprob_failure`
- `sec:lowacc_holdout`

新引用：
- `\Cref{prop:logprob_floor_failure}` 在 1_introduction, 4_results, 5_conclusion, A_appendix 共 4 个位置
- `\Cref{tab:logprob_failure}` 在 4_results
- `\Cref{tab:lowacc_robustness}` 在 3_problem_setup, A_appendix

### 静态验证

由于本机 MiKTeX 209-regex.dll 缺失（DLL 版本与 `pdflatex.exe` 不匹配），无法本机 `pdflatex`/`latexmk`。改用静态验证：

脚本：`research/paper_improvement/2026-04-23_logprob_failure_proposition/check_balance.py`

运行：`/e/anaconda3/python.exe research/paper_improvement/2026-04-23_logprob_failure_proposition/check_balance.py`

结果：
```
=== begin/end balance ===
all balanced

=== label / Cref coverage ===
all Cref targets are defined
Labels defined but never referenced (likely OK, informational): [...]
```

15 个仅定义未引用的 label 都是 appendix 的 `tab:*` / `eq:*` / `sec:*`，属于正常情况（caption 被 toc 引用但无 `\Cref`）。

### 本地 compile 状态

**未执行本地 pdflatex**：MiKTeX DLL 版本不匹配；待远端（或 reinstall MiKTeX 后）再编译。修改已通过静态 balance / cross-ref 验证。

---

## [2026-04-23 A3] 补充 exact-vs-loose accuracy 方法论段落

### 目的

把 E2-C（R085）引入的 "parser-based loose accuracy" 与原始 "strict exact-match" 的取舍公开写入方法论部分，避免被审稿人质疑"换度量救结果"。

### 执行

A3 作为 A2 的子改动完成：

- `paper/sections/4_results.tex` §4.1 末尾新增 "Accuracy scoring convention" 段：
  - 明确选择 exact-match 作为默认
  - 解释 loose accuracy 的定义（`extract_final_numeric` parser）
  - 指出所有主要结论（tightness=1.000x、log_prob failure）在两种度量下均成立
  - 具体给出 4-target holdout 下 tightness 在 exact=1.000x 与 loose=1.000x 的数值
- `paper/sections/3_problem_setup.tex` 相应地在 `cor:mixture_penalty_lower_bound` 旁同步这一"双度量"陈述
- `paper/sections/5_conclusion.tex` 第一段末尾补充 "0.0035 = p\delta_c (exact) 与 0.0260 = p\delta_c (loose)" 的双重数值
- `paper/sections/A_appendix.tex` `tab:mixture_lower_bound` 同时列出 exact 与 loose 两行

### 产物

- 论文中现有 4 处明确并排出现 exact/loose 两种度量的结论数字
- A2 的 diff 统计已覆盖本步所有改动（A3 是 A2 的分主题视图，不额外编辑 tex）

---

## A4. 最终编译验证（P3b 图片加入后）

**时间**：2026-04-23 11:11（会话续接）

### 背景

P3b 在 `paper/sections/A_appendix.tex` 的 `sec:logprob_failure` 节中新增了 `fig:logprob_scatter` 图片块（`\begin{figure*}[h]...\end{figure*}`），图片文件为：
```
figures/paper_structure_aware_sequential_v2_2026-04-13/fig_logprob_scatter.pdf
```
此前最后一次编译（`main_round9.pdf`，704,612 bytes）是在图片添加**之前**完成的，需重新编译验证交叉引用正确解析。

### 编译命令

```powershell
$pdflatex = 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
$bibtex   = 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe'
Set-Location 'E:\...\paper'
# Pass 1
& $pdflatex -interaction=nonstopmode -jobname=main_round9 main.tex
# BibTeX
& $bibtex main_round9
# Pass 2
& $pdflatex -interaction=nonstopmode -jobname=main_round9 main.tex
# Pass 3
& $pdflatex -interaction=nonstopmode -jobname=main_round9 main.tex
# Pass 4（稳定性确认）
& $pdflatex -interaction=nonstopmode -jobname=main_round9 main.tex
```

### 编译结果

| Pass | 关键输出 |
|------|---------|
| Pass 1 | `fig:logprob_scatter` undefined（预期），Label may have changed |
| BibTeX | 成功（无错误） |
| Pass 2 | 无 undefined references，无 label changed |
| Pass 3 | 仅 `h' float specifier changed to ht` |
| Pass 4（终态） | `Output written on main_round9.pdf (32 pages, 748078 bytes).` |

### 验证结论

- ✅ `fig:logprob_scatter` 交叉引用正确解析（`\Cref{fig:logprob_scatter}` → 附录图标）
- ✅ 零 undefined references
- ✅ 零 label-changed warnings（收敛）
- ✅ 页面数：32 页（不变）
- ✅ 文件大小：748,078 bytes（原 704,612 bytes → 增加 ~43 KB，为图片 PDF 嵌入）
- ⚠️ 仅 `h' float specifier changed to ht` 警告 × 9（LaTeX 将宽图 `[h]` 改为 `[ht]`，无害）

### P1–P3 全部完成确认

| 子任务 | 内容 | 状态 |
|-------|------|------|
| P1a | §4.7 "23/23" → "28/28" 修复 | ✅ 已编译验证 |
| P1b | 本地 LaTeX 4 passes 编译验证 | ✅ 32 页无错 |
| P2a | 4 个未引用 bib 条目加入 Related Work | ✅ 已编译验证 |
| P2b | 内部审稿 + 摘要/引言/§4.2 改进 | ✅ 已编译验证 |
| P3a | 中文草稿 `paper_zh/shift_robust_ttc_cn.md` 同步 | ✅ 已更新 |
| P3b | log_prob 散点图生成 + 嵌入附录 | ✅ 已编译验证 |


