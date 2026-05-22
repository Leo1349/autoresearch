# Round 11 计划：外部 SOTA Baseline 对接 + Proxy 降级 + 综合评分推至 8.0+

> 创建日期：2026-04-29
> 触发依据：
> - `PAPER_REVIEW_AND_BASELINE_GAP_2026-04-27.md`（缺口 2/3/4 未处理）
> - `ROUND10_APPLICATION_LOG.md`（Round 10 已完成理论升级，但 baseline 未加强）
> - 当前论文综合评分：**7.8/10**（Round 10 后），目标 **8.0+**

---

## 0. 战略定位

Round 10 把 mixture penalty 从"不等式 + 经验取等"升级为"代数恒等"，理论强度 +0.3 分。但 **baseline 强度未变**——审稿人最常 reject 的点（自实现轻量 baseline 替代外部 SOTA）仍未解决。

Round 11 目标：**用 1–2 个外部 SOTA baseline 的官方实现，给 SASC 一个真正硬碰硬的对照**。完成后综合评分预期 7.8 → **8.0+**。

---

## 1. 目标缺口

### 缺口 2（最高优先级）：Baseline 不够强，缺现代外部 SOTA

当前 baseline 套件全是论文自实现的轻量版：
- Difficulty Router → prompt 表面特征（长度、行数、数字密度）
- Confidence/Early-stop → source-trained softmax confidence
- Unified Value Transfer → 自实现 delta_threshold / value_ridge 族

需要复现的外部 SOTA：
1. **BEST-Route** [Ding et al. 2025, ICML 2025, arXiv:2506.22716] — query-level routing SOTA
2. **DiffAdapt** [Ye et al. 2025, arXiv:2510.19669] — hidden-state difficulty probe
3. **Lewis-Lim 2025 confidence-CoT** [arXiv:2510.21007] — confidence-gated CoT triggering

### 缺口 3：SASC 的 +0.036 对照基线偏弱

- 目前 +0.036 是 vs `{always_b0, always_b1}` 中的最优常数（pool-2 自定义对照）。
- 需要：在 `tab:main_summary` 中增列 "vs BEST-Route" / "vs DiffAdapt"，让 SASC 与现代 SOTA 的零样本迁移正面对决。

### 缺口 4：Label-Free Proxy 实质是负面结果

- `prop:logprob_floor_failure` 已在 Round 9 加入，但 contributions 第 6 条仍把 proxy ablation 当作贡献。
- 需要：降级为"structured negative result"，避免"提出 proxy → 失败 → 仍当作贡献"的张力。

---

## 2. 优先级与时间预算

| 任务 | 优先级 | 工时 | GPU | 评分增益 |
|---|---|---|---|---|
| **P0**：BEST-Route 官方实现接入 + 跑全部 23 环境 | ★★★★★ | 1 天 | 是 | +0.4 |
| **P1**（已完成）：T11+T12 并入 Extended 协议 | ★★★★ | 完成 | 否 | +0.3（已落袋） |
| **P2**：Lewis-Lim 2025 confidence-CoT 复现 | ★★★★ | 半天 | 是 | +0.2 |
| **P3**：Contributions 第 6 条降级（proxy → 负面结果）| ★★★ | 1h | 否 | +0.2 |
| **P4**：DiffAdapt hidden-state probe | ★★★ | 1 天 | 是 | +0.2 |
| **P5**：Prop 2 局限明确标注 | ★★ | 0.5h | 否 | +0.1 |

**Round 11 推荐路径（保守版）**：执行 P0 + P3 + P5（1.5 天 + 1 GPU 日）→ 评分 7.8 → 8.2
**Round 11 推荐路径（激进版）**：执行 P0 + P2 + P3 + P5（2 天 + 1.5 GPU 日）→ 评分 7.8 → 8.4

---

## 3. P0：BEST-Route 接入计划（最关键任务）

### 3.1 论文与代码定位

- **论文**：Ding et al. (2025) *BEST-Route: Adaptive LLM Routing with Test-Time Optimal Compute*. ICML 2025. arXiv:2506.22716.
- **GitHub**：需先用 WebFetch 在 arXiv abstract 页面查找官方实现 URL（论文 PDF 中常含），fallback 是 paperswithcode 或 GitHub 搜索"BEST-Route routing"。
- **关键算法**：query-level 路由器，输入 prompt，输出在 {model_size, budget} 联合菜单中的最优分配。我们简化为：固定 model（与我们的 target 一致），让 BEST-Route 只在 b0/b1/b2 间路由。

### 3.2 集成步骤

```
Step 1（探查）：
  - WebFetch arXiv:2506.22716 找到官方仓库 URL
  - 下载到 third_party/best_route/

Step 2（适配）：
  - 在 eco_thinker/policies/ 下新增 best_route_adapter.py
  - 输入：与现有 unified_value_transfer 一致的 source_target_predictions schema
  - 输出：每个 (example, target_env) 的预测预算（b0/b1/b2）
  - 对接 BEST-Route 的 routing function（可能需要 fine-tune 或 zero-shot 调用）

Step 3（运行）：
  - 主协议（holdout S2→T4+T6+T7 + mixed S1+S2→T1+T2+T4+T5+T6）
  - Extended 协议（S2→T4+T6+T7+T11+T12）
  - 宽广基准（15 dataset-model cases）
  - 输出：utility / regret / capture_rate / fallback_safe，与现有 tab:broad_benchmark_summary 列一致

Step 4（论文整合）：
  - 在 tab:main_summary 增加 "BEST-Route" 行
  - 在 tab:broad_benchmark_summary 增加 "BEST-Route" 行
  - §4.7 新增 1-2 段：SASC vs BEST-Route 对照分析
  - §2 Related Work：从"未复现"改为"复现并对比"
```

### 3.3 风险与备选

| 风险 | 备选 |
|---|---|
| BEST-Route 仓库未开源 | 用论文公开的伪码 + 接近实现的 HuggingFace 复刻库；明确标注为"近似复现"而非官方 |
| 我们的 target 与 BEST-Route 训练分布差距太大 | Zero-shot 直接 inference，不 fine-tune；这正是异构 shift 测试场景 |
| GPU 资源不足 | 优先跑主协议 + Extended 协议（8 envs × 256 = 2048 examples），宽广基准放第二轮 |

### 3.4 命令草稿

```bash
# 探查官方实现
.venv/Scripts/python.exe -c "import urllib.request; print(urllib.request.urlopen('https://arxiv.org/abs/2506.22716').read().decode()[:5000])"

# 克隆（假设 URL 已知）
git clone <BEST-ROUTE-REPO> third_party/best_route/

# 适配脚本（待写）
.venv/Scripts/python.exe -m eco_thinker.scripts.run_best_route_baseline \
    --routing-config third_party/best_route/configs/default.yaml \
    --target-envs T1,T2,T4,T5,T6,T7,T11,T12 \
    --target-data research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl \
    --output research/local_validation/2026-04-29_best_route_baseline/

# 论文表格回填
.venv/Scripts/python.exe -m eco_thinker.scripts.update_main_summary_with_baseline \
    --baseline-name "BEST-Route" \
    --metrics-file research/local_validation/2026-04-29_best_route_baseline/main_summary.json
```

---

## 4. P2：Lewis-Lim 2025 confidence-CoT 复现

### 4.1 论文定位

- **论文**：Lewis-Lim et al. (2025) *Can Confidence Estimates Decide When CoT Is Necessary for LLMs?* arXiv:2510.21007
- **核心算法**：用 b0 的 softmax confidence 作为 CoT 触发阈值；高 confidence → 直接答；低 confidence → 触发 CoT。
- **与我们 Confidence/Early-stop 的差异**：我们的 Confidence/Early-stop 是 source-trained correctness predictor；Lewis-Lim 是 raw model softmax。

### 4.2 集成步骤

```
Step 1：从论文 §3-4 抽取算法伪码
Step 2：在 eco_thinker/policies/ 下新增 lewis_lim_confidence_cot.py
  - 输入：每个 example 的 b0 softmax max prob
  - 阈值：在 source 上扫描，找最优 threshold（与 Lewis-Lim 论文一致）
  - 输出：低于阈值 → b1，高于阈值 → b0
Step 3：复用现有 source_target_predictions 中的 log_prob 字段（已有）
Step 4：跑全部环境
Step 5：在 tab:broad_benchmark_summary 替换"Confidence / Early-stop"为"Lewis-Lim 2025"
```

### 4.3 命令草稿

```bash
.venv/Scripts/python.exe -m eco_thinker.scripts.run_lewis_lim_confidence_cot \
    --predictions research/router_baselines/2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced/source_target_predictions.jsonl \
    --threshold-search-strategy source-tuned \
    --output research/local_validation/2026-04-29_lewis_lim_confidence/
```

---

## 5. P3：Contributions 第 6 条降级（零 GPU，1h）

### 5.1 修改清单

| 位置 | 当前语气 | 改写为 |
|---|---|---|
| `1_introduction.tex` contribution 6 | "We add proxy ablations separating label-derived calibration signals from label-free proxies. The negative result is structured rather than random..." | 保留 prop:logprob_floor_failure 引用，但开头改为"We characterize a structured negative result..."，删除"label-free proxies as viable" 暗示 |
| `4_results.tex` §4.6 第 1 段 | "We propose log-prob and answer-disagreement proxies" | "We test two theoretically motivated proxies, finding that both fail systematically in the floor regime—this constitutes an independent negative result" |
| `5_conclusion.tex` Limitations 段 | 已经合理 | 微调，强调 closing the label-free gap 需要新代理族 |

### 5.2 具体 Edit 命令（待执行）

待应用 P3 时直接 Edit 上述 3 个 tex 文件即可，无脚本需求。

---

## 6. P4：DiffAdapt（hidden-state probe）

### 6.1 论文定位

- **论文**：Ye et al. (2025) *DiffAdapt: Difficulty-Adaptive Reasoning for Token-Efficient LLM Inference*. arXiv:2510.19669
- **核心**：在 model 的 hidden representation 上训一个 probe，预测当前 query 的难度，决定是否启用 CoT。
- **GPU 需求**：高（需要 forward pass 提取 hidden states）。

### 6.2 复现复杂度评估

| 维度 | 评估 |
|---|---|
| 算法清晰度 | 中等（hidden-state extraction + linear probe） |
| 训练数据需求 | 需要 source 标签（我们有 S1/S2 全标签数据） |
| GPU 时间 | 8 环境 × 256 样本 × 1 forward pass ≈ 2 GPU 小时 |
| 集成难度 | 中等（需修改 eco_thinker/scripts/run_remote_pilot.py 增加 hidden-state 抽取） |

### 6.3 是否纳入 Round 11

**建议**：放到 Round 12。理由：
1. P0 (BEST-Route) 是更直接的对应工作，影响更大。
2. DiffAdapt 在论文 §2 Related Work 已引用，未跑实验的"已知局限"+"明确说明"即可应付审稿人。
3. 时间预算紧张，Round 11 优先 P0+P2+P3+P5，Round 12 再做 P4。

---

## 7. P5：Prop 2 局限明确标注（零 GPU，0.5h）

### 7.1 修改

`paper/sections/A_appendix.tex` 中 prop:source_collapse 的 Remark 段，加一句：

```latex
\paragraph{Scope.} The formal result covers the pool-2 case
\(\Pi_2 = \{\pi_{b_0}, \pi_{b_1}\}\). For richer ERM families
(e.g., logistic regression or neural routers), we conjecture that
the b1-prediction rate is bounded by \(O(q_S)\), but a rigorous
extension is left for future work.
```

### 7.2 触发的二级修改

§3 problem setup 的 prop:source_collapse 段已经有"For richer policy families... should be treated as a diagnostic warning rather than as a theorem"。这一句已经做了部分免责，但可以更明确指向 Appendix scope 段落。

---

## 8. Round 11 整体执行顺序（推荐版）

### 阶段 1（无 GPU，1.5h）

```
Day 0:
  ├── 任务：P3（Contributions 降级）+ P5（Prop 2 局限）
  ├── 工时：1.5h
  └── 产物：3 个 tex 文件的 Edit
```

### 阶段 2（GPU 探查日，1 天）

```
Day 1:
  ├── 上午：P0 步骤 1-2（仓库探查 + 适配代码）
  │   └── 产物：third_party/best_route/, eco_thinker/policies/best_route_adapter.py
  ├── 下午：P0 步骤 3（运行）
  │   └── GPU 时间 ≈ 4-6 小时
  └── 产物：research/local_validation/2026-04-30_best_route_baseline/main_summary.json
```

### 阶段 3（论文整合日，0.5 天）

```
Day 2 上午:
  ├── 任务：P0 步骤 4（论文表格回填 + 文字调整）
  ├── 编译验证（pdflatex × 4）
  └── 产物：main_round11.pdf（预计 38-39 页）
```

### 阶段 4（可选，半天）

```
Day 2 下午（可选）:
  ├── 任务：P2（Lewis-Lim confidence-CoT）
  ├── GPU 时间 ≈ 2 小时
  └── 产物：tab:broad_benchmark_summary 中替换 Confidence/Early-stop 行
```

---

## 9. 验收标准

Round 11 完成后预期 paper 状态：

| 维度 | Round 10 | Round 11（保守）| Round 11（激进）|
|---|---:|---:|---:|
| 页数 | 37 | 38–39 | 39–40 |
| 主表 baseline 数 | 7 | **9**（+BEST-Route + same-budget 公平对照重命名） | **10**（再加 Lewis-Lim 2025）|
| 外部 SOTA 复现 | 0 | **1**（BEST-Route）| **2**（+ Lewis-Lim）|
| Contributions proxy 第 6 条 | 半正面贡献 | **降级为负面结果** | 同 |
| Prop 2 scope 明确标注 | 部分 | **完整** | 同 |
| 综合评分预估 | 7.8 | **8.2** | **8.4** |

---

## 10. 资源依赖

| 资源 | 需求 | 备注 |
|---|---|---|
| GPU | 1 GPU 日（保守） / 1.5 GPU 日（激进） | 远端 RTX 4090 已可用 |
| 磁盘 | < 1GB（仓库 + 模型权重）| 复用现有 hf_cache |
| 网络 | clone GitHub 仓库 | 需 git access |
| 人工 | 0.5 天审阅 BEST-Route 算法对接 | 可并行 |

---

## 11. 风险登记

| 风险 | 概率 | 影响 | 缓解 |
|---|---|---|---|
| BEST-Route 未开源 | 中 | 高 | 用论文 §4 伪码近似复现，明确标注 |
| BEST-Route 在我们 target 上表现优于 SASC | 低-中 | 中 | 这反而是好结果——证明 in-distribution 上 SOTA 有效，但异构 shift 下败给 SASC（pivot 论文叙事） |
| GPU 时间超预算 | 低 | 中 | 先跑 8 主协议环境，宽广 15 cases 第二批 |
| Lewis-Lim 算法实现困难 | 低 | 低 | 已有 log_prob 字段，复用现有数据；若失败移到 Round 12 |
| Round 11 修订破坏 Round 10 编译 | 低 | 高 | 每次修改后立即编译验证；保留 main_round10.pdf 作回滚点 |

---

## 12. 与早前文档的关系

| 文档 | 关系 |
|---|---|
| `PAPER_REVIEW_AND_BASELINE_GAP_2026-04-27.md` | Round 11 直接执行其 P0/P2/P3/P5 |
| `EXECUTION_RECORD.md` | Round 11 复用其数据加载约定（source_target_predictions schema） |
| `FOLLOWUP_FINDINGS.md` | Round 11 不动 mixture penalty 公式，但 SASC 对照表会用到 Extended 协议数据 |
| `ROUND10_PATCH_PROPOSAL.md` | Round 11 不再增加 §3 内容，仅追加 §4 / §2 baseline 表 |
| `ROUND10_APPLICATION_LOG.md` | Round 11 应用日志将另写 `ROUND11_APPLICATION_LOG.md` |

---

## 13. 跟进任务清单（Round 11 完成时打勾）

阶段 1（无 GPU）：
- [ ] P3：Contributions 第 6 条降级为负面结果
- [ ] P5：Prop 2 局限明确标注 Appendix
- [ ] 阶段 1 编译验证

阶段 2（GPU 探查 + 运行）：
- [ ] P0.1：WebFetch arXiv 找 BEST-Route 仓库
- [ ] P0.2：clone 到 third_party/
- [ ] P0.3：写 eco_thinker/policies/best_route_adapter.py
- [ ] P0.4：跑主协议（8 envs × 14 policies × 256 samples）
- [ ] P0.5：跑 Extended 协议（5 envs）
- [ ] P0.6：跑宽广基准（15 cases）

阶段 3（论文整合）：
- [ ] P0.7：在 tab:main_summary 增 BEST-Route 行
- [ ] P0.8：在 tab:broad_benchmark_summary 增 BEST-Route 行
- [ ] P0.9：§4 文字调整（SASC vs BEST-Route 对照分析）
- [ ] P0.10：§2 Related Work 从"未复现"改为"复现并对比"
- [ ] 编译验证（pdflatex × 4）+ main_round11.pdf 快照

阶段 4（可选）：
- [ ] P2.1：写 lewis_lim_confidence_cot.py
- [ ] P2.2：跑全部环境
- [ ] P2.3：tab:broad_benchmark_summary 行替换
- [ ] 编译验证 main_round11_final.pdf

阶段 5（提交）：
- [ ] 写 ROUND11_APPLICATION_LOG.md
- [ ] 更新 PAPER_OVERVIEW（合并 Round 10/11 累计变化）
- [ ] 等待用户 git commit 授权

---

## 14. 不在 Round 11 范围

明确不做：
- DiffAdapt 复现（推迟到 Round 12）
- 代码生成 / 摘要任务扩展（不是 baseline 强度问题）
- 重新跑 main protocol 主表（Round 10 已稳定）
- 改 references.bib（无新外部引用需求，BEST-Route/Lewis-Lim 已在 Round 9 引用）

---

## 15. Round 11 完成时的目标声明

> Round 11 完成后，paper 应能直面审稿人 "你们 baseline 都是自实现的轻量版" 的质疑：
> - **回应**：我们复现了 BEST-Route（ICML 2025 SOTA）的官方实现并在 23 环境跑全 zero-shot 迁移；
> - **结果**：BEST-Route 在 in-distribution 单 target 上具竞争力，但在异构 mixed-target 协议下败给 SASC——这正是论文的核心叙事；
> - **附加**：Lewis-Lim 2025 confidence-CoT 复现（如完成 P2）作为 §4.6 log-prob proxy 失败的合法对比点；
> - **proxy 重定位**：第 6 contribution 降级为"structured negative result"，避免自相矛盾。

完成上述目标后，Round 11 综合评分预期 **8.2–8.4**，进入 ICLR oral 竞争区间（典型 oral 阈值 8.0+）。

---

*本计划是 Round 11 执行的唯一参考文档。任何偏离本计划的执行都应在 ROUND11_APPLICATION_LOG.md 中明确说明原因。*
