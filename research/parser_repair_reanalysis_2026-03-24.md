# Parser Repair Reanalysis

日期：2026-03-24

这份文档**替代**此前仅基于 fresh vote labels 的结论。那一版结论被 parser 污染：`Step 1`、中间值、以及 `The correct answer is ...` 这类显式更正语句没有被正确优先处理，导致 `S2/T1` 的预算信号被压扁。

## 1. 修复范围

- 在 [numeric.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/parsers/numeric.py) 中把显式答案 span 提到最前，统一支持：
  - `The answer is ...`
  - `The final answer is ...`
  - `The correct answer is ...`
- step-like 行现在不会再被当成数值 fallback 或文本 answer key：
  - `Step 1: ...`
  - `1. ...`
- 新增离线修复脚本 [repair_run_jsonl.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/repair_run_jsonl.py)，直接基于 raw JSONL 和 `metadata.candidate_texts` 重算：
  - `parsed_target`
  - `parsed_prediction`
  - `correct`
  - `utility`
  - `b2` 的投票选择字段
  - `oracle_budget`
  - `regret`

## 2. 失败模式

1. `Step 1` 中间值覆盖显式最终答案。
   - 例子：`eco_gsm8k_short_cot:1`
   - 原始 completion 结尾明确是 `The answer is 3.`
   - 旧解析却把首个中间值 `2` 当答案

2. structured CoT 被步骤编号直接污染。
   - 例子：`eco_gsm8k_structured_cot:1`
   - completion 里多次出现 `Step 1.`、`Step 2.`，旧解析直接落到 `1`

3. “更正答案”语句没有压过前文数字。
   - 例子：`eco_gsm8k_direct:2`
   - 输出里有 `The correct answer is 90000.`
   - 旧解析仍落到前面的 `270000` 或后文截断数字

## 3. 环境级对比

| Env | Fresh vote 旧结论 | 修复后结论 | 变化解释 |
| --- | --- | --- | --- |
| `S1` | `b0` 主导，`oracle_budget_rate(b0)=0.875` | `b0` 完全主导，`oracle_budget_rate(b0)=1.0` | `S1` 现在更像真正的低预算可解环境 |
| `S2` | 三档预算全部失真，`b0` 为全部 oracle | `b1/b2` 信号恢复，`oracle_budget_rate(b1)=0.375`, `oracle_budget_rate(b2)=0.375` | 之前的“短 CoT 无益”主要是 parser 假象 |
| `T1` | 三档预算全部失真，`b0` 为全部 oracle | `b1` 有小幅正收益，`oracle_budget_rate(b1)=0.25` | prompt shift 仍让高预算不稳定，但不是“所有多想都没用” |
| `T2` | `b0` 主导 | `b0` 仍主导 | MATH-500 这批样本没有被 parser 显著污染 |

### 3.1 数值表

| Env | `b0` utility | `b1` utility | `b2` utility | `oracle_budget_rate` |
| --- | ---: | ---: | ---: | --- |
| `S1` repaired | `0.147` | `-0.050` | `-0.294` | `b0=1.000` |
| `S2` repaired | `-0.124` | `0.173` | `0.062` | `b0=0.250, b1=0.375, b2=0.375` |
| `T1` repaired | `-0.021` | `0.009` | `-0.501` | `b0=0.750, b1=0.250` |
| `T2` repaired | `0.107` | `0.011` | `-0.373` | `b0=0.875, b2=0.125` |

## 4. Router 基线对比

先说边界：

- `environment_*` 依赖 environment identity，只能当乐观 context baseline。
- 真正可部署的 prompt-only router，当前只看：
  - `prompt_style_rule_b0_b1`
  - `delta_ridge_b0_b1`

### 4.1 旧结论 vs 修复后

| Setting | 旧 fresh-vote 结论 | 修复后结论 |
| --- | --- | --- |
| Overall best deployable prompt-only policy | `always_b0` / `delta_ridge_b0_b1` 持平 | `prompt_style_rule_b0_b1` 最好 |
| `always_b0` utility | `-0.004` | `0.028` |
| `prompt_style_rule_b0_b1` utility | `-0.047` | `0.109` |
| `delta_ridge_b0_b1` utility | `-0.004` | `0.027` |

### 4.2 修复后 router 结论

- optimistic context baseline 最好的是 `environment_prompt_bucket`
  - `mean_utility = 0.202`
  - `mean_regret = 0.035`
  - 但它**不能**当 deployable 主结论
- 可部署的 prompt-only router 里，当前最好的是 `prompt_style_rule_b0_b1`
  - `mean_utility = 0.109`
  - `mean_regret = 0.128`
  - `oracle_match_rate = 0.625`
- `delta_ridge_b0_b1` 在修复后没有跑赢 rule
  - `mean_utility = 0.027`
  - 与 `always_b0 = 0.028` 基本持平

## 5. 结论

1. **必须把 parser 当成实验变量处理。**
   - 这轮最大的教训不是“router 不稳”，而是“parser 污染会直接改写 budget story”。

2. **当前最稳定的环境是 `S1/T2 -> b0`，最值得继续深挖的是 `S2`。**
   - `S2` 修复后重新出现了真正的 compute-value 差异。

3. **`T1` 仍然是有效的 prompt-shift 环境，但强信号只剩 `b1` 的局部收益。**
   - 这更符合“shift-aware budget allocation”叙事，而不是“高预算普遍更强”。

4. **第一版 prompt-only router 仍然成立，但现在最可信的是 rule-based router，而不是 ridge。**
   - 说明在样本很少时，简单先验比脆弱拟合更稳。

## 6. 下一步

1. 在 `S2/T1` 上扩样本，把修复后的 parser 口径推进到 `limit=32` 或更高的小规模 pilot。
2. 只在 repaired labels 上继续做 router 迭代，不再使用未修复的 fresh vote 结论。
3. 在下一轮远程实验前，把 parser 回归检查写成固定脚本，避免再次出现“结果先出来、parser 后发现有问题”的情况。
