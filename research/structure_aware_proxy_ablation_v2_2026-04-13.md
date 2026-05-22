# Structure-Aware Sequential Calibration proxy ablation v2

日期：2026-04-13  
状态：远端完成，结果已拉回本地。  
远端输出：`/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/local_validation/structure_aware_sequential_proxy_v2_2026-04-13_remote`  
本地输出：`research/local_validation/structure_aware_sequential_proxy_v2_2026-04-13_remote`  
远端日志：`research/run_logs/sasc_proxy_v2_20260413_remote.log`

---

## 1. 目的

本轮补 Run 3：`Proxy / weak-feedback calibration`。

前一轮 formal v2 已证明 `utility` 与 `negative_regret` 作为 calibration 信号时，`Structure-Aware Sequential Calibration` 能修复一部分 mixture penalty。本轮要回答更严格的问题：

> 如果 calibration 不直接使用 utility，而改用更弱的 proxy，方法是否仍然稳定？

这对论文定位很关键。如果 proxy 失败，则不能把当前方法写成完全可部署的无标签方法，只能写成：

- `utility / negative_regret`：labeled or metric-aware upper-bound calibration
- weak proxy variants：appendix ablation / deployment-aware exploratory variant

---

## 2. 设置

- 远端：RTX 4090, `/root/miniconda3/bin/python`
- 模式：`--mode sequential`
- 阈值：`--min-k 8 --step 4 --margin-threshold 0.03 --confidence-threshold 1.96`
- seeds：`0..49`
- k：`8,16,32`
- policy pool：`always_b0`, `always_b1`
- holdout 输入：`research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl`
- mixed 输入：`research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl`

测试的 proxy：

| Proxy | 依赖标签/Oracle | 解释 |
| --- | --- | --- |
| `utility` | 是 | 真实 utility，上界信号 |
| `negative_regret` | 是 | 与 OOD regret 主指标一致的上界信号 |
| `accuracy` | 是 | 只看正确性，不显式惩罚成本 |
| `negative_cost` | 否 | 只惩罚成本，不看答案质量 |
| `budget_agreement` | 是 | 是否匹配 oracle budget |
| `best_enabled_budget_correct` | 是 | 当前 best enabled budget 是否正确 |
| `catastrophic_underthinking` | 是 | 是否避免严重 underthinking |

---

## 3. k=8 主表

### 3.1 Holdout：`S2 -> T4+T6+T7`

Baseline：best unified `always_b1`，utility `-0.097`，regret `0.130`。

| Proxy | Utility | Regret | Utility gain | Regret reduction | 结论 |
| --- | ---: | ---: | ---: | ---: | --- |
| `utility` | -0.061 | 0.110 | 0.036 | 0.019 | 强，主上界 |
| `negative_regret` | -0.061 | 0.110 | 0.036 | 0.019 | 强，与 utility 等价 |
| `accuracy` | -0.078 | 0.127 | 0.019 | 0.003 | utility 有小幅提升，但 regret 修复很弱 |
| `best_enabled_budget_correct` | -0.075 | 0.123 | 0.023 | 0.006 | 有小幅提升，但不是无标签 proxy |
| `catastrophic_underthinking` | -0.078 | 0.127 | 0.019 | 0.003 | 与 accuracy 近似，修复弱 |
| `budget_agreement` | -0.093 | 0.141 | 0.005 | -0.012 | regret 变差 |
| `negative_cost` | -0.100 | 0.149 | -0.002 | -0.019 | 失败，过度偏向低成本 |

### 3.2 Mixed target：`S1+S2 -> T1+T2+T4+T5+T6`

Baseline：best unified `always_b0`，utility `-0.080`，regret `0.098`。

| Proxy | Utility | Regret | Utility gain | Regret reduction | 结论 |
| --- | ---: | ---: | ---: | ---: | --- |
| `utility` | -0.063 | 0.092 | 0.016 | 0.005 | 正向，但 weaker than holdout |
| `negative_regret` | -0.063 | 0.092 | 0.016 | 0.005 | 正向，与 utility 等价 |
| `accuracy` | -0.097 | 0.126 | -0.018 | -0.029 | 失败，过度偏向 `always_b1` |
| `best_enabled_budget_correct` | -0.097 | 0.126 | -0.018 | -0.029 | 失败，过度偏向 `always_b1` |
| `catastrophic_underthinking` | -0.097 | 0.126 | -0.018 | -0.029 | 失败，过度偏向 `always_b1` |
| `budget_agreement` | -0.085 | 0.115 | -0.006 | -0.017 | 失败，过度偏向 `always_b0` |
| `negative_cost` | -0.087 | 0.116 | -0.008 | -0.019 | 失败，过度偏向低成本 |

---

## 4. k=32 复核

k=32 不改变核心判断：

- holdout 中 `utility/negative_regret` 继续提升到 utility `-0.057`、regret `0.108`。
- mixed 中 `utility/negative_regret` 为 utility `-0.061`、regret `0.093`，utility 更好但 regret reduction 仍较弱。
- `accuracy` 与 `catastrophic_underthinking` 在 mixed 上即使用到更多样本仍为负收益。
- `negative_cost` 与 `budget_agreement` 继续失败。
- `best_enabled_budget_correct` 在 holdout 有小幅正收益，但在 mixed 上失败，不能作为主 proxy。

---

## 5. Proxy 与真实 utility gap 的相关性

这里计算每个 paired example 的：

- 真实信号：`delta utility = utility(always_b1) - utility(always_b0)`
- proxy 信号：`delta proxy = proxy(always_b1) - proxy(always_b0)`

| Protocol | Proxy | n pairs | mean delta utility | mean delta proxy | Pearson | Spearman | sign agreement |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| holdout | `accuracy` | 640 | 0.0174 | 0.1000 | 0.995 | 0.553 | 0.184 |
| holdout | `negative_cost` | 640 | 0.0174 | -82.5984 | 0.169 | 0.773 | 0.900 |
| holdout | `budget_agreement` | 640 | 0.0174 | -0.6937 | 0.872 | 0.409 | 0.812 |
| holdout | `best_enabled_budget_correct` | 640 | 0.0174 | 0.0000 | nan | nan | 0.084 |
| holdout | `catastrophic_underthinking` | 640 | 0.0174 | 0.1000 | 0.995 | 0.553 | 0.184 |
| holdout | `negative_regret` | 640 | 0.0174 | 0.0174 | 1.000 | 0.957 | 1.000 |
| mixed | `accuracy` | 896 | -0.0108 | 0.0748 | 0.995 | 0.494 | 0.146 |
| mixed | `negative_cost` | 896 | -0.0108 | -85.5837 | 0.176 | 0.688 | 0.925 |
| mixed | `budget_agreement` | 896 | -0.0108 | -0.7623 | 0.864 | 0.365 | 0.843 |
| mixed | `best_enabled_budget_correct` | 896 | -0.0108 | 0.0000 | nan | nan | 0.071 |
| mixed | `catastrophic_underthinking` | 896 | -0.0108 | 0.0748 | 0.995 | 0.494 | 0.146 |
| mixed | `negative_regret` | 896 | -0.0108 | -0.0108 | 1.000 | 0.952 | 1.000 |

解释：

1. `accuracy` 的 Pearson 很高但 sign agreement 很低，是因为 accuracy 不惩罚额外计算成本，容易把 `always_b1` 看得过强。
2. `negative_cost` 的 sign agreement 很高但 performance 失败，是因为它几乎总是偏向 `always_b0`，只是在多数 b0-fallback 样本上方向一致，遇到 b1-capture 就会错过收益。
3. `budget_agreement` 不是可部署 proxy，并且 mixed-target 上偏向 b0，regret 变差。
4. `best_enabled_budget_correct` 在 paired policy 上几乎没有区分度，不能作为 calibration proxy。
5. `negative_regret` 与 utility gap 最一致，但它仍然是 metric-aware / labeled 信号，不能直接包装成无标签部署方法。

---

## 6. 对论文写法的影响

当前必须收紧写法：

1. 可以把 `utility/negative_regret` 版本写成 upper-bound calibration，证明结构性修复空间真实存在。
2. 不能把现有 weak proxy 写成已经解决部署问题。
3. proxy ablation 应放进 appendix 或 limitations：简单 proxy 不能可靠替代 target utility。
4. 如果要让方法创新性继续提升，需要新增真正 test-time 可获得的 proxy，例如模型置信度、答案一致性、self-consistency margin 或 verifier score。

建议论文主方法写法：

> Structure-Aware Sequential Calibration uses a small target-side feedback signal to select between compute budgets. In this work, the metric-aware variant provides the main upper-bound evidence, while simple proxy variants reveal that deployment-aware calibration requires stronger feedback than accuracy-only or cost-only heuristics.

---

## 7. 下一步

下一步应优先做两件事：

1. 在现有 broad benchmark / latest-model 运行链路里补真正可部署 proxy，例如 confidence margin 或 agreement/self-consistency。
2. 更新论文主表和附录，把本轮结果写成 `proxy ablation`，明确它是负面但有价值的消融，而不是主方法胜利表。
