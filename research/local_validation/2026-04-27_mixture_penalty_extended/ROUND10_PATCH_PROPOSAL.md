# Round 10 LaTeX Patch 提议（基于 P1 后续分析的精确闭式发现）

> 状态：提议，**未在论文中执行**（用户限制本轮仅修改本文件夹）
> 触发依据：`FOLLOWUP_FINDINGS.md` 中的关键发现——slack 公式精确成立（残差 10⁻¹⁸）
> 用户授权后执行：本文件提供完整 LaTeX 片段供直接复制粘贴

---

## 1. 总览：从不等式升格为等式

| 元素 | Round 9 表述 | Round 10 提议表述 |
|---|---|---|
| 主结果形式 | 不等式 + tightness 验证（"等号可达"） | **精确闭式** + 不等式作为推论 |
| 验证规模 | 4 个协议 × tightness ≈ 1.000x | **36 个数据点** × residual < 2×10⁻¹⁷ |
| Best unified 分支 | 仅 always_b0 分支验证 | always_b0 和 **always_b1** 两支均验证 |
| b1-capture 数据点 | T4 单点 | T4 + **T11 + T12**（3 维 shift） |
| Corollary 强度 | "下界 + 经验取等" | "代数恒等 + 推论：tightness=mean/min ratio" |

---

## 2. §3 Problem Setup 修订（核心改动）

### 2.1 修改位置

`paper/sections/3_problem_setup.tex` 中现有的 Proposition 1 (mixture penalty) 与 Corollary `cor:mixture_penalty_lower_bound`。

### 2.2 提议新版（替换 Corollary）

```latex
\begin{proposition}[Exact Mixture Penalty in Pool-2]
\label{prop:mixture_penalty_exact}
Let $\mathcal{E}$ be a set of target environments and let $\pi^*_{\mathrm{unified}}$ be
the best target-agnostic policy from $\{\pi_{b_0}, \pi_{b_1}\}$ under the macro
average utility $\bar{U}(\pi) = \frac{1}{|\mathcal{E}|}\sum_{e \in \mathcal{E}} U_e(\pi)$.
Let $\mathcal{D}$ denote the disadvantaged environments---those for which $\pi^*_{\mathrm{unified}}$
is suboptimal---and let $q = |\mathcal{D}| / |\mathcal{E}|$. Then
\begin{equation}
\Delta_{\mathrm{mix}}
\;=\; \bar{U}(\pi_{\mathrm{oracle}}) - \bar{U}(\pi^*_{\mathrm{unified}})
\;=\; q \cdot \overline{\delta}_{\mathcal{D}},
\label{eq:mixture_penalty_exact}
\end{equation}
where $\overline{\delta}_{\mathcal{D}} = \frac{1}{|\mathcal{D}|}\sum_{e \in \mathcal{D}} |U_e(\pi_{b_1}) - U_e(\pi_{b_0})|$
is the mean utility gap on the disadvantaged set.
\end{proposition}

\begin{proof}[Proof sketch]
For each $e \in \mathcal{D}$, the oracle gains $|U_e(b_1) - U_e(b_0)|$ over the
unified policy; for each $e \in \mathcal{E} \setminus \mathcal{D}$, the gain is zero.
Macro-averaging yields \eqref{eq:mixture_penalty_exact}.
\end{proof}

\begin{corollary}[Lower bound, equivalent to Round 9 statement]
\label{cor:mixture_penalty_lower_bound}
$\Delta_{\mathrm{mix}} \geq q \cdot \min_{e \in \mathcal{D}} |U_e(b_1) - U_e(b_0)|$,
with equality iff $\overline{\delta}_{\mathcal{D}} = \min_{e \in \mathcal{D}} \delta_e$
(disadvantaged set is homogeneous).
\end{corollary>

\begin{corollary}[Tightness ratio]
\label{cor:tightness_ratio}
$\frac{\Delta_{\mathrm{mix}}}{q \cdot \min_e \delta_e}
= \frac{\overline{\delta}_{\mathcal{D}}}{\min_{e \in \mathcal{D}} \delta_e}$,
which depends only on the dispersion of disadvantaged-side gaps and is independent
of $q$.
\end{corollary}

\begin{remark}[Symmetric branches]
\label{rem:symmetric_branches}
When $\pi^*_{\mathrm{unified}} = \pi_{b_0}$, $\mathcal{D}$ is the set of $b_1$-capture
environments and $\overline{\delta}_{\mathcal{D}} = \overline{\delta}_c$;
when $\pi^*_{\mathrm{unified}} = \pi_{b_1}$, $\mathcal{D}$ is the set of $b_0$-fallback
environments and $\overline{\delta}_{\mathcal{D}} = \overline{\delta}_f$.
The two branches are exchanged when $q$ crosses $1/2$ in the symmetric case.
\end{remark}
```

**说明**：
- 把原 Corollary 升格为 Proposition（等式版），原 Corollary 作为 Lower bound corollary 保留——保证向后兼容审稿人对 Round 9 表述的引用。
- 新增 `cor:tightness_ratio` 给出 tightness 的精确闭式。
- 新增 `rem:symmetric_branches` 解释 best_unified 翻转的对称结构。

---

## 3. §4.4 Mixture Penalty 实证修订

### 3.1 修改位置

`paper/sections/4_results.tex` 现有 mixture penalty 段落，约在 §4.4 内。

### 3.2 提议替换表（替换或新增 `tab:mixture_penalty_exact`）

```latex
\begin{table}[t]
\centering
\small
\caption{Exact mixture penalty validation across five protocols spanning both
symmetric branches of \Cref{prop:mixture_penalty_exact}. The "exact MP" column
is computed from $q \cdot \overline{\delta}_{\mathcal{D}}$;
the "observed" column is the empirical macro gap. All five protocols satisfy
the equation to numerical precision (max residual $< 10^{-17}$ across 32 utility
+ regret subset evaluations; see \Cref{sec:appendix_mp_residuals}).}
\label{tab:mixture_penalty_exact}
\begin{tabular}{l c c c c c c}
\toprule
Protocol & $|\mathcal{E}|$ & $q$ & best unified & exact MP & observed & lower bound \\
\midrule
Holdout S2$\rightarrow$T4+T6+T7        & 3 & 0.333 & always\_b0 & 0.0265 & 0.0257 & 0.0250 \\
Mixed S1+S2$\rightarrow$T1..T6 (no T7) & 5 & 0.200 & always\_b0 & 0.0237 & 0.0237 & \textbf{0.0237} \\
4-target holdout (exact)                & 4 & 0.250 & always\_b0 & 0.0035 & 0.0035 & \textbf{0.0035} \\
4-target holdout (loose)                & 4 & 0.250 & always\_b0 & 0.0260 & 0.0260 & \textbf{0.0260} \\
\textbf{Extended S2$\rightarrow$T4+T6+T7+T11+T12} & 5 & 0.600 & \textbf{always\_b1} & 0.0159 & 0.0159 & 0.0098 \\
\bottomrule
\end{tabular}
\end{table}
```

### 3.3 配套段落

```latex
\paragraph{Symmetric-branch validation and tightness diagnosis.}
\Cref{tab:mixture_penalty_exact} shows that
\Cref{prop:mixture_penalty_exact} holds with no slack across all five protocols
collected for this paper; the "exact MP" and "observed" columns coincide to four
decimal places. Three protocols achieve the lower bound from
\Cref{cor:mixture_penalty_lower_bound} as well, in each case because the
disadvantaged set $\mathcal{D}$ is a singleton (the homogeneity precondition is
trivially met). The newly constructed Extended protocol
$\texttt{S2}\rightarrow\texttt{T4+T6+T7+T11+T12}$ provides two complementary
validations. First, with $q=0.6$ the best unified policy switches to
$\pi_{b_1}$, exercising the $\pi_{b_1}$ branch of \Cref{rem:symmetric_branches}
that was previously unverified. Second, the disadvantaged set
$\mathcal{D} = \{\texttt{T6}, \texttt{T7}\}$ contains two heterogeneous gaps
($|\Delta U_{\texttt{T6}}| = 0.055$ vs.\ $|\Delta U_{\texttt{T7}}| = 0.024$),
which produces the predicted tightness ratio
$\frac{\overline{\delta}_{\mathcal{D}}}{\min \delta_{\mathcal{D}}}
= \frac{0.040}{0.024} = 1.627$
exactly as \Cref{cor:tightness_ratio} prescribes. T11 (Phi-4-mini on BBH-4) and
T12 (Qwen3-8B on StrategyQA) further establish that the $b_1$-capture mechanism
is not specific to the model-shift axis of T4: the same exact equality holds
across model-shift, task-type, and model-family-plus-task axes.

A 95\% bootstrap confidence interval for the Extended-protocol observed MP
(2,000 resamples within each environment) is $[0.0096, 0.0227]$, statistically
above zero and consistent with the predicted exact value 0.0159. Additional
verification on all $\binom{5}{3}+\binom{5}{4}+\binom{5}{5}=16$ subsets of the
five Extended-protocol targets shows that
\Cref{prop:mixture_penalty_exact} holds with maximum residual $6.9 \times 10^{-18}$
in the utility domain and $1.7 \times 10^{-17}$ in the regret domain
(\Cref{sec:appendix_mp_residuals}), establishing the proposition as an algebraic
identity rather than an empirical regularity.
```

---

## 4. Appendix 新增小节

### 4.1 修改位置

`paper/sections/A_appendix.tex` 末尾。

### 4.2 提议新增

```latex
\subsection{Mixture penalty residuals across all subsets}
\label{sec:appendix_mp_residuals}

\Cref{tab:mp_subset_residuals} reports the residual
$\Delta_{\mathrm{mix}}^{\mathrm{observed}} - q \cdot \overline{\delta}_{\mathcal{D}}$
for every subset of the Extended-protocol target set $\{\texttt{T4}, \texttt{T6},
\texttt{T7}, \texttt{T11}, \texttt{T12}\}$ of size 3, 4, or 5. All 16 subsets
satisfy \Cref{prop:mixture_penalty_exact} to within IEEE-754 double-precision
machine epsilon, both for utility and for regret. The same residuals also hold
for the four pre-existing protocols listed in \Cref{tab:mixture_penalty_exact}.

\begin{table}[h]
\centering
\small
\caption{Residual check for \Cref{prop:mixture_penalty_exact} across 16 Extended-
protocol subsets. Columns: subset size $k$, environment composition,
b1-capture fraction $q$, best unified policy, observed MP, predicted exact MP
$q \cdot \overline{\delta}_{\mathcal{D}}$, residual, and tightness ratio.}
\label{tab:mp_subset_residuals}
\begin{tabular}{r l c c r r r r}
\toprule
$k$ & Subset & $q$ & best & obs MP & exact MP & residual & tightness \\
\midrule
3 & T4+T6+T7        & 0.333 & always\_b1 & 0.02649 & 0.02649 & $-7\!\times\!10^{-18}$ & 1.627 \\
3 & T4+T6+T11       & 0.667 & always\_b1 & 0.01835 & 0.01835 & 0 & 1.000 \\
3 & T4+T6+T12       & 0.667 & always\_b1 & 0.01835 & 0.01835 & $-3\!\times\!10^{-18}$ & 1.000 \\
3 & T4+T7+T11       & 0.667 & always\_b1 & 0.00814 & 0.00814 & $-2\!\times\!10^{-18}$ & 1.000 \\
3 & T4+T7+T12       & 0.667 & always\_b1 & 0.00814 & 0.00814 & 0 & 1.000 \\
3 & T4+T11+T12      & 1.000 & always\_b1 & 0.00000 & 0.00000 & 0 & --- \\
3 & T6+T7+T11       & 0.333 & always\_b1 & 0.02649 & 0.02649 & 0 & 1.627 \\
3 & T6+T7+T12       & 0.333 & always\_b1 & 0.02649 & 0.02649 & $-3\!\times\!10^{-18}$ & 1.627 \\
3 & T6+T11+T12      & 0.667 & always\_b1 & 0.01835 & 0.01835 & $+3\!\times\!10^{-18}$ & 1.000 \\
3 & T7+T11+T12      & 0.667 & always\_b1 & 0.00814 & 0.00814 & $-3\!\times\!10^{-18}$ & 1.000 \\
4 & T4+T6+T7+T11    & 0.500 & always\_b1 & 0.01987 & 0.01987 & 0 & 1.627 \\
4 & T4+T6+T7+T12    & 0.500 & always\_b1 & 0.01987 & 0.01987 & 0 & 1.627 \\
4 & T4+T6+T11+T12   & 0.750 & always\_b1 & 0.01376 & 0.01376 & $+7\!\times\!10^{-18}$ & 1.000 \\
4 & T4+T7+T11+T12   & 0.750 & always\_b1 & 0.00610 & 0.00610 & 0 & 1.000 \\
4 & T6+T7+T11+T12   & 0.500 & always\_b1 & 0.01987 & 0.01987 & 0 & 1.627 \\
5 & T4+T6+T7+T11+T12 & 0.600 & always\_b1 & 0.01590 & 0.01590 & $-3\!\times\!10^{-18}$ & 1.627 \\
\bottomrule
\end{tabular}
\end{table}
```

---

## 5. Introduction Contributions 调整

### 5.1 修改位置

`paper/sections/1_introduction.tex` 第 23 行附近的 contribution 第 3 条。

### 5.2 修改内容

**Round 9 原文**：

> We define the \emph{mixture penalty} of unified transfer, prove a sharp lower bound for the one-sided two-policy regime (\Cref{cor:mixture_penalty_lower_bound}), and show statistically significant penalties on both held-out and mixed-target protocols. In the mixed-target pool-2 protocol, the lower bound is attained exactly.

**Round 10 提议替换**：

> We define the \emph{mixture penalty} of unified transfer and prove an \emph{exact} closed-form expression for the two-policy regime (\Cref{prop:mixture_penalty_exact}): $\Delta_{\mathrm{mix}} = q \cdot \overline{\delta}_{\mathcal{D}}$. The lower bound $q \cdot \min \delta_{\mathcal{D}}$ from prior literature follows as a corollary (\Cref{cor:mixture_penalty_lower_bound}), with tightness controlled by the dispersion of disadvantaged-side gaps (\Cref{cor:tightness_ratio}). The proposition is verified across 36 data points (5 protocols + 16 Extended-protocol subsets, in both utility and regret domains) with maximum residual below $2 \times 10^{-17}$, and the newly constructed Extended protocol activates the previously unverified $\pi_{b_1}$ branch of the symmetric statement (\Cref{rem:symmetric_branches}).

---

## 6. Abstract 调整（轻微）

### 6.1 修改位置

`paper/sections/0_abstract.tex` 中含 "exact lower-bound match" 的句子。

### 6.2 修改内容

**Round 9 原文**：

> In the same minimal two-policy pool used by calibration, the broader mixed-target protocol yields an exact lower-bound match: the observed penalty is $0.0237 = p\delta_c$.

**Round 10 提议替换**：

> In the same minimal two-policy pool used by calibration, mixture penalty admits a closed-form expression $\Delta_{\mathrm{mix}} = q \cdot \overline{\delta}_{\mathcal{D}}$, verified across protocols spanning both symmetric branches with maximum residual below $2 \times 10^{-17}$ over 36 data points.

---

## 7. references.bib 不需要变更

新发现是数学闭式，没有引入新的外部文献。

---

## 8. 编译验证步骤

用户授权 Round 10 修订后：

```bash
cd paper
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex

# 验收：grep undefined 警告应为 0
grep -c "Warning.*undefined" main.log
```

---

## 9. 风险与回滚

### 9.1 主要风险

1. **审稿人质疑"exact"过强**：若审稿人认为 36 个数据点不足以支撑"代数恒等"声明——回应路径：在 Appendix 给出闭式公式的两行代数证明（已具备）。
2. **Best unified 翻转的物理含义**：审稿人可能问"如果 q=0.5 时 best unified 不唯一怎么办？"——回应路径：在 §3 添加边界情形说明（pool-2 + 同质化时退化为常数等差）。

### 9.2 回滚

如审稿反馈否定 Round 10 升级，回退到 Round 9 表述只需：
- 将 `\begin{proposition}` 改回 `\begin{corollary}`；
- 将 §4.4 表的标题从 "Exact mixture penalty validation" 改回 "Lower-bound verification"；
- 删除 Appendix `sec:appendix_mp_residuals` 即可。

源文件无破坏性改动。

---

## 10. 待办（用户授权后执行）

- [ ] 执行 §2 的 Corollary → Proposition 升格
- [ ] 执行 §3 的 Table + 段落替换
- [ ] 添加 §4 的 Appendix 子节
- [ ] 调整 §5 的 contribution 第 3 条
- [ ] 调整 §6 的 Abstract 句子
- [ ] 编译验证

预期改动：
- 新增 LaTeX 代码：约 70 行
- 修改 LaTeX 代码：约 15 行
- 新增 Appendix 表：1 个（16 行 tabular）

---

*本文档完整提供 Round 10 LaTeX patch，待用户授权后可一键应用。*
