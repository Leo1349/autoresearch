# Vote-Based Rerun Comparison

> 更新说明：这份文档记录的是“fresh vote rerun 但尚未做 parser repair”时的中间结论。由于随后确认 parser 会把 `Step 1`/中间值/`The correct answer is ...` 误当答案，这里的主结论已经被新版复盘文档替代。请以 [parser_repair_reanalysis_2026-03-24.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/parser_repair_reanalysis_2026-03-24.md) 为准。

日期：2026-03-24

## 1. 环境级对比

| Environment | 旧口径结论 | 新 vote-based 结论 | 变化解释 |
| --- | --- | --- | --- |
| `S1` | `b1` 略优于 `b0`，`b2` 有一部分 oracle 质量 | `b0` 明显最佳，`oracle_budget_rate(b0)=0.875` | 旧 `b2` 选择里存在 first-parseable 偏差；修正后 `S1` 更像低预算可解任务 |
| `S2` | 是最强正信号，`b1` utility 最好 | 三档预算全部错误，且 `b0` 是全部 oracle | 旧口径下 `S2` 的“短 CoT 有益”信号未复现 |
| `T1` | prompt shift 下 `b1` 仍有部分价值 | 三档预算全部错误，且 `b0` 是全部 oracle | 旧口径下 `T1` 的局部正信号未复现 |
| `T2` | `b0` 为全部 oracle | 仍以 `b0` 为主，`oracle_budget_rate(b0)=0.875` | domain-shift 的“保守预算”判断基本不变 |

## 2. 关键数值对比

### S1

- 旧：
  - `utility_mean_by_budget`: `b0=-0.103`, `b1=-0.050`, `b2=-0.169`
  - `oracle_budget_rate`: `b0=0.625`, `b1=0.125`, `b2=0.250`
- 新：
  - `utility_mean_by_budget`: `b0=0.147`, `b1=0.075`, `b2=-0.169`
  - `oracle_budget_rate`: `b0=0.875`, `b1=0.000`, `b2=0.125`

### S2

- 旧：
  - `utility_mean_by_budget`: `b0=0.001`, `b1=0.298`, `b2=0.062`
  - `accuracy_mean_by_budget`: `b0=0.125`, `b1=0.500`, `b2=0.625`
  - `oracle_budget_rate`: `b0=0.500`, `b1=0.375`, `b2=0.125`
- 新：
  - `utility_mean_by_budget`: `b0=-0.124`, `b1=-0.202`, `b2=-0.564`
  - `accuracy_mean_by_budget`: `b0=0.000`, `b1=0.000`, `b2=0.000`
  - `oracle_budget_rate`: `b0=1.000`, `b1=0.000`, `b2=0.000`

### T1

- 旧：
  - `utility_mean_by_budget`: `b0=-0.021`, `b1=0.009`, `b2=-0.501`
  - `accuracy_mean_by_budget`: `b0=0.125`, `b1=0.250`, `b2=0.125`
  - `oracle_budget_rate`: `b0=0.750`, `b1=0.250`, `b2=0.000`
- 新：
  - `utility_mean_by_budget`: `b0=-0.146`, `b1=-0.242`, `b2=-0.626`
  - `accuracy_mean_by_budget`: `b0=0.000`, `b1=0.000`, `b2=0.000`
  - `oracle_budget_rate`: `b0=1.000`, `b1=0.000`, `b2=0.000`

### T2

- 旧：
  - `utility_mean_by_budget`: `b0=0.107`, `b1=0.011`, `b2=-0.498`
  - `oracle_budget_rate`: `b0=1.000`, `b1=0.000`, `b2=0.000`
- 新：
  - `utility_mean_by_budget`: `b0=0.107`, `b1=0.011`, `b2=-0.373`
  - `oracle_budget_rate`: `b0=0.875`, `b1=0.000`, `b2=0.125`

## 3. Fresh Router Baseline

新的 router baseline 只使用新的 `*_vote.labels.jsonl`，结果在：
- [router_stub_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_router_stub_qwen_vote_qgroup_loo/router_stub_report.md)
- [router_stub_summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_router_stub_qwen_vote_qgroup_loo/router_stub_summary.json)

整体结果：

- `always_b0`
  - `mean_utility = -0.004`
  - `mean_regret = 0.033`
  - `mean_cost = 128.6`
  - `oracle_match_rate = 0.938`
- `delta_ridge_b0_b1`
  - 与 `always_b0` 持平
  - 说明在当前 32 个样本上，ridge 学到的最优策略就是“几乎总选 b0”
- `prompt_style_rule_b0_b1`
  - `mean_utility = -0.047`
  - `mean_regret = 0.076`
  - 明显弱于 `always_b0`
- `always_b2`
  - `mean_utility = -0.433`
  - `mean_regret = 0.462`
  - 仍然是成本最高、utility 最差的策略之一

## 4. 当前判断

1. 修正 `b2` 选择逻辑后，之前最强的正信号没有稳定复现。
2. 当前这 32 个 pilot 更支持“低预算主导”，而不是“需要学习复杂 routing”。
3. 这不等于研究方向完全失效，但说明：
   - 现有 pilot 样本太小
   - 当前 Qwen 7B + 这组 prompt/budget 组合下，`value-of-compute` 的结构性差异没有先前看起来那么强
4. 后续如果继续推进，优先级应是：
   - 扩大样本
   - 重新检查 `S2/T1` prompt 设计
   - 引入更稳定的 backbone 或更强 budget ladder
