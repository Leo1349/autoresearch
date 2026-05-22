# L32 Pilot Summary

日期：2026-03-24

## 1. 实验设置

- 远程机器：`RTX 4090 24GB x1`
- 模型：`Qwen/Qwen2.5-7B-Instruct`
- 预算：`B0/B1/B2`
- 环境：
  - `S1`
  - `S2`
  - `T1`
  - `T2`
- 每个环境样本数：`32`
- parser 口径：
  - 已通过 [check_parser_regressions.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/check_parser_regressions.py)
  - 本轮结果不再需要额外 offline repair

## 2. 环境级结果

### `S1`

- `oracle_budget_rate`
  - `b0 = 0.9375`
  - `b2 = 0.0625`
- `utility_mean_by_budget`
  - `b0 = 0.150`
  - `b1 = 0.068`
  - `b2 = -0.168`

结论：
- `S1` 在 `limit=32` 下更明确地收敛成低预算主导环境。
- `b1` 偶尔有帮助，但平均上不如 `b0`。

### `S2`

- `oracle_budget_rate`
  - `b0 = 0.4063`
  - `b1 = 0.3125`
  - `b2 = 0.2813`
- `utility_mean_by_budget`
  - `b0 = -0.125`
  - `b1 = 0.101`
  - `b2 = -0.058`

结论：
- `S2` 仍然是当前最有价值的环境。
- 与 `limit=8` 相比，正信号变弱了，但没有消失。
- 当前最稳的预算不是 `b2`，而是 `b1`。

### `T1`

- `oracle_budget_rate`
  - `b0 = 0.9063`
  - `b1 = 0.0625`
  - `b2 = 0.0313`
- `utility_mean_by_budget`
  - `b0 = -0.115`
  - `b1 = -0.180`
  - `b2 = -0.564`

结论：
- `T1` 在更大样本上已经基本塌成保守预算区。
- 它仍然是一个有效的 prompt-shift 环境，但更像“policy failure case”，而不是“可恢复的正收益环境”。

### `T2`

- `oracle_budget_rate`
  - `b0 = 0.9688`
  - `b2 = 0.0313`
- `utility_mean_by_budget`
  - `b0 = 0.082`
  - `b1 = -0.011`
  - `b2 = -0.399`

结论：
- `T2` 与小样本结论一致，几乎完全由 `b0` 主导。
- domain shift 这一块目前最支持“保守预算”叙事。

## 3. Router baseline

完整报告：
- [router_stub_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_router_stub_qwen_l32_qgroup_loo/router_stub_report.md)

整体结果：

| Policy | Mean Utility | Mean Regret | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: |
| `delta_ridge_b0_b1` | `0.055` | `0.083` | `148.6` | `0.781` |
| `value_ridge_b0_b1_b2` | `0.048` | `0.090` | `155.4` | `0.742` |
| `prompt_style_rule_b0_b1` | `0.038` | `0.099` | `172.6` | `0.570` |
| `always_b0` | `-0.002` | `0.139` | `126.9` | `0.805` |
| `always_b1` | `-0.006` | `0.143` | `208.8` | `0.094` |
| `always_b2` | `-0.297` | `0.434` | `578.4` | `0.102` |

边界说明：

- `environment_*` 结果更好，但依赖 environment identity，不作为 deployable 主结论。

可部署结论：

- 当前最好的 deployable baseline 是 `delta_ridge_b0_b1`。
- 新增的 `value_ridge_b0_b1_b2` 没有超过 `delta_ridge_b0_b1`。
- 这说明在当前阶段，**直接做三档 value prediction 还不如先学好保守的 `b0/b1` 切换**。

## 4. 对论文方向的影响

这轮结果对论文最重要的影响是：

1. 论文主线不应该再写成“多档复杂路由广泛有效”。
2. 当前最可靠的叙事是：
   - `S1/T2` 是保守预算区
   - `S2` 是仍存在 compute-value 的环境
   - `T1` 是 prompt-shift 下 policy drift 的失败案例
3. `b2` 目前几乎始终是高成本高风险选项，不适合作为当前主方法的核心依赖。

## 5. 下一步建议

1. **不要**立刻继续扩 `T1`。
   - `T1` 现在更适合作为 failure / robustness case。

2. **应该**优先做 `S2` 的下一阶段建模。
   - 先做 `value-only` 与 `value+risk`，重点只管 `b0/b1`
   - 先不要让主方法强依赖 `b2`

3. 之后补一个真正的 `model shift (T4)`。
   - 当前 `prompt shift` 和 `domain shift` 都有了
   - 还缺一块更像论文的第三类 shift

4. 如果还要继续用 `b2`，它更适合：
   - appendix
   - error analysis
   - or expensive fallback

一句话总结：

> `limit=32` 之后，这篇文章最像“保守预算在 shift 下更稳，而少量可预测的例外主要集中在 `S2`”。
