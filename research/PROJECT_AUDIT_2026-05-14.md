# Project Audit - 2026-05-14

审计对象: `Auto-claude-code-research-in-sleep`

本地路径: `e:\Users\Administrator\Desktop\aotoresearch\Auto-claude-code-research-in-sleep`

日期/时区: 2026-05-14, Asia/Shanghai

## 0. 结论摘要

项目已经从“搭框架/跑探索”进入“论文级结果包整理”阶段。`eco_thinker/` 有完整的预算、解析、标签、路由器、SASC、lm-eval 任务和结果生成脚本；`paper/` 有主文、附录和已编译 PDF；`research/` 有大量实验追踪和最终 claim set。当前最可信的论文主证据仍应按 `research/FINAL_CLAIM_SET_2026-05-06.md` 锁定: R099 是主证据，R104 是当前代码可复现性检查，R106 只能作为附录边界证据。

最大问题不是“代码完全没做完”，而是复现与交付风险: 历史命令记录含明文密码、README 仍引用当前缺失的 `tools/` 和 `templates/`、本地环境与声明漂移、`third_party/lm-eval` 缺失、没有 `tests/` 测试目录、任务注册与论文环境表存在 T4 模型不一致。论文表述需要继续守住边界: SASC 是结构诊断下的小样本校准方案，不是通用 router leaderboard；BEST-Route 是 BO1 边界比较，不是完整 best-of-n 复现。

## 1. 本次计划和状态

| 步骤 | 状态 | 说明 |
|---|---:|---|
| 盘点仓库结构、配置、文档和历史记录入口 | 完成 | 读取顶层文件、`.gitignore`、环境文件、README、AGENTS、复现记录。 |
| 阅读核心代码、实验脚本、测试和研究产物 | 完成 | 重点阅读 `eco_thinker/`、`paper/`、`research/` 的核心入口和最终结论文档。 |
| 运行静态检查、脚本验证或可用轻量验证 | 完成 | 已跑 `compileall`、解析器回归、栈检查、任务检查、pytest。 |
| 整理当前进度、缺陷风险和改进建议 | 完成 | 按安全、复现、代码、实验、论文分层归纳。 |
| 把操作记录、分析结论和计划写入项目文档 | 完成 | 本文件即审计记录。 |

## 2. 审计范围

已覆盖:

- 顶层配置: `README.md`、`README_CN.md`、`AGENTS.md`、`.gitignore`、`environment.yml`、`requirements.txt`、`REPRODUCIBILITY_NOTES.md`。
- 核心代码: `eco_thinker/` 下预算、模型适配、特征、标签、解析器、任务、策略、SASC、脚本。
- 任务配置: `eco_thinker/lm_eval_tasks/*.yaml`。
- 论文材料: `paper/main.tex`、`paper/sections/*.tex`、已存在 PDF。
- 研究记录: `research/EXPERIMENT_TRACKER.md`、`research/FINAL_CLAIM_SET_2026-05-06.md`、实验命令记录、评审和改进计划。
- 本地轻量验证: Python 可用性、语法编译、解析器回归、栈检查、任务注册检查、pytest 收集。

未覆盖或未执行:

- 未 SSH 到远程服务器，未同步代码，未启动 GPU 远程实验。
- 未重新下载数据集或模型。
- 未重新编译论文 PDF。
- 未逐字审阅所有 538 个 `research/*.md` 文档和所有历史生成物，但已读取关键索引、最终 claim set、tracker、审稿/改进文档和命令记录。

## 3. 操作和命令记录

### 3.1 技能/流程读取

```powershell
Get-Content -Raw C:\Users\Administrator\.codex\skills\using-superpowers\SKILL.md
Get-Content -Raw C:\Users\Administrator\.codex\skills\writing-plans\SKILL.md
Get-Content -Raw C:\Users\Administrator\.codex\skills\systematic-debugging\SKILL.md
Get-Content -Raw C:\Users\Administrator\.codex\skills\verification-before-completion\SKILL.md
```

### 3.2 仓库入口和工作区状态

```powershell
Get-Location
git status --short --branch
rg --files
Get-ChildItem -Force
Get-ChildItem -Directory | Sort-Object LastWriteTime -Descending | Select-Object Name, LastWriteTime
Get-ChildItem -Recurse -File | Group-Object Extension | Sort-Object Count -Descending | Select-Object Count, Name -First 30
Get-ChildItem -Recurse -File -Include *.py,*.yml,*.yaml,*.md,*.tex | Measure-Object
rg --files -g '!*.pyc' -g '!__pycache__/**' -g '!.git/**' -g '!.venv/**' -g '!hf_cache/**' -g '!hf_cache_testonly/**' -g '!data/**'
rg --files -g '!*.pyc' -g '!__pycache__/**' -g '!.git/**' -g '!.venv/**' -g '!hf_cache/**' -g '!hf_cache_testonly/**' -g '!data/**' | Measure-Object
```

关键结果:

- 当前分支: `codex/r106-answer-confidence-upload`。
- 工作区很脏: README、论文、skills、`.gitignore` 有修改，`templates/` 和 `tools/` 多个文件处于删除状态，还有大量 untracked 研究/论文/第三方生成物。
- 排除 `.git`、`.venv`、缓存、`data/`、`__pycache__` 和 `.pyc` 后，仍有 2497 个文件。

### 3.3 顶层文档和环境配置

```powershell
Get-Content -Raw README.md
Get-Content -Raw README_CN.md
Get-Content -Raw AGENTS.md
Get-Content -Raw .gitignore
Get-Content -Raw environment.yml
Get-Content -Raw requirements.txt
Get-Content -Raw REPRODUCIBILITY_NOTES.md
rg -n "templates/|tools/|E:\\anaconda3|TODO|CLAUDE|Claude|Codex|ssh|remote|hf_cache|dataset_cache" README.md README_CN.md AGENTS.md REPRODUCIBILITY_NOTES.md .gitignore
rg -n "templates/|tools/" README.md README_CN.md AGENTS.md REPRODUCIBILITY_NOTES.md
```

关键结果:

- `environment.yml` 目标是 Python 3.10、CUDA 11.8、PyTorch 2.3.1。
- `requirements.txt` 是 pip fallback，核心依赖已 pin。
- README/README_CN 仍引用 `templates/`、`tools/` 和 `bash ./tools/install_codex_skills.sh`，但当前 `tools/` 和 `templates/` 路径不存在。
- `AGENTS.md` 要求远程同步 `eco_thinker/`、`research/`，并在 `tools/` 存在时同步 `tools/`。

### 3.4 核心代码阅读

```powershell
rg --files eco_thinker -g '*.py' -g '!__pycache__/**'
rg --files eco_thinker -g '*.py' -g '!__pycache__/**' | Measure-Object
Get-Content -Raw eco_thinker\README.md
Get-Content -Raw eco_thinker\records.py
Get-Content -Raw eco_thinker\selection.py
rg -n "^(class|def) |^@dataclass|TODO|FIXME|pass|NotImplemented|raise NotImplemented" eco_thinker -g '*.py' -g '!__pycache__/**'
rg -n "TODO|FIXME|XXX|HACK|stub|placeholder|not implemented|NotImplemented|raise RuntimeError|print\(" eco_thinker paper research -g '*.py' -g '*.md' -g '*.tex'
Get-Content -Raw eco_thinker\budgets\base.py
Get-Content -Raw eco_thinker\budgets\presets.py
Get-Content -Raw eco_thinker\analysis\metrics.py
Get-Content -Raw eco_thinker\models\base.py
Get-Content -Raw eco_thinker\models\hf_adapter.py
Get-Content -Raw eco_thinker\features\base.py
Get-Content -Raw eco_thinker\features\prompt.py
Get-Content -Raw eco_thinker\labels\utility.py
Get-Content -Raw eco_thinker\labels\base.py
Get-Content -Raw eco_thinker\parsers\numeric.py
Get-Content -Raw eco_thinker\tasks\specs.py
Get-Content eco_thinker\policies\stub.py -TotalCount 520
Get-Content eco_thinker\policies\structure_aware.py -TotalCount 520
Get-Content -Raw eco_thinker\policies\__init__.py
Get-Content -Raw eco_thinker\policies\base.py
Get-Content -Raw eco_thinker\tasks\lm_eval_tasks.py
Get-Content -Raw eco_thinker\scripts\check_stack.py
```

关键结果:

- `eco_thinker` 共有 61 个 Python 源文件。
- `policies/stub.py` 虽名为 stub，但实际包含大量生产路由器逻辑，包括固定预算、全局均值、环境均值、prompt bucket、difficulty、confidence early-stop、Lewis-Lim 风格 confidence router、delta utility ridge、threshold、group robust、support calibrated、source composition aware、value risk fallback 等。
- `structure_aware.py` 实现 SASC/结构感知选择、候选选择、proxy 打分等，是当前论文主张的重要代码支撑。
- `hf_adapter.py` 可用但对 HF 模型结构有假设，后续应在真实模型上做兼容性回归。

### 3.5 任务配置和任务注册

```powershell
Get-Content -Raw eco_thinker\configs\default.yaml
Get-Content -Raw eco_thinker\configs\datasets.yaml
Get-Content -Raw eco_thinker\configs\dataset_prep.yaml
Get-ChildItem eco_thinker\lm_eval_tasks
Get-Content -Raw eco_thinker\lm_eval_tasks\README.md
Get-Content -Raw eco_thinker\lm_eval_tasks\gsm8k_direct.yaml
Get-Content -Raw eco_thinker\lm_eval_tasks\eco_strategyqa_direct.yaml
Get-Content -Raw eco_thinker\lm_eval_tasks\eco_math500_structured_cot.yaml
rg --files eco_thinker\lm_eval_tasks -g '*.yaml' | Measure-Object
rg -n "T4:|Qwen/Qwen2\.5-7B|Qwen2\.5-3B|Qwen/Qwen2\.5-3B" eco_thinker\tasks\specs.py paper\sections\A_appendix.tex
rg -n "THIRD_PARTY_LM_EVAL_DIR|third_party/lm-eval|lm-eval editable" eco_thinker\tasks\lm_eval_tasks.py eco_thinker\scripts\check_stack.py README.md REPRODUCIBILITY_NOTES.md
```

关键结果:

- 当前有 26 个 custom lm-eval YAML。
- `eco_thinker/lm_eval_tasks/README.md` 只列了较早任务子集，和实际 YAML 数量不同步。
- `eco_thinker/tasks/specs.py` 中 T4 是 `Qwen/Qwen2.5-7B-Instruct`，但 `paper/sections/A_appendix.tex:19` 写的是 `Qwen2.5-3B-Instruct`。这是代码-论文环境定义漂移。
- `eco_thinker/tasks/lm_eval_tasks.py` 和 `check_stack.py` 仍要求 `third_party/lm-eval`，但当前 `third_party/` 只有 `best-route-llm`。

### 3.6 论文和研究记录

```powershell
rg -n "^#|R099|R104|R106|BEST|Lewis|DiffAdapt|SASC|pending|score|verdict" PAPER_OVERVIEW_2026-04-23.md PAPER_IMPROVEMENT_PLAN*.md PAPER_REVIEW_AND_BASELINE_GAP_2026-04-27.md WORK_ASSESSMENT*.md GROUP_MEETING*.md INNOVATION_ANALYSIS.md research\EXPERIMENT_TRACKER.md research\FINAL_CLAIM_SET_2026-05-06.md research\项目已完成工作记录.md
Get-Content -Raw -Encoding UTF8 paper\main.tex
Get-Content -Raw -Encoding UTF8 paper\sections\0_abstract.tex
Get-Content -Raw -Encoding UTF8 paper\sections\1_introduction.tex
Get-Content -Raw -Encoding UTF8 paper\sections\2_related_work.tex
Get-Content -Raw -Encoding UTF8 paper\sections\3_problem_setup.tex
Get-Content -Raw -Encoding UTF8 paper\sections\4_results.tex
Get-Content -Raw -Encoding UTF8 paper\sections\5_conclusion.tex
Get-Content -Raw -Encoding UTF8 paper\sections\A_appendix.tex
Get-Content -Raw -Encoding UTF8 REVIEW_STATE.json
Get-Content -Raw -Encoding UTF8 AUTO_REVIEW.md
Get-Content -Raw -Encoding UTF8 research\运行命令与实验记录.md
Select-String -Path research\EXPERIMENT_TRACKER.md -Pattern "^\| R" | ForEach-Object { ($_ -split "\|")[8].Trim() } | Group-Object | Sort-Object Count -Descending | Select-Object Count, Name
Select-String -Path research\EXPERIMENT_TRACKER.md -Pattern "REMOTE-BLOCKED|BLOCKED|PENDING|RUNNING|EXCLUDED|SUPERSEDED"
rg --files paper -g '*.tex' | Measure-Object
rg --files research -g '*.md' | Measure-Object
Select-String -Path research\运行命令与实验记录.md -Pattern "--password" | Select-Object LineNumber
```

关键结果:

- `paper/` 有 9 个 `.tex` 源文件；`research/` 有 538 个 `.md` 文件。
- `REVIEW_STATE.json` 标注 `status: completed`，`last_score: 7.0`，`pending_experiments: []`。
- `research/FINAL_CLAIM_SET_2026-05-06.md` 是当前最重要的 claim 边界文档。
- `research/运行命令与实验记录.md` 中多处历史命令包含 `--password` 参数。为避免再次扩散，本报告不复制具体密码文本，只记录风险和行号集合。

### 3.7 本地验证

```powershell
python --version
Get-Command python | Format-List Source,Version
Test-Path tools; Test-Path templates; Test-Path tests; Test-Path third_party\lm-eval
Get-ChildItem -Force third_party
python -m compileall -q eco_thinker
python -m eco_thinker.scripts.check_parser_regressions
python -m eco_thinker.scripts.check_stack
python -m eco_thinker.scripts.inspect_tasks
python -m pytest -q
```

验证结果:

| 命令 | 结果 | 备注 |
|---|---:|---|
| `python --version` | 通过 | 当前是 Python 3.13.5。 |
| `Get-Command python` | 通过 | 来源是 `E:\anaconda3\python.exe`，版本 `3.13.5150.1013`。这和项目声明的 Python 3.10 不一致。 |
| `Test-Path tools; templates; tests; third_party\lm-eval` | 通过执行，结果全 False | 四个关键路径当前都不存在。 |
| `Get-ChildItem -Force third_party` | 通过 | 当前只有 `best-route-llm`。 |
| `python -m compileall -q eco_thinker` | 通过，exit 0 | Python 语法编译通过。 |
| `python -m eco_thinker.scripts.check_parser_regressions` | 通过，exit 0 | 5/5 parser regression passed。 |
| `python -m eco_thinker.scripts.check_stack` | 失败，exit 1 | `third_party_lm_eval_checkout_present: False`，`cuda_available: False`；lm_eval/transformers/datasets/torch 已安装。 |
| `python -m eco_thinker.scripts.inspect_tasks` | 通过，exit 0 | Task manager validation `ok: True`；列出 S1-S2/T1-T8 和 26 个 YAML。 |
| `python -m pytest -q` | 失败，exit 1 | `no tests ran in 1.48s`，说明当前没有可收集的 pytest 测试。 |

## 4. 当前进度判断

### 4.1 研究和论文进度

- 主论文已成型: `paper/main.tex` 引入 abstract、introduction、related work、problem setup、results、conclusion、appendix，并有 `paper/main.pdf`。
- 当前论文主张很清楚: 不是证明某个通用 router 在所有场景最佳，而是证明 source-target structure matters，并通过 SASC 小样本目标校准、mixture penalty、target taxonomy、broad benchmark、proxy 负结果来支撑。
- `research/FINAL_CLAIM_SET_2026-05-06.md` 已冻结核心证据边界:
  - R099 是主 T12 证据，路径是 `research/benchmark_runs/2026-04-27_105325_extended_bench/`。
  - R104 是当前代码可复现性检查，不替换 R099。
  - R106 是 appendix-only baseline boundary，不进入主表作为完整原文复现。
- `AUTO_REVIEW.md` 和 `REVIEW_STATE.json` 显示内部评审已到 `7.0` 分和 draft-ready 状态，但这不等于可直接提交，还需要复现包和安全清理。

### 4.2 代码进度

- `eco_thinker/` 的核心研究代码已经比较完整:
  - budget: `B0/B1/B2` 预算菜单。
  - parsing: numeric/answer key 解析和回归脚本。
  - labels: utility/oracle/regret 计算。
  - tasks: pilot environment registry、lm-eval YAML task 管理。
  - policies: fixed、learned、rule、confidence、delta、group robust、support calibrated、SASC、value-risk fallback 等。
  - scripts: stack check、task inspect、label build、benchmark/run/figure/table generation 等。
- 代码不是空架子。最需要整理的是命名、模块边界、测试和文档对齐。

### 4.3 实验进度

- `research/EXPERIMENT_TRACKER.md` 记录到 R106，状态大多是 `LOCAL-ANALYZED`、`REMOTE-PILOT-DONE`、`SUPERSEDED` 和若干 shutdown-confirmed。
- 阻塞或特殊状态仍存在，例如 R092/R103 有 remote-blocked 记录，R080 gated Llama 403 被排除。
- tracker 表中个别字段含 `|`，简单脚本按 pipe 切列会错位，后续若要自动化生成状态汇总，需要先转义或迁移到 CSV/JSONL。

## 5. 缺陷和风险清单

| 优先级 | 问题 | 证据 | 影响 | 建议 |
|---|---|---|---|---|
| P0 | 历史命令记录含明文密码 | `research/运行命令与实验记录.md` 多行包含 `--password`，已用行号检查确认 | 安全风险，且和 AGENTS “模板不含凭据”的原则冲突 | 立即轮换远程密码/密钥；从文档中删除或脱敏；如已进入 git 历史，需要用 history rewrite 或至少停止传播该历史。 |
| P0 | README 引用缺失目录 | `README.md:44-46,73,137-140`，`README_CN.md:44-46,73,137-140`；`Test-Path tools/templates` 为 False | 新用户按 README 操作会失败；远程部署工具链不可复现 | 恢复 `tools/` 和 `templates/`，或改写 README/中文 README/AGENTS，让它们反映当前真实结构。 |
| P0 | 没有 pytest 测试 | `Test-Path tests` 为 False；`python -m pytest -q` 输出 `no tests ran` | 核心 parser/router/table 逻辑缺少自动回归保护 | 建立 `tests/`，先覆盖 parser、utility、environment registry、router 选择、SASC 和 table builders。 |
| P1 | 本地环境声明漂移 | AGENTS/REPRO 说 `E:\anaconda3\python.exe` 缺失，但当前存在 Python 3.13.5；项目要求 Python 3.10 | 复现记录会误导；Python 3.13 不是目标环境 | 更新环境说明: 当前系统 Python 只用于轻量审计，正式复现仍需 `conda env create -f environment.yml`。 |
| P1 | `third_party/lm-eval` 缺失但代码要求存在 | `check_stack` exit 1；`third_party` 仅有 `best-route-llm` | 栈检查失败，远程复现脚本可能中断 | 二选一: 恢复 editable `third_party/lm-eval` checkout，或改 `check_stack/lm_eval_tasks.py` 兼容 pip 安装的 `lm_eval`。 |
| P1 | 代码-论文环境定义不一致 | `eco_thinker/tasks/specs.py:69` T4 是 Qwen2.5-7B，`paper/sections/A_appendix.tex:19` T4 是 Qwen2.5-3B | 审稿/复现时会质疑环境表和代码注册不一致 | 明确 T4 canonical spec，以论文和最终 claim set 为准更新代码或附录，并记录历史原因。 |
| P1 | `policies/stub.py` 命名和体量不匹配 | 文件名是 stub，但包含生产 router 逻辑 | 可读性和可信度受损，容易让评审或协作者误判代码成熟度 | 重命名为 `routers.py` 或拆成 `baselines.py`、`delta.py`、`confidence.py`、`risk.py` 等。 |
| P1 | cache/venv/generated artifacts 让工作区非常大且脏 | 顶层有 `.venv/`、`hf_cache/`、`hf_cache_testonly/`、大量 `__pycache__`、paper backup、untracked research artifacts | 审计、同步、提交、远程 rsync 都更慢更危险 | 保持 `.gitignore`，清理未跟踪缓存；将需要保留的结果做 manifest，而不是散落在工作区。 |
| P2 | `eco_thinker/lm_eval_tasks/README.md` 落后 | 实际 26 个 YAML，README 只覆盖早期子集 | 用户不知道完整任务集，复现实验容易漏任务 | 自动生成或手工更新任务 README。 |
| P2 | `dataset_prep.yaml` 默认 cache 在仓库内 | `cache_dir: hf_cache`；AGENTS 推荐远程 `/root/autodl-tmp/hf_cache` | 容易把模型/数据缓存污染进仓库或 rsync | 默认改为环境变量或远程绝对路径示例，例如 `${HF_HOME}`/`/root/autodl-tmp/hf_cache`。 |
| P2 | tracker Markdown 不利于机器解析 | 有字段含 pipe，简单 split 会错位 | 自动汇总状态和生成图表容易出错 | 维护 `EXPERIMENT_TRACKER.jsonl` 或 CSV，Markdown 作为渲染产物。 |
| P2 | StrategyQA YAML 使用 train 作为 test split | `eco_strategyqa_direct.yaml` 等配置 | 容易被误解为泄漏或不标准评估 | 在 README/论文附录中明确这是 label availability/protocol choice，或替换为标准可评估 split。 |
| P2 | HF adapter 对模型内部结构有假设 | `hf_adapter.py` 使用 base model prefix 和 `last_hidden_state` | 对不同 HF causal LM 可能失效 | 加 mock/unit test 和至少一个小模型 smoke test；对不支持 hidden state 的模型给明确错误。 |

## 6. 改进计划

### P0: 今天应先处理

1. 安全清理:
   - 轮换远程密码或改为 SSH key。
   - 脱敏 `research/运行命令与实验记录.md` 中所有 `--password` 参数。
   - 检查是否进入 git 历史；如果已进入，需要决定是否做 history rewrite。

2. 恢复或修正文档入口:
   - 如果 `tools/`、`templates/` 是误删，恢复它们。
   - 如果项目已迁移到无 `tools/`/`templates/` 结构，更新 README、README_CN、AGENTS、REPRODUCIBILITY_NOTES。

3. 建立最小测试入口:
   - 新增 `tests/test_parser.py`，迁移 `check_parser_regressions` 的 5 个 case。
   - 新增 `tests/test_task_specs.py`，检查 S/T 环境注册和论文表一致。
   - 新增 `tests/test_utility.py`，覆盖 utility/oracle/regret。
   - 目标是 `python -m pytest -q` 不再是 “no tests ran”。

### P1: 本地可复现整理

1. 新建目标环境:
   - `conda env create -f environment.yml`
   - `conda activate eco-thinker`
   - `python -m eco_thinker.scripts.check_stack`

2. 解决 `third_party/lm-eval` 策略:
   - 若要复现历史 remote path，恢复 `third_party/lm-eval` editable checkout。
   - 若要简化交付，改代码支持 pip `lm_eval`，并把 `check_stack` 的 next steps 改得更精确。

3. 同步环境注册和论文:
   - 核对 T4 模型到底是 Qwen2.5-3B 还是 Qwen2.5-7B。
   - 将 `eco_thinker/tasks/specs.py`、附录环境表、final claim set、tracker 统一。
   - 如果 R099/R104/R106 使用不同模型，必须在表注和 manifest 中明示。

### P2: 代码维护性

1. 拆分 `eco_thinker/policies/stub.py`:
   - `fixed.py`
   - `confidence.py`
   - `delta.py`
   - `group_robust.py`
   - `value_risk.py`
   - `structure_aware.py` 保留 SASC 相关。

2. 给关键脚本加 dry-run 和 manifest:
   - 所有生成论文表/图的脚本输出 commit hash、命令、输入结果目录、环境信息。
   - 让 `research/FINAL_CLAIM_SET_2026-05-06.md` 能追溯到精确生成命令。

3. 清理缓存:
   - 保留 `.gitignore` 中的缓存规则。
   - 将本地 `.venv`、`hf_cache`、`hf_cache_testonly`、`__pycache__` 从工作树清掉或移到仓库外。

### P3: 论文提交前

1. Claim-boundary pass:
   - 主文只使用 R099 主证据。
   - R104 写作 reproducibility check。
   - R106 写作 appendix boundary baseline，不作为完整 Lewis-Lim/DiffAdapt/BEST-Route 复现。

2. 表格/附录一致性 pass:
   - 每个表格都要有结果目录、n、模型、prompt、预算菜单、utility 定义。
   - broad benchmark 和 target taxonomy 的 28/28 claim 要能从脚本重建。

3. 论文构建:
   - 在可用 TeX 工具链上重新编译 `paper/main.tex`。
   - 保存 `.log`、PDF、生成命令和 commit hash。

### P4: 远程/GPU

1. 先 smoke test:
   - 同步 `eco_thinker/`、`research/`，以及恢复后的 `tools/`。
   - 使用 `/root/autodl-tmp/hf_cache` 和 `/root/autodl-tmp/dataset_cache`，不要把缓存同步进 repo。
   - 运行小样本 smoke test，再跑任何 paper pilot。

2. 只在必要时重跑昂贵实验:
   - 目前 `FINAL_CLAIM_SET` 已把 R099/R104/R106 边界说清楚。
   - 若只是提交前复现，优先跑当前代码的小样本/表生成验证，不盲目重跑全部 GPU 实验。

## 7. 建议的下一组命令

安全清理前先不要把仓库推送到远端。建议下一步按下面顺序做:

```powershell
# 1. 脱敏前定位所有历史密码参数，只输出行号，避免扩散密码文本
Select-String -Path research\运行命令与实验记录.md -Pattern "--password" | Select-Object LineNumber

# 2. 建立目标环境，不能用当前 Python 3.13 代表正式复现
conda env create -f environment.yml
conda activate eco-thinker
python -m eco_thinker.scripts.check_stack

# 3. 建立 pytest 最小回归入口
New-Item -ItemType Directory -Force tests
python -m pytest -q
```

其中第 3 步的 `New-Item` 只是建议命令，本次审计没有执行。

