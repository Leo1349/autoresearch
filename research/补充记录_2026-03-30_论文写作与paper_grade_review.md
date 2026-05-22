# 补充记录：2026-03-30 论文写作与 paper-grade review

- 时间：`2026-03-30 23:13:18 +08:00` 到 `2026-03-30 23:34:46 +08:00`
- 目标：基于已经固定的 `balanced-256 v2` 结果包，完成论文初稿中的 `Introduction + Results`，整理 appendix tables / captions，并做一次 paper-grade review loop。

## 1. 本轮新增文件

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

## 2. 本轮使用的主要输入

- `research/论文主叙事与Results组织_2026-03-30_v2.md`
- `research/实验数据总表与相关论文结果对比_2026-03-30.md`
- `research/local_validation/paper_stats_2026-03-30_balanced256_v2/paper_significance_report.md`
- `research/local_validation/source_composition_formal_2026-03-30_balanced256/source_composition_report.md`
- `research/local_validation/target_taxonomy_calibration_formal_2026-03-30/target_taxonomy_calibration_report.md`
- `research/local_validation/appendix_tables_2026-03-30_balanced256/*.csv`
- `figures/paper_2026-03-30_balanced256_v2/*.pdf`

## 3. 本轮执行的关键命令

### 3.1 创建论文目录与模板依赖

```powershell
New-Item -ItemType Directory -Force -Path 'paper','paper\sections' | Out-Null
Copy-Item 'C:\Users\Administrator\.codex\skills\paper-write\templates\iclr2026_conference.sty' 'paper\iclr2026_conference.sty' -Force
Copy-Item 'C:\Users\Administrator\.codex\skills\paper-write\templates\iclr2026_conference.bst' 'paper\iclr2026_conference.bst' -Force
```

### 3.2 首轮编译链路检查

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
```

结果：
- `MiKTeX 25.12` 路径可用。
- 首轮 `pdflatex` 成功生成 `paper/main.pdf`，但当时还没有 `bbl`。

### 3.3 bibliography 与双轮重编

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe' main
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
```

结果：
- `paper/main.bbl` 生成成功。
- 主文和附录交叉引用解析成功。
- 图、表、参考文献路径全部生效。

### 3.4 最终 wording 修正后的重编

```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
```

结果：
- 最终 PDF：`paper/main.pdf`
- 产物时间：`2026-03-30 23:32:38 +08:00`
- 产物大小：`454108` bytes

## 4. 本轮 paper-grade 修正点

### 4.1 主叙事固定

- 不再回到旧口径：“统一 learned router 全面取胜”
- 固定为：
  - `shift-robust test-time compute`
  - `source-target structure matters`
  - `tiny calibration beats target-agnostic transfer`

### 4.2 具体修正

- 在 `Abstract` 中去掉容易误解成“打赢所有 unified router”的写法。
- 在 `Introduction` 中把 source-composition 口径收紧为：
  - `S2` 提供关键正信号
  - `S1` 本身不足以提供该信号
- 在 `Results` 的主表 caption 中明确：
  - `pool2` calibration 工作在更小的策略池上
  - 它应理解为本文最终最小方法，而不是和全量 unified-router 搜索做同类比较
- 在 `Problem Setup` 中保留 tiny calibration 的显式选择公式。
- 在 `Appendix` 里把环境表缩到页宽内，解决宽表问题。

## 5. 产出状态

- 可编译 LaTeX 主文件：`paper/main.tex`
- 论文 PDF：`paper/main.pdf`
- bibliography：`paper/references.bib` + `paper/main.bbl`
- 审稿记录：`AUTO_REVIEW.md`
- 审稿状态：`REVIEW_STATE.json`

## 6. 当前判断

这轮结束后，项目已经从“只有实验和图表”推进到“有 paper-grade draft”的阶段。

当前 draft 的状态是：
- 结构完整
- 结果叙事稳定
- appendix tables / captions 已整理
- PDF 可正常编译

下一步最合理的是：
1. 继续写 `Related Work / Discussion / full submission prose polish`
2. 按目标会议进一步压页和润色
3. 再做一次面向投稿的最终 review

## 7. 远端状态

- 本轮没有使用远端 GPU。
- 在写作收口完成后，执行了一次远端关机探测：

```powershell
python - <<'PY'
import socket
import paramiko
...
PY
```

- 探测结果：
  - `NoValidConnectionsError: Unable to connect to port 35435 on 58.144.141.28`
- 解释：
  - 远端当前已不可连接，通常意味着实例已离线，或网络侧已不可达。
  - 因此本轮不会继续消耗远端 GPU 资源。

## 8. 一致性补丁与最终重编

- 时间：`2026-03-30 23:49:51 +08:00`
- 背景：
  - 在正文复查时，发现 `paper/sections/4_results.tex` 的 source-composition 小节同时引用了两套统计摘要口径：
    - 表格中的 point estimate
    - bootstrap comparison 的方向性结论
  - 原文把 `S2-only vs S1-only` 的 bootstrap delta 直接和另一套 point estimate 摆在同一句里，容易造成读者把它误读成同一统计对象。

- 执行的修正：
  - 修改 [paper/sections/4_results.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/4_results.tex)
  - 把这句：
    - `The utility delta between S2-only and S1-only is 0.016 ...`
  - 改成更保守且不冲突的表述：
    - `The corresponding bootstrap comparisons point in the same direction but do not justify a large-effect claim at this scale...`

- 重编命令：
```powershell
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
& 'C:\Users\Administrator\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe' -interaction=nonstopmode -halt-on-error main.tex
```

- 结果：
  - 最终 PDF 重新生成成功：`paper/main.pdf`
  - 更新时间：`2026-03-30 23:49:51 +08:00` 后
  - 只剩轻微 `Underfull \hbox` / `Underfull \vbox`，无缺图、缺 bib、未定义引用或编译失败

- 解释：
  - 这次补丁不改变论文主结论，只是把正文统计口径统一到更安全的 paper-grade 说法。
