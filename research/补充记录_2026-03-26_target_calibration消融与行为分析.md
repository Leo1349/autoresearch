# 补充记录：`target calibration` 消融与行为分析

- 日期：2026-03-26
- 目标：
  - 用远端执行新的 calibration 分析代码
  - 验证最小策略池 `pool2={always_b0, always_b1}` 是否已经足够强
  - 量化每个 target 在 calibration 后的选择行为

---

## 1. 本次工作内容

本次一共做了四件事：

1. 新增本地分析脚本  
   - [analyze_calibration_selection_behavior.py](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/eco_thinker/scripts/analyze_calibration_selection_behavior.py)

2. 将脚本和必要输入同步到远端  
   - 上传新脚本
   - 上传两份 `source_target_predictions.jsonl`

3. 在远端运行 4 条分析命令  
   - `T4/T6` 的 `pool2` calibration summary
   - `T4/T6` 的 `pool2` selection behavior
   - mixed-target 的 `pool2` calibration summary
   - mixed-target 的 `pool2` selection behavior

4. 将远端输出拉回本地归档  
   - 归档到 `research/local_validation/...`

---

## 2. 关键远端执行流程

## 2.1 同步到远端

上传到远端的关键文件：

- `eco_thinker/scripts/analyze_target_calibration.py`
- `eco_thinker/scripts/analyze_calibration_selection_behavior.py`
- `research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware/source_target_predictions.jsonl`
- `research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware/source_target_predictions.jsonl`

说明：

- 远端原始 repo 不是最新副本，所以这一步是必要的
- 这次没有新拉模型，只同步了轻量脚本和现有预测文件

## 2.2 远端实际执行命令

远端使用：

- Python: `/root/miniconda3/bin/python`
- 仓库目录：`/root/autodl-tmp/Auto-claude-code-research-in-sleep`

执行命令如下：

```bash
cd /root/autodl-tmp/Auto-claude-code-research-in-sleep && /root/miniconda3/bin/python -m eco_thinker.scripts.analyze_target_calibration research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware/source_target_predictions.jsonl --output-dir research/local_validation/target_calibration_t4_t6_pool2_2026-03-26 --title 'T4/T6 Pool2 Calibration Report' --policies always_b0,always_b1 --calibration-sizes 8,32 --seeds 0,1,2,3,4,5,6,7,8,9

cd /root/autodl-tmp/Auto-claude-code-research-in-sleep && /root/miniconda3/bin/python -m eco_thinker.scripts.analyze_calibration_selection_behavior research/router_baselines/2026-03-26_source_target_s2only_qwen_l256_t4_t6_sourceaware/source_target_predictions.jsonl --output-dir research/local_validation/target_calibration_t4_t6_pool2_2026-03-26/selection_behavior --title 'T4/T6 Pool2 Selection Behavior' --policies always_b0,always_b1 --calibration-sizes 8,32 --seeds 0,1,2,3,4,5,6,7,8,9

cd /root/autodl-tmp/Auto-claude-code-research-in-sleep && /root/miniconda3/bin/python -m eco_thinker.scripts.analyze_target_calibration research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware/source_target_predictions.jsonl --output-dir research/local_validation/target_calibration_mixed_pool2_2026-03-26 --title 'Mixed-Target Pool2 Calibration Report' --policies always_b0,always_b1 --calibration-sizes 8,32 --seeds 0,1,2,3,4,5,6,7,8,9

cd /root/autodl-tmp/Auto-claude-code-research-in-sleep && /root/miniconda3/bin/python -m eco_thinker.scripts.analyze_calibration_selection_behavior research/router_baselines/2026-03-26_source_target_qwen_l128_t1_t2_t4_t5_t6_sourceaware/source_target_predictions.jsonl --output-dir research/local_validation/target_calibration_mixed_pool2_2026-03-26/selection_behavior --title 'Mixed-Target Pool2 Selection Behavior' --policies always_b0,always_b1 --calibration-sizes 8,32 --seeds 0,1,2,3,4,5,6,7,8,9
```

---

## 3. 本次远端分析结果

## 3.1 `T4/T6@256`

结果目录：

- [target_calibration_t4_t6_pool2_2026-03-26](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/target_calibration_t4_t6_pool2_2026-03-26)
- [selection_behavior_report.md](/e:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep/research/local_validation/target_calibration_t4_t6_pool2_2026-03-26/selection_behavior/selection_behavior_report.md)

核心结果：

- best unified: `always_b1`
- `k=8`: `utility=-0.029`, `regret=0.105`
- `k=32`: `utility=-0.031`, `regret=0.106`

行为结果：

- `T4`: `always_b1` 频率 `1.00`
- `T6`: `always_b0` 频率 `0.90`

解释：

- `T4` 本来就属于 `b1` 阵营
- `T6` 明显应该从统一 `b1` 策略中剥离出来
- `T4/T6` 的 calibration gain 基本来自对 `T6` 的修正

## 3.2 五环境 mixed-target

结果目录：

- [target_calibration_mixed_pool2_2026-03-26](/e:/Users\Administrator\Desktop\Auto-claude-code-research-in-sleep/research/local_validation/target_calibration_mixed_pool2_2026-03-26)
- [selection_behavior_report.md](/e:/Users\Administrator\Desktop\Auto-claude-code-research-in-sleep/research/local_validation/target_calibration_mixed_pool2_2026-03-26/selection_behavior/selection_behavior_report.md)

核心结果：

- best unified: `always_b0`
- `k=8`: `utility=-0.054`, `regret=0.085`
- `k=32`: `utility=-0.047`, `regret=0.078`

行为结果：

- `T4`: `always_b1` 频率从 `0.90` 升到 `1.00`
- `T1/T2/T5/T6`: 大多稳定到 `always_b0`

解释：

- calibration 在 mixed-target setting 里的主要作用不是普遍优化所有 target
- 而是把 `T4` 这类正向 transfer target 从统一保守 `b0` 中识别出来

---

## 4. 本次工作的结论

这轮结果把最终方向进一步收紧为：

> **最小主方法不是复杂 router，而是 `pool2={always_b0, always_b1}` 上的 few-shot target calibration。**

理由：

- 它已经比更复杂的策略池更强或持平
- 它的行为模式非常可解释
- 它直接对应 `target type split` 的论文主线

---

## 5. 远端状态

本次执行完成后：

- 远端仍保持在线
- 没有执行关机
- 符合“跑完整实验之后再关闭远端服务器”的要求

注意：

- 当前远端磁盘依旧紧张
- 后续若要继续拉模型或新建大结果目录，建议优先清理 `hf_cache`
