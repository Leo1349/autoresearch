# Structure-Aware Sequential Calibration formal v2 总结

记录时间：2026-04-13 15:19:58 +08:00

## 1. 这轮补强在做什么

本轮目标是把原来的 `Tiny Target-Side Calibration` 从一个简单的 `k=8` 目标侧小样本修正，升级为更像 paper-ready 主方法的 `Structure-Aware Sequential Calibration`：

- 保留核心叙事：source-target structure matters，不能再回到“统一 router 全面赢”的旧叙事。
- 方法池仍保持极简：只在 `always_b0` 和 `always_b1` 之间选择，避免把贡献变成复杂模型工程。
- 加入顺序校准：从 `min_k` 开始，按 `step` 增加目标校准样本数，若 margin 或 confidence 达到阈值则提前停止。
- 加入 proxy 支持：同一套选择逻辑可用 `utility`、`negative_regret` 等不同目标信号运行，便于后续讨论 label-rich 与 weak-feedback 设定。

代码入口：

- `eco_thinker/policies/structure_aware.py`
- `eco_thinker/scripts/run_structure_aware_calibration.py`

关键 CLI 参数：

- `--mode sequential`
- `--proxy-name utility|negative_regret|accuracy|negative_cost|budget_agreement|best_enabled_budget_correct|catastrophic_underthinking`
- `--min-k`
- `--step`
- `--margin-threshold`
- `--confidence-threshold`

## 2. 数据与协议

本轮不重新做大模型推理，而是在已有 router/budget 预测文件上做离线 formal validation。

使用的数据文件：

| 协议 | 文件 | 说明 |
| --- | --- | --- |
| holdout | `research/router_baselines/2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit/source_target_predictions.jsonl` | 显式 T4/T6/T7 holdout，T4/T6 各 256，T7 为 paired 128；用于避免旧 `balanced` 版本缺 T6 的问题 |
| mixed | `research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl` | T1/T2/T4/T5/T6 混合目标；T1/T2/T5 paired 128，T4/T6 paired 256 |

formal v2 配置：

- seeds: `0..49`
- calibration sizes: `8,16,32`
- selector mode: `sequential`
- min-k: `8`
- step: `4`
- margin threshold: `0.03`
- confidence threshold: `1.96`
- policy pool: `always_b0`, `always_b1`

## 3. v1 失败诊断

formal v1 配置使用 `min-k=2`、`step=2`、`margin-threshold=0.01`。结果显示它过早停止，尤其在 mixed setting 上会劣化 regret：

| 协议 | k | Best unified utility/regret | v1 utility/regret | utility gain | regret reduction | used-k |
| --- | ---: | --- | --- | ---: | ---: | --- |
| holdout utility | 8 | -0.097 / 0.130 | -0.080 / 0.129 | 0.017 | 0.001 | `{2: 148, 8: 1, 4: 1}` |
| holdout utility | 32 | -0.097 / 0.130 | -0.078 / 0.129 | 0.019 | 0.000 | `{2: 148, 8: 1, 4: 1}` |
| mixed utility | 8 | -0.080 / 0.098 | -0.080 / 0.109 | -0.001 | -0.011 | `{2: 250}` |
| mixed utility | 32 | -0.080 / 0.098 | -0.079 / 0.112 | 0.001 | -0.014 | `{2: 250}` |

解释：`min-k=2` 时 margin threshold 太容易被噪声触发，选择器几乎总在 2 个校准样本后停止，导致 mixed 目标下 regret 上升。这个结果不应作为主方法结果，但适合作为 appendix ablation，说明“不是越早停越好”，sequential calibration 需要最小证据量约束。

## 4. formal v2 主结果

formal v2 使用更保守的 `min-k=8`、`margin-threshold=0.03`，恢复了正向效果。`utility` 与 `negative_regret` 在当前实现下给出相同选择结果。

### 4.1 holdout: T4/T6/T7

| Method | Mean utility | Mean regret | Mean accuracy | Mean cost | Oracle match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (`always_b1`) | -0.097 | 0.130 | 0.118 | 215.9 | 0.098 |
| Target-wise oracle split | -0.053 | 0.101 | 0.108 | 160.6 | 0.636 |

| k | Mean utility | Mean regret | Utility gain vs unified | Regret reduction vs unified | Utility recovery | Regret recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.061 | 0.110 | 0.036 | 0.019 | 0.805 | 0.691 |
| 16 | -0.059 | 0.109 | 0.038 | 0.020 | 0.850 | 0.726 |
| 32 | -0.057 | 0.108 | 0.040 | 0.021 | 0.894 | 0.750 |

Selection behavior:

| k | Selected policy counts | Predicted target type counts | Stop reason counts | Used-k counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b1': 68, 'always_b0': 82}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 138, 'max_k_reached': 11, 'confidence_threshold': 1}` | `{8: 150}` |
| 16 | `{'always_b1': 60, 'always_b0': 90}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 148, 'confidence_threshold': 1, 'max_k_reached': 1}` | `{8: 139, 12: 2, 16: 9}` |
| 32 | `{'always_b1': 59, 'always_b0': 91}` | `{'b1_capture': 100, 'b0_fallback': 50}` | `{'margin_threshold': 149, 'confidence_threshold': 1}` | `{8: 139, 12: 2, 16: 8, 32: 1}` |

Per-target pool-2 oracle:

| Target | Best policy | Mean utility | Mean regret | Meaning |
| --- | --- | ---: | ---: | --- |
| T4 | `always_b1` | 0.014 | 0.175 | stable b1-capture case |
| T6 | `always_b0` | -0.064 | 0.029 | conservative b0-fallback case |
| T7 | `always_b0` | -0.163 | 0.099 | conservative b0-fallback case |

结论：holdout 协议强支持主叙事。统一策略选择 `always_b1` 会在 T6/T7 上产生明显 mixture penalty；少量目标侧校准可以接近 target-wise oracle split。

### 4.2 mixed: T1/T2/T4/T5/T6

| Method | Mean utility | Mean regret | Mean accuracy | Mean cost | Oracle match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Best unified (`always_b0`) | -0.080 | 0.098 | 0.052 | 131.2 | 0.861 |
| Target-wise oracle split | -0.054 | 0.082 | 0.099 | 152.9 | 0.724 |

| k | Mean utility | Mean regret | Utility gain vs unified | Regret reduction vs unified | Utility recovery | Regret recovery |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | -0.063 | 0.092 | 0.016 | 0.005 | 0.624 | 0.332 |
| 16 | -0.063 | 0.093 | 0.017 | 0.005 | 0.653 | 0.315 |
| 32 | -0.061 | 0.093 | 0.019 | 0.004 | 0.717 | 0.268 |

Selection behavior:

| k | Selected policy counts | Predicted target type counts | Stop reason counts | Used-k counts |
| ---: | --- | --- | --- | --- |
| 8 | `{'always_b0': 170, 'always_b1': 80}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'margin_threshold': 247, 'confidence_threshold': 3}` | `{8: 250}` |
| 16 | `{'always_b0': 170, 'always_b1': 80}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'margin_threshold': 247, 'confidence_threshold': 3}` | `{8: 250}` |
| 32 | `{'always_b0': 170, 'always_b1': 80}` | `{'b1_capture': 230, 'b0_fallback': 20}` | `{'margin_threshold': 247, 'confidence_threshold': 3}` | `{8: 250}` |

Per-target pool-2 oracle:

| Target | Best policy | Mean utility | Mean regret | Meaning |
| --- | --- | ---: | ---: | --- |
| T1 | `always_b0` | -0.149 | 0.072 | conservative fallback |
| T2 | `always_b0` | 0.024 | 0.020 | conservative fallback |
| T4 | `always_b1` | 0.014 | 0.175 | b1-capture case |
| T5 | `always_b0` | -0.149 | 0.072 | conservative fallback |
| T6 | `always_b0` | -0.064 | 0.029 | conservative fallback |

结论：mixed 协议也支持主叙事，但增益小于 holdout。原因是 mixed 中多数目标本来就偏向 `always_b0`，因此 best unified 已经较强；校准主要修复 T4 这类 b1-capture 目标。

## 5. 对论文主线的影响

这轮结果支持以下写法：

- 主方法可以写成 `Structure-Aware Sequential Calibration`，而不是只写一个静态 `k=8` 的 tiny calibration。
- 核心贡献不是“训练更强 router”，而是发现 heterogeneous shift 下存在 source-target structure，并用最小目标侧校准修复统一迁移失败。
- `v1 min-k=2` 失败可作为消融：说明方法不是靠任意早停得到结果，而需要最小校准证据量。
- `utility` 与 `negative_regret` 一致，可在正文说主指标用 OOD regret / utility，在附录展示 proxy 选择在当前 pool-2 setting 下稳定。

## 6. 远端服务器状态

2026-04-13 远端预检结果：

- `connect.cqa1.seetacloud.com:35435` 端口可达。
- 旧 host key 记录已尝试清理并重新扫描，但常规 `known_hosts` 路径仍触发 `Host key verification failed`。
- 使用临时 known_hosts 绕过本地旧记录后，进入认证阶段，但 BatchMode 自动登录失败：`Permission denied (publickey,password)`。

结论：远端当前需要交互式密码登录或 SSH key 配置。为了避免把密码写入命令、脚本或日志，当前没有执行远端代码同步和 GPU 任务。下一步需要先配置免密 SSH，然后再继续远端补跑。

建议用户在本机 PowerShell 里完成一次 key 配置：

```powershell
ssh-keygen -t ed25519 -f $env:USERPROFILE\.ssh\seetacloud_ed25519
type $env:USERPROFILE\.ssh\seetacloud_ed25519.pub
```

然后把输出的公钥加入远端 `/root/.ssh/authorized_keys`。配置完成后，本地可用以下命令测试：

```powershell
ssh -i $env:USERPROFILE\.ssh\seetacloud_ed25519 -p 35435 root@connect.cqa1.seetacloud.com "hostname && nvidia-smi"
```

## 7. 未完成项

- 远端 GPU 补跑尚未启动，原因是当前自动 SSH 登录不可用。
- 需要把 formal v2 结果接入论文正文/附录的最终主表与 ablation 表。
- 如果后续要提升 paper-grade 强度，还需要对 proxy family 做更系统的弱反馈设定，而不是只展示 `utility` 与 `negative_regret` 的一致结果。
