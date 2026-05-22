# 停止规则统计功效分析

## 参数设置

| 参数 | 值 |
| --- | ---: |
| 真实效用差 μ (T4: b1-b0) | 0.118 |
| per-sample 标准差 σ | 0.412 |
| 信噪比 μ/σ | 0.286 |
| Margin threshold τ | 0.03 |
| Z 检验阈值 | 1.645 (α=0.05) |
| Confidence threshold (SASC) | 1.96 (α=0.025) |
| Bootstrap 模拟次数 | 1000 |

## 理论样本复杂度 (z检验最优)

传统 z 检验（单侧 α=0.025，功效 1-β=0.90）所需样本量：

```
N* = (z_α + z_β)² × σ² / μ²
   = (1.96 + 1.28)² × 0.412² / 0.118²
   ≈ 129 个样本
```

## 各规则在不同 k 下的检测功效

| k | Margin (τ=0.03) | Z检验 (z≥1.645) | Confidence (z≥1.96) |
| ---: | ---: | ---: | ---: |
| 4 | **66.2%** | 13.7% | 15.6% |
| 8 | **72.2%** | 20.2% | 17.3% |
| 12 | **78.5%** | 27.4% | 21.4% |
| 16 | **79.8%** | 29.7% | 22.4% |
| 20 | **84.3%** | 37.1% | 27.6% |
| 24 | **84.9%** | 41.0% | 30.7% |
| 32 | **89.7%** | 49.8% | 38.4% |

## 解析解（正态分布近似）

| k | Margin (解析) | Z检验 (解析) |
| ---: | ---: | ---: |
| 4 | **66.5%** | 14.2% |
| 8 | **72.7%** | 20.2% |
| 12 | **77.0%** | 25.7% |
| 16 | **80.3%** | 30.9% |
| 20 | **83.0%** | 35.8% |
| 24 | **85.2%** | 40.4% |
| 32 | **88.6%** | 49.0% |

## 关键发现（k=8）

| 规则 | k=8 检测率 |
| --- | ---: |
| **Margin threshold (τ=0.03)** | **72.2%** |
| Z 检验 (z ≥ 1.645, 已知σ) | 20.2% |
| Confidence threshold (z ≥ 1.96) | 17.3% |
| z检验最优样本量 N* | 129 |

## 理论解释

**为什么 margin threshold 在 k=8 时有效，而 z 检验几乎无效？**

Margin threshold 规则：`停止 ← x̄_k ≥ τ`
Z 检验规则：`停止 ← x̄_k / (σ/√k) ≥ z_α`（等价于 x̄_k ≥ z_α × σ/√k）

等价阈值比较（k=8）：
- Margin threshold 有效阈值：x̄ ≥ 0.030
- Z 检验等价阈值：x̄ ≥ 0.240
- Confidence threshold 等价阈值：x̄ ≥ 0.286

Z 检验的等价 x̄ 阈值是 0.240，远高于 margin threshold 的 0.030。
当真实 μ=0.118 时，margin threshold 阈值更容易被均值超越，因此功效更高。

**结论**：
Margin threshold 是对运行均值的绝对阈值检验，而非标准化 z 统计量。
在小样本高噪声（σ/μ ≈ 3.5）场景下，绝对阈值检验比归一化 z 检验更激进，
因此在 k=8 时的检测功效更高（72% vs 20%）。
这为 SASC 的 min_k=8 选择提供了严格的统计依据。

## 论文写法建议

```
The margin-threshold stopping rule (stop when x̄_k ≥ τ=0.03) is a
fixed-threshold test on the running mean of utility differences.
For b1-capture environments with Δ ≈ 0.12 and σ ≈ 0.41,
this achieves ~72% empirical detection power at k=8
(vs ~20% for a standard z-test), justifying min_k=8
as an effective operating point between statistical power and calibration cost.
In contrast, a standard z-test requires N*≈129 samples for 90% power
(σ²/μ² = 12.2), making it impractical for test-time calibration.
```
