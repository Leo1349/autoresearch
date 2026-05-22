# Source-Target 方法实验总结 2026-03-24

## 1. 目的

从 exploratory baseline 过渡到更正式的论文协议：

- 训练只使用 source environments
- 冻结 policy
- 在 target environments 上直接评测

当前主协议：

- train: `S1 + S2`
- test: `T1 + T2`
- supporting hold-out: `T4`

## 2. 新增方法接口

本轮新增：

- [run_source_target_router.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_source_target_router.py)
  - 固定 source-target 训练/测试协议
  - 输出 `predictions / summary / report`
- [stub.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/stub.py)
  - `GroupRobustValueRiskFallbackRouter`
  - `DeltaThresholdRouter`
  - `GroupRobustDeltaThresholdRouter`

## 3. 主协议结果：`train S1+S2 -> test T1+T2`

报告：

- [source_target_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_qwen_l64_t1_t2_v2/source_target_report.md)

总体结果：

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost |
| --- | ---: | ---: | ---: | ---: |
| `always_b0` | `-0.032` | `0.038` | `0.102` | `133.9` |
| `prompt_style_rule_b0_b1` | `-0.073` | `0.079` | `0.109` | `181.9` |
| `delta_threshold_b0_b1` | `-0.086` | `0.092` | `0.109` | `195.4` |
| `delta_ridge_b0_b1` | `-0.090` | `0.096` | `0.109` | `199.1` |
| `value_ridge_b0_b1_b2` | `-0.199` | `0.205` | `0.109` | `308.6` |
| `value_risk_fallback` | `-0.196` | `0.202` | `0.109` | `304.9` |

结论：

- 当前正式 source-target 主协议下，`always_b0` 仍然最好。
- `delta_threshold_b0_b1` 比原始 `delta_ridge_b0_b1` 略好，但还没有打过 `always_b0`。
- 三档 `value` / `value+risk` 仍然太激进，显著吃亏。

## 4. Supporting 结果：`train S1+S2 -> test T1+T2+T4`

报告：

- [source_target_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_qwen_l64_t1_t2_t4_v2/source_target_report.md)

总体结果：

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost |
| --- | ---: | ---: | ---: | ---: |
| `always_b0` | `-0.048` | `0.096` | `0.081` | `129.2` |
| `always_b1` | `-0.076` | `0.125` | `0.144` | `220.1` |
| `delta_ridge_b0_b1` | `-0.080` | `0.128` | `0.106` | `186.1` |
| `prompt_style_rule_b0_b1` | `-0.080` | `0.128` | `0.087` | `167.6` |
| `delta_threshold_b0_b1` | `-0.092` | `0.140` | `0.087` | `179.6` |

结论：

- `T4` 加入后，整体上依然是 `always_b0` 最稳。
- 但这是因为 `T1/T2` 权重更大，掩盖了 `T4` 上的 `b1` 价值。

## 5. 按 target environment 看

### 5.1 `T1`

- `always_b0` 明显最强
- 这是当前最干净的 prompt-shift failure case

### 5.2 `T2`

- `always_b0` 最强
- `delta_threshold_b0_b1` 比 `delta_ridge_b0_b1` 略好，但仍不如 `always_b0`

### 5.3 `T4`

关键观察来自：

- [source_target_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_s2only_qwen_l64_t1_t2_t4/source_target_report.md)

在 `S2-only -> T4` 上：

| Policy | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost |
| --- | ---: | ---: | ---: | ---: |
| `delta_threshold_b0_b1` | `0.088` | `0.129` | `0.281` | `192.8` |
| `always_b1` | `0.082` | `0.135` | `0.281` | `198.8` |
| `delta_ridge_b0_b1` | `0.082` | `0.135` | `0.281` | `198.8` |
| `always_b0` | `-0.111` | `0.328` | `0.000` | `110.6` |

结论：

- `T4` 上确实存在可迁移的 `b1` 价值。
- 只用 `S2` 训练时，保守阈值版 `delta_threshold_b0_b1` 首次略微超过 `always_b1`。
- 这说明 `S2` 里的 mixed-budget 信号对 `T4` 是有迁移性的。

## 6. 关键判断

### 6.1 已经被证明的

- source 内确实有可学 routing signal
- 这个 signal 在真正 target shift 下会失灵
- `b2` 当前不是主线，更多是高成本噪声源
- 简单的保守 `b0/b1` 阈值控制，比三档 value/value+risk 更有希望

### 6.2 还没有被证明的

- 还没有一个 learned router 在主协议 `S1+S2 -> T1+T2` 上打过 `always_b0`
- 还没有证明 `group-robust risk-aware fallback` 真能稳住 OOD regret

## 7. 当前最合理的下一步

1. 主方法先收窄到 `b0/b1`，不要让 `b2` 继续主导方法设计。
2. 把“risk-aware fallback”从三档 value margin 改成更明确的 `delta-risk` 形式。
3. 继续保留：
   - `S1+S2 -> T1+T2` 作为主协议
   - `T4` 作为 supporting hold-out
4. 如果要追求一个真正的正结果，优先沿 `S2 -> T4` 这条线找可迁移的保守阈值，而不是继续强化三档 value router。

## 8. 一句话结论

当前实验已经把问题讲清楚了：

**source 上可学的 compute-value 信号是真实存在的，但一旦进入 target shift，最稳的策略仍然偏向保守的 `b0/b1` 控制，而不是激进的三档 value routing。**
