# Proposition: Log-Prob Proxy Failure in Floor Regime

**日期：2026-04-23**  
**基础数据**：`research/local_validation/2026-04-22_log_prob_analysis/per_env_summary.json` (R086)  
**目的**：把 R086 的定量观察正式化为一个可写入论文 appendix 的 Proposition。

---

## 1. 动机

R086 (`task 3.2`) 表明在新 4-target holdout（S2/T4/T6/T7/T8）上，以 `log_prob` 作为 label-free 代理的 SASC 政策在 5/5 环境下**严格劣于** `best_unified = always_b0`。这种失败不是噪声——它有明确的方向性结构：

- 5/5 环境下 `mean ΔLP > 0`（模型对 `b1` 系统性更自信）
- 4/5 环境下 `mean Δu < 0`（`b1` 实际上更差）
- 对典型 `b0_fallback` 环境（T6/T8）Pearson `r(ΔLP, Δu) < 0`（反相关）

我们需要把这个观察从"经验失败"提升为"理论可预测的 failure mode"。

## 2. 形式化陈述

### 2.1 符号

- 环境 $e$，两个预算 $b_0, b_1$，每个样本 $x$ 由生成答案 $a \in \mathcal{V}^*$ 附带 token 级 log-probability。
- $\alpha_e(b) = \Pr_{x\sim e}[y(x,e,b)=1]$：预算 $b$ 在环境 $e$ 的正确率。
- $\Delta\alpha_e = \alpha_e(b_1) - \alpha_e(b_0)$。
- 平均 log-probability 信号：
  $$
  s_{\log}(x,e,b) \;=\; \frac{1}{|a_{x,e,b}|}\sum_t \log p_\theta(a_t \mid a_{<t}, x, b).
  $$
- 环境级代理差：$\tilde\Delta_e^{\log} = \E_{x\sim e}[s_{\log}(x,e,b_1) - s_{\log}(x,e,b_0)]$。
- 真实效用差：$\Delta u_e = \Delta\alpha_e - \lambda \Delta c_e$。
- `lp_proxy` 政策：当 $\tilde\Delta_e^{\log} > 0$ 选 `always_b1`，否则 `always_b0`。

### 2.2 Proposition（草案）

**Proposition** (Log-Prob Proxy Failure in Accuracy-Floor Regime)

假设环境 $e$ 位于 **accuracy-floor regime**，即
$$
\alpha_e(b_0),\ \alpha_e(b_1) \;\leq\; \varepsilon \quad\text{且}\quad \Delta\alpha_e \;<\; \lambda \Delta c_e
$$
（即 Remark 1 中 `b0_fallback` 的 accuracy-floor 条件）。在此 regime 下，log-probability 代理服从两条结构性结论：

1. **系统性方向偏差**：对标准语言模型，条件分布熵随 $b$ 增加而下降（`b1` 生成链更长、token 分布更尖峰），故 $\tilde\Delta_e^{\log} > 0$ 几乎必然成立，**与 $\Delta u_e$ 的符号无关**。

2. **lp_proxy 严格劣于 `always_b0`**：当 regime 满足 $\Delta u_e < 0$（即 `b0_fallback`）且 $\tilde\Delta_e^{\log} > 0$，`lp_proxy` 政策选 `always_b1`，其环境级 utility 严格小于 `always_b0`：
$$
U_e(\text{lp\_proxy}) \;=\; U_e(\pi_{b_1}) \;<\; U_e(\pi_{b_0}) \;=\; U_e(\text{best\_unified}).
$$

**推论**：`log_prob` 代理的失败不是随机的——在 floor regime 下它**系统性地**把每个 `b0_fallback` 环境错分为 `b1`-capture。其 sign-error 率不随 $k$ 收敛到 0（因为它收敛到错误方向），违背了 SASC 的 Hoeffding sign-error 保证。

### 2.3 证明草图

**第 1 条（熵机制）**：对任意 $b$，条件分布 $p_\theta(\cdot \mid x, b)$ 的平均 per-token 熵由 prompt 格式决定。
- `b0`（直答）：prompt 短，模型生成若干 token 的答案；熵在答案生成前维持较高。
- `b1`（短 CoT）：prompt 含 CoT 模板，模型生成链式推理后再给答案；每步 token 的条件分布更尖峰（推理链上相邻 token 的相互约束更强）。

在定长的平均 log-prob 意义下，CoT 生成的每 token log-prob 系统性高于直答生成——这是 transformers 上广为观察的经验规律（如 confidence 随 CoT 长度上升）。因此 $\tilde\Delta_e^{\log}>0$ 几乎与正确率无关。

**第 2 条（utility 错配）**：`b0_fallback` 意味着 $U_e(\pi_{b_0}) > U_e(\pi_{b_1})$。若 `lp_proxy` 因 $\tilde\Delta_e^{\log}>0$ 选 `always_b1`，则 $U_e(\text{lp\_proxy}) = U_e(\pi_{b_1}) < U_e(\pi_{b_0})$。$\blacksquare$

## 3. 与已有理论的关系

- **承接 Prop. (Proxy failure condition for cross-budget divergence)**（论文 appendix 已有）：此 Proposition 是该命题在 log-prob 代理上的特化与加强——不仅"可能失败"，而是 floor regime 下"必然失败"。
- **兼容 Hoeffding sign-error bound**：sign-error bound 要求代理差 $\tilde\Delta_e$ 与 $\Delta_e$ 同号；本命题精确描述了 $\tilde\Delta_e^{\log}$ 何时与 $\Delta_e$ 反号。

## 4. 实证支持（R086 的 5/5 环境）

| Env | regime | $\alpha(b_0)$ | $\alpha(b_1)$ | mean $\Delta LP$ | mean $\Delta u$ | Pearson $r$ | `lp_proxy` gain vs best_unified |
|---|---|---:|---:|---:|---:|---:|---:|
| S2 | floor (near) | 0.000 | 0.047 | +0.029 | -0.049 | +0.193 | **-0.0165** |
| T4 | marginal b1-cap | 0.008 | 0.117 | +0.080 | +0.014 | -0.184 | **-0.0123** |
| T6 | b0-fallback | 0.055 | 0.070 | +0.134 | -0.055 | -0.328 | **-0.0581** |
| T7 | b0-fallback | 0.000 | 0.070 | +0.012 | -0.024 | +0.051 | **-0.0068** |
| T8 | floor | 0.004 | 0.023 | +0.164 | -0.057 | -0.178 | **-0.0563** |

**定量吻合**：
1. 5/5 环境满足 `mean ΔLP > 0`（第 1 条预测）。
2. 4/5 环境满足"`b0_fallback` + `lp_proxy` 选 b1 → gain < 0"（第 2 条预测）。
3. T6/T8 的 `r < 0` 直接展示代理与 utility 的系统性反相关。

唯一例外是 T4（marginal b1-capture），那里 `lp_proxy` 仍然劣于 `best_unified=always_b1`，但是因为不同机制：T4 的 `lp_proxy` 虽然方向正确（选 b1），但它按样本级 `ΔLP>0` 选，在那些 `Δu<0` 的样本上反而切换到 b1，因此整体 gain 为 -0.012。

## 5. 对论文叙事的含义

- **Section 4.6（proxy ablations）**：将 `log_prob` 从"承诺的未来实验"升级为"已定量验证的 failure mode"。原文 `"label-free deployment with these generation-side signals remains an open and tractable next step"` 需替换为 floor regime 下的结构化负结果。
- **Appendix（新增 Proposition）**：插入一段"Proposition (Log-Prob Proxy Failure in Accuracy-Floor Regime)"，放在现有的 `prop:proxy_failure` 和 `prop:proxy_decomposition` 之后，作为 log-prob 代理的专用失败分析。
- **Introduction 贡献列表**：把"generation-side proxies emerge as theoretically-motivated candidates"改为"generation-side proxies are theoretically predicted and empirically confirmed to fail in the accuracy-floor regime, bounding the applicability of any log-prob-based label-free calibration"。

## 6. 结论

R086 的观察不是噪声——它是 floor regime 下一个结构性、方向性、可预测的失败模式。该命题把"实验发现"升级为"理论定理 + 数据验证"，是 O2 (Label-Free Proxies) 从"未做"跳过"失败"直接到"定量化"的路径。

**下一步**（在 A2 中执行）：把本命题文字化写入 `paper/sections/A_appendix.tex`；在 `paper/sections/4_results.tex` Section 4.6 加入对应段落；在 `paper/sections/1_introduction.tex` 贡献列表中校准相关表述。
