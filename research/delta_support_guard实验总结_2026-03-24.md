# `delta_support_guard_b0_b1` 实验总结 2026-03-24

## 1. 动机

当前 `delta_threshold_b0_b1` 的失效模式已经很清楚：

- 它只有一个 source-calibrated 的全局阈值。
- 它没有 instance-level 风险门控。
- 在 `T1/T2/T4` 这类 target shift 上，容易把 source 学到的 `b1` 偏好错误地外推到新环境。

基于这个问题，这一轮增加了一个更保守的 `b0/b1` 路由：

- `delta_support_guard_b0_b1`

目标不是直接追求更高的 source utility，而是：

- 只在 source support 内保留 `b1`
- 对明显 out-of-support 的 prompt 直接 fallback 到 `b0`
- 把 learned router 拉回“接近 conservative baseline，但比旧 learned router 更稳”的区间

## 2. 方法定义

实现位置：

- [stub.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/policies/stub.py)
- [run_source_target_router.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_source_target_router.py)
- [run_router_baseline.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/run_router_baseline.py)

方法逻辑：

1. 在 source 上先拟合 `DeltaUtilityRidgeRouter`，预测 `delta_u = u(b1) - u(b0)`。
2. 在 source 上选出 utility 最优的 `delta_threshold`。
3. 用同一组 cheap prompt-side features 的标准化距离定义 `support_distance`。
4. 在 source 上找最小的 `support_threshold`，使得：
   - 加上 support guard 后的 source mean utility
   - 不低于无 support guard 时的最优 source mean utility 减去 `utility_slack=0.02`
5. 推理时只在同时满足以下条件时选择 `b1`：
   - `predicted_delta > delta_threshold`
   - `support_distance <= support_threshold`
6. 其它情况全部 fallback 到 `b0`

这条线的核心不是更激进的 routing，而是：

- **source 内接近最优**
- **source 外尽量保守**

## 3. Formal Source-Target 结果

### 3.1 主协议：`train S1+S2 -> test T1+T2`

结果目录：

- [2026-03-24_source_target_qwen_l64_t1_t2_supportguard](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_qwen_l64_t1_t2_supportguard)

关键结果：

| Policy | Mean Utility | Mean Regret | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: |
| `always_b0` | `-0.032` | `0.038` | `133.9` | `0.938` |
| `delta_support_guard_b0_b1` | `-0.036` | `0.042` | `137.6` | `0.898` |
| `prompt_style_rule_b0_b1` | `-0.073` | `0.079` | `181.9` | `0.492` |
| `delta_threshold_b0_b1` | `-0.086` | `0.092` | `195.4` | `0.352` |
| `delta_ridge_b0_b1` | `-0.090` | `0.096` | `199.1` | `0.305` |

判断：

- 它没有打过 `always_b0`。
- 但它已经把 learned router 从 `-0.086~-0.090` 拉回到 `-0.036`。
- 在主协议里，它是当前最强的 learned router，而且和 `always_b0` 的差距已经很小。

按环境拆开看：

- `T1`
  - [source_target_summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_qwen_l64_t1_t2_supportguard/source_target_summary.json)
  - `delta_support_guard_b0_b1` 基本完全 fallback 到 `b0`
  - 指标几乎贴着 `always_b0`
- `T2`
  - [source_target_summary.json](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_qwen_l64_t1_t2_supportguard/source_target_summary.json)
  - `delta_support_guard_b0_b1` 的 `mean_utility=0.060`
  - 明显优于 `delta_threshold_b0_b1` 的 `0.040`
  - 同时 `cost=127.6`，比 `delta_threshold` 的 `147.1` 更低

这说明它不是简单退化成 `always_b0`，而是：

- 在 `T1` 这种明显 failure case 上收得住
- 在 `T2` 这种仍允许少量 `b1` 的环境里，保留了部分正信号

### 3.2 Supporting 协议：`train S1+S2 -> test T1+T2+T4`

结果目录：

- [2026-03-24_source_target_qwen_l64_t1_t2_t4_supportguard](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_qwen_l64_t1_t2_t4_supportguard)

关键结果：

| Policy | Mean Utility | Mean Regret | Mean Cost | Oracle Match |
| --- | ---: | ---: | ---: | ---: |
| `always_b0` | `-0.054` | `0.109` | `126.5` | `0.844` |
| `delta_support_guard_b0_b1` | `-0.058` | `0.113` | `130.6` | `0.802` |
| `prompt_style_rule_b0_b1` | `-0.081` | `0.136` | `159.0` | `0.542` |
| `delta_ridge_b0_b1` | `-0.085` | `0.140` | `178.5` | `0.375` |
| `delta_threshold_b0_b1` | `-0.094` | `0.149` | `171.6` | `0.411` |

判断：

- 加入 `T4` 以后，它仍然稳定是第二。
- 它依然没有打过 `always_b0`。
- 但它相对旧 learned router 的优势依然存在，而且没有被 `T4` 再次打回去。

按环境拆开看：

- `T1`
  - 依然接近 `always_b0`
- `T2`
  - 依然优于 `delta_threshold_b0_b1`
- `T4`
  - 它没有打过 `always_b1`
  - 但比 `delta_threshold_b0_b1` 更稳：
    - utility: `-0.101` vs `-0.109`
    - regret: `0.255` vs `0.263`
    - cost: `116.6` vs `124.1`

这说明：

- support guard 没有真正解决 proxy model-shift
- 但它至少缓解了旧 `delta_threshold` 在 `T4` 上的错误外推

### 3.3 诊断协议：`train S2 -> test T1+T2+T4`

结果目录：

- [2026-03-24_source_target_s2only_qwen_l64_t1_t2_t4_supportguard](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_source_target_s2only_qwen_l64_t1_t2_t4_supportguard)

关键结果：

| Policy | Mean Utility | Mean Regret | Mean Cost |
| --- | ---: | ---: | ---: |
| `always_b0` | `-0.054` | `0.109` | `126.5` |
| `delta_support_guard_b0_b1` | `-0.058` | `0.114` | `193.4` |
| `delta_threshold_b0_b1` | `-0.083` | `0.138` | `212.7` |
| `always_b1` | `-0.082` | `0.137` | `217.2` |

判断：

- 即便只用 `S2` 训练，support guard 也明显优于 `delta_threshold_b0_b1`
- 但仍然没有打过 `always_b0`
- 说明当前主问题不是“有没有可迁移的 `b1` 信号”
- 而是“这个信号在广义 target mixture 下如何不被 failure case 吞掉”

## 4. Exploratory Cross-Validation 结果

结果目录：

- [2026-03-24_router_stub_qwen_l64_plus_t4_supportguard_qgroup_loo](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_router_stub_qwen_l64_plus_t4_supportguard_qgroup_loo)
- [2026-03-24_router_stub_qwen_l64_plus_t4_supportguard_env_loo](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/router_baselines/2026-03-24_router_stub_qwen_l64_plus_t4_supportguard_env_loo)

关键结果：

- `question_group_loo`
  - `delta_support_guard_b0_b1`: `utility=-0.000`, `regret=0.149`
  - 不如 `delta_ridge_b0_b1` 的 `0.023`
- `environment_loo`
  - `delta_support_guard_b0_b1`: `utility=-0.053`, `regret=0.202`
  - 明显不如 `prompt_style_rule_b0_b1` 的 `0.011`

判断：

- support guard 不是通用 CV 最优 router
- 它的优势主要出现在 **固定 source -> unseen target** 的 formal protocol
- 所以它更像一个 shift-aware conservative control，而不是“在任何评测上都最强的 baseline”

## 5. 被否决的原型

这一轮还做了一个不落代码的离线原型：

- `delta lower-confidence-bound`
- 思路是用 source 上 `prompt_style x length_bin` 的 over-estimation residual quantile 去压 `predicted_delta`

结果：

- 没有比 `delta_support_guard_b0_b1` 更好
- 在 `T1/T2/T4` 上整体更激进，或者在 `T4` 上直接退化成更强的 `b0` 偏置

因此这条线本轮不进主代码。

## 6. 当前结论

这一轮最重要的结论是：

1. `delta_support_guard_b0_b1` 是当前最强的 learned router。
2. 它还没有打赢 `always_b0`，所以不能当成“主方法已经成立”的证据。
3. 但它已经把 learned router 从“明显不稳”拉回到“几乎追平 conservative baseline”的区间。
4. 这非常符合当前论文主线：
   - 真问题不是 generic value prediction
   - 而是 target shift 下的 **risk-aware fallback**

## 7. 下一步建议

最合理的下一步不是继续堆更多 heuristic，而是二选一：

1. 继续沿着保守 `b0/b1` 风险门控推进，但把风险建模从 support guard 升级成真正的 residual-risk 校准。
2. 如果后续实验仍然打不过 `always_b0`，就把论文重心进一步收缩为：
   - source 上有真实 compute-value signal
   - 但在 target shift 下 learned routing 很容易失灵
   - support-aware fallback 是当前最稳的 learned 修正

