# 补充记录：论文写作与 Review Loop

- 日期：2026-03-30
- 阶段：paper-grade drafting
- 目标：完成 `Introduction + Results`、整理 appendix tables / captions，并做一次 paper-grade review loop

---

## 1. 本轮新增文件

### 论文目录

- `paper/main.tex`
- `paper/math_commands.tex`
- `paper/references.bib`
- `paper/sections/0_abstract.tex`
- `paper/sections/1_introduction.tex`
- `paper/sections/2_related_work.tex`
- `paper/sections/3_problem_setup.tex`
- `paper/sections/4_results.tex`
- `paper/sections/5_conclusion.tex`
- `paper/sections/A_appendix.tex`

### review loop

- `AUTO_REVIEW.md`
- `REVIEW_STATE.json`

---

## 2. 本轮使用的主结果资产

- 主叙事：
  - `research/论文主叙事与Results组织_2026-03-30_v2.md`
- 统计显著性：
  - `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_report.md`
- 主图：
  - `figures/paper_2026-03-30_balanced256_v2/fig_source_composition.pdf`
  - `figures/paper_2026-03-30_balanced256_v2/fig_target_taxonomy.pdf`
  - `figures/paper_2026-03-30_balanced256_v2/fig_mixture_penalty.pdf`
  - `figures/paper_2026-03-30_balanced256_v2/fig_kshot_calibration_sweep.pdf`
  - `figures/paper_2026-03-30_balanced256_v2/fig_selection_behavior.pdf`
- 附录表：
  - `research/local_validation/appendix_tables_2026-03-30_balanced256/*.csv`

---

## 3. 关键命令记录

### 3.1 初始化论文目录

```powershell
New-Item -ItemType Directory -Force -Path 'paper','paper\sections' | Out-Null
Copy-Item 'C:\Users\Administrator\.codex\skills\paper-write\templates\iclr2026_conference.sty' 'paper\iclr2026_conference.sty' -Force
Copy-Item 'C:\Users\Administrator\.codex\skills\paper-write\templates\iclr2026_conference.bst' 'paper\iclr2026_conference.bst' -Force
```

结果：
- 成功创建 `paper/`
- 使用 ICLR 2026 模板风格文件

### 3.2 首轮编译诊断

使用可工作的 MiKTeX 路径：

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
```

结果：
- 成功生成 `paper/main.pdf`
- 发现需要继续跑 `bibtex + pdflatex x2`

### 3.3 bibliography 与正式编译链

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe' main
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
```

结果：
- `paper/main.pdf` 成功生成
- bib 正常
- 所有交叉引用与图路径都正常

### 3.4 最终 warning 检查

```powershell
rg -n "undefined|Overfull|Underfull|Warning" paper\main.log
```

结果：
- 最终只剩 2 条 `Underfull \hbox`
- 无 `undefined citation`
- 无 `undefined reference`
- 无 `Overfull \hbox`

---

## 4. 本轮 review loop

### Round 1

- 评分：`5.5/10`
- 结论：`almost`
- 主要问题：
  1. `tiny calibration` 的比较对象表达不够清楚，容易被误读为“打赢所有 unified router”
  2. `S2` 的描述略强于 balanced-256 证据
  3. calibration 规则定义不够正式
  4. appendix inventory table 过宽

### Round 1 后的修复

- 在 `Introduction` 中把 `S2` 改写为“critical positive signal”，不再写成单方面绝对最强 source
- 在 `Results` 中把 `tiny calibration beats unified transfer` 改为更精确的：
  - `beats target-agnostic transfer from the same tiny pool`
- 在 `Problem Setup` 中补了 calibration 选择公式
- 在 `Appendix` 中把环境清单表用 `\resizebox{\textwidth}{!}{...}` 收进页面

### Round 2

- 评分：`6.7/10`
- 结论：`ready for drafting / almost ready for submission`
- 剩余问题：
  1. 还可以进一步做投稿级压缩和润色
  2. bibliography 仍然是最小版
  3. 后续若正式投稿，还应继续做 page-budget 优化

review log 已落盘：
- `AUTO_REVIEW.md`
- `REVIEW_STATE.json`

---

## 5. 当前论文草稿状态

### 已完成

- `Introduction`
- `Related Work`
- `Problem Setup`
- `Results`
- `Conclusion`
- `Appendix tables / captions`
- bibliography 最小版
- ICLR 风格 LaTeX 编译
- 一轮 paper-grade review loop

### 当前主叙事

- `shift-robust test-time compute`
- `source-target structure matters`
- `tiny calibration beats unified transfer`

但在正文中已经明确写成更严格的口径：
- `tiny calibration` 比较的是 **same tiny pool 内的 target-agnostic baseline**
- 不是声称它全面打赢所有 learned unified router

---

## 6. 当前产物

- PDF：`paper/main.pdf`
- 主文件：`paper/main.tex`
- review log：`AUTO_REVIEW.md`

---

## 7. 当前判断

到这一步，实验结果已经成功转成一版可编译、可继续打磨的论文草稿。

下一步最合理的是：
1. 继续写完整论文其余段落的 paper-grade 润色
2. 再做一轮更严格的论文审稿式 review
3. 组织投稿版标题、摘要、图注、附录顺序
