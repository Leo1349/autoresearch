# Auto-claude-code-research-in-sleep（ARIS，Codex 优先版）

ARIS 是一套基于纯 `SKILL.md` 文件的轻量科研工作流仓库。

当前这个工作区已经改成 **Codex 优先 / 默认不走 Claude**：

- 主线 `skills/` 已同步为 Codex 原生技能实现。
- 默认执行器是 **Codex CLI**，不是 Claude Code。
- 项目运行配置改为读取 `AGENTS.md`，不再默认依赖 `CLAUDE.md`。
- 飞书/Lark 配置改为 `~/.codex/feishu.json`。

仓库名仍保留上游名字，只是为了兼容原始历史。

## 这个项目是干什么的

它不是 Web 应用，也不是传统 Python 包，而是一组可组合的科研技能和少量可选辅助服务，用来做：

- 文献检索与查新
- 技能搜索与本地安装
- idea 生成与精炼
- 实验规划、部署、监控、结果分析
- 多轮自动评审与修复
- 论文大纲、写作、编译、演讲幻灯片、海报

这个仓库当前默认的执行路径是：

- **执行者**：Codex CLI
- **审稿者**：第二个 Codex agent，或可选的 `llm-chat` / `minimax-chat` MCP

## 目录结构

- [`skills/`](skills/)  
  当前主线 Codex 技能集，默认从这里安装。
- [`skills/skills-codex/`](skills/skills-codex/)  
  保留的上游 Codex 镜像包，供参考。
- [`skills/skills-codex-claude-review/`](skills/skills-codex-claude-review/)  
  仅在你明确想保留 Claude 审稿桥时才需要的兼容层。
- [`mcp-servers/llm-chat/`](mcp-servers/llm-chat/)  
  通用 OpenAI-compatible 审稿 MCP。
- [`mcp-servers/minimax-chat/`](mcp-servers/minimax-chat/)  
  MiniMax 审稿 MCP。
- [`mcp-servers/feishu-bridge/`](mcp-servers/feishu-bridge/)  
  给 Codex 技能使用的本地飞书桥。
- [`templates/`](templates/)  
  研究简报、实验计划、叙事报告、论文大纲模板。
- [`tools/`](tools/)  
  工具脚本，包括 Codex 安装脚本和 arXiv 辅助脚本。

## 快速开始

### 1. 安装 Codex CLI

```bash
npm install -g @openai/codex
codex login
```

### 2. 把 ARIS 技能安装到 `~/.codex/skills`

Windows PowerShell：

```powershell
git clone https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep.git
cd Auto-claude-code-research-in-sleep
powershell -ExecutionPolicy Bypass -File .\tools\install_codex_skills.ps1
```

macOS / Linux：

```bash
git clone https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep.git
cd Auto-claude-code-research-in-sleep
bash ./tools/install_codex_skills.sh
```

### 3. 启动 Codex

```bash
codex -C /path/to/your/project
```

然后在 Codex 中明确点名 skill，例如：

```text
Use the `idea-discovery` skill for "factorized gap in discrete diffusion language models".
Use the `find-skills` skill for "I need a skill for conference poster and slides".
Use the `find-skills` skill for "Install skill from https://github.com/org/research-skills".
Use the `experiment-bridge` skill on the current repository.
Use the `auto-review-loop` skill for the current paper draft.
Use the `paper-writing` skill with NARRATIVE_REPORT.md.
Use the `research-pipeline` skill end to end for "your research direction".
```

如果你的 Codex 环境支持 slash 风格技能触发，也可以继续用相同 skill 名称。

## 运行约定

### 项目配置：`AGENTS.md`

实验相关技能现在默认从 `AGENTS.md` 读取服务器和运行环境信息，例如：

```markdown
## Remote Server
- SSH: `ssh my-gpu-server`
- GPU: 4x A100 (80GB each)
- Conda: `eval "$(/opt/conda/bin/conda shell.bash hook)" && conda activate research`
- Code dir: `/home/user/experiments/`
- code_sync: git
- wandb: true
- wandb_project: my-project
- wandb_entity: my-team
```

### 飞书配置：`~/.codex/feishu.json`

飞书通知是可选功能。Codex 技能现在读取 `~/.codex/feishu.json`。双向交互模式走本地 [`mcp-servers/feishu-bridge/`](mcp-servers/feishu-bridge/)。

## 可选 MCP 服务

- `llm-chat`：接任意 OpenAI-compatible 审稿模型
- `minimax-chat`：接 MiniMax 审稿模型
- `feishu-bridge`：手机通知和 checkpoint 回复
- `claude-review`：仅保留为兼容层，不属于默认 Codex 路径

安装依赖：

```bash
pip install -r mcp-servers/llm-chat/requirements.txt
pip install -r mcp-servers/minimax-chat/requirements.txt
pip install -r mcp-servers/feishu-bridge/requirements.txt
```

## 模板

可直接参考：

- [`templates/RESEARCH_BRIEF_TEMPLATE.md`](templates/RESEARCH_BRIEF_TEMPLATE.md)
- [`templates/EXPERIMENT_PLAN_TEMPLATE.md`](templates/EXPERIMENT_PLAN_TEMPLATE.md)
- [`templates/NARRATIVE_REPORT_TEMPLATE.md`](templates/NARRATIVE_REPORT_TEMPLATE.md)
- [`templates/PAPER_PLAN_TEMPLATE.md`](templates/PAPER_PLAN_TEMPLATE.md)

## 相关文档

- [`docs/CURSOR_ADAPTATION.md`](docs/CURSOR_ADAPTATION.md)
- [`docs/TRAE_ARIS_RUNBOOK_CN.md`](docs/TRAE_ARIS_RUNBOOK_CN.md)
- [`docs/ANTIGRAVITY_ADAPTATION_CN.md`](docs/ANTIGRAVITY_ADAPTATION_CN.md)
- [`docs/LLM_API_MIX_MATCH_GUIDE.md`](docs/LLM_API_MIX_MATCH_GUIDE.md)
- [`docs/MINIMAX_MCP_GUIDE.md`](docs/MINIMAX_MCP_GUIDE.md)
- [`docs/MODELSCOPE_GUIDE.md`](docs/MODELSCOPE_GUIDE.md)

## 兼容性说明

仓库里仍保留了 Claude 相关目录和文档，主要用于兼容和历史参考；但在这个工作区里，它们不再是默认入口。只想要纯 Codex 方案时，直接运行安装脚本，把 `skills/` 安装到 `~/.codex/skills` 即可。
