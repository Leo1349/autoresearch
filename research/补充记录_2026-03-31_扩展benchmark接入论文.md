# 补充记录：扩展 benchmark 接入论文（2026-03-31）

## 1. 目标

将本轮新增的 broad benchmark 结果正式接入论文，但不改变主叙事。

约束：

- 不把 broad benchmark 写成新的主发现。
- 不回到“统一 router 全面赢”的旧口径。
- 只把它作为外部扩展验证，验证主线是否在更广的数据集和模型家族上继续成立。

## 2. 这轮改动了哪些论文文件

- [paper/sections/1_introduction.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/1_introduction.tex)
- [paper/sections/4_results.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/4_results.tex)
- [paper/sections/5_conclusion.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/5_conclusion.tex)
- [paper/sections/A_appendix.tex](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/sections/A_appendix.tex)

## 3. 具体改动

### 3.1 Introduction

- 增加了一句对 external broad benchmark 的定位：
  - broad benchmark 只作为外部扩展验证
  - 结论是 tiny calibration 在宏观平均上更强，但 case winner 仍然会翻转
- 在 `Contributions` 中新增一条：
  - 我们在五个数据集和三个 open-access model family 上验证了同样的结构性故事

### 3.2 Results

新增了一个小节：

- `External validation on broader datasets and model families`

并新增一张正文小表：

- `Table broad_benchmark_summary`

这张表只报告 broad benchmark 的宏观平均：

- `Utility`
- `Regret`
- `Fallback-Safe`
- `Capture-Rate`

对应方法：

- `Direct`
- `Short-CoT`
- `High-Compute`
- `Difficulty Router`
- `Unified Value Transfer`
- `Ours: Tiny Calibration`

这样做的原因是：

- 主文只需要读者快速看出 broad benchmark 上的总趋势
- 不需要把 `Dataset × Method × Model` 的完整大表塞回正文

正文新增的结论口径是：

- broad benchmark 继续否定“统一 target-agnostic policy 是万能的”
- `Tiny Calibration` 在 15 个 `dataset × model` case 上取得最好的宏观平均 `utility / regret`
- 但 case-level winner 仍然会在 `Direct` 和 `Short-CoT` 之间切换

### 3.3 Conclusion

- 在主结论里补了一句：
  - broad benchmark 也支持同样的结构性结论
- 修改 `Limitations`：
  - 不再说“主要是 arithmetic reasoning benchmarks”
  - 明确说明 broad benchmark 已经扩展到 `StrategyQA / CommonsenseQA / BBH-4`
  - 同时交代 `Gemma / Llama` 因 gated access 没有进入主 broad benchmark

### 3.4 Appendix

新增了一个 appendix 小节：

- `Broad benchmark extension`

里面有两张表：

1. `broad_macro_by_model`
   - 展示 `Qwen / Mistral / Phi` 三个模型家族上的方法宏观平均
   - 每个单元格为 `utility / regret`

2. `broad_full`
   - 完整的 `Dataset × Method × Model` 表
   - 覆盖：
     - `gsm8k`
     - `math500`
     - `strategyqa`
     - `commonsenseqa`
     - `bbh4`
   - 覆盖模型：
     - `Qwen2.5-7B`
     - `Mistral-7B-v0.3`
     - `Phi-3.5-mini`

同时在 caption 里明确写了：

- `Gemma-2-9B` 和 `Llama-3.1-8B` 曾被尝试
- 但由于 gated access，不在这张正式 broad benchmark 表里

## 4. 编译验证

本轮重新运行了：

```powershell
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

结果：

- [paper/main.pdf](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/paper/main.pdf) 编译成功
- 无缺图
- 无未定义 citation
- 无未定义 cross-reference
- 当前仅剩轻微 `Underfull \hbox / \vbox`

## 5. 当前论文口径

经过这轮接入后，论文口径进一步稳定为：

- 主文：
  - `source-target structure matters`
  - `mixture penalty is real`
  - `tiny calibration beats target-agnostic transfer in the intended comparison class`
- broad benchmark：
  - 是外部扩展验证
  - 不是新的主协议
  - 用来证明主结论不会只停留在原八环境里

## 6. 这轮之后最合理的下一步

从论文推进角度看，这轮之后最合理的工作是：

1. 对 broad benchmark 小节再做一轮 prose polish
2. 把附录大表和正文小表之间的引用再压紧一些
3. 做一次 submission-style paper review，而不是继续加新实验
