# Auto-claude-code-research-in-sleep (ARIS, Codex-First)

ARIS is a lightweight research-workflow repository built around plain `SKILL.md` files.

This forked workspace has been switched to **Codex-first / Codex-only by default**:

- The main `skills/` directory now contains the Codex-native versions of the core ARIS skills.
- The default executor is **Codex CLI**, not Claude Code.
- Project runtime configuration now assumes `AGENTS.md` instead of `CLAUDE.md`.
- Feishu/Lark integration now assumes `~/.codex/feishu.json`.

The repository name is unchanged for compatibility with the upstream project history.

## What It Does

ARIS is not a web app or a Python package. It is a collection of composable research skills and optional helper services for:

- literature search and novelty checking
- skill discovery and local skill installation
- idea generation and refinement
- experiment planning, deployment, monitoring, and analysis
- iterative review loops
- paper planning, writing, compiling, slides, and posters

The core idea is still cross-model workflow automation, but the default execution path in this repo is now:

- **Executor**: Codex CLI
- **Reviewer**: a second Codex agent, or an optional MCP reviewer such as `llm-chat` / `minimax-chat`

## Repo Layout

- [`skills/`](skills/)  
  Main Codex-native skill set. This is the default install target.
- [`skills/skills-codex/`](skills/skills-codex/)  
  Upstream mirrored Codex package kept for reference.
- [`skills/skills-codex-claude-review/`](skills/skills-codex-claude-review/)  
  Legacy compatibility overlay if someone explicitly wants a Claude reviewer bridge.
- [`mcp-servers/llm-chat/`](mcp-servers/llm-chat/)  
  Generic OpenAI-compatible reviewer MCP server.
- [`mcp-servers/minimax-chat/`](mcp-servers/minimax-chat/)  
  MiniMax reviewer MCP server.
- [`mcp-servers/feishu-bridge/`](mcp-servers/feishu-bridge/)  
  Local Feishu bridge used by the Codex skills.
- [`templates/`](templates/)  
  Input templates for research briefs, experiment plans, narrative reports, and paper plans.
- [`tools/`](tools/)  
  Utility scripts, including Codex skill installers and arXiv helpers.

## Quick Start

### 1. Install Codex CLI

```bash
npm install -g @openai/codex
codex login
```

### 2. Install ARIS skills into `~/.codex/skills`

Windows PowerShell:

```powershell
git clone https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep.git
cd Auto-claude-code-research-in-sleep
powershell -ExecutionPolicy Bypass -File .\tools\install_codex_skills.ps1
```

macOS / Linux:

```bash
git clone https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep.git
cd Auto-claude-code-research-in-sleep
bash ./tools/install_codex_skills.sh
```

### 3. Start Codex

```bash
codex -C /path/to/your/project
```

Then ask for a skill explicitly, for example:

```text
Use the `idea-discovery` skill for "factorized gap in discrete diffusion language models".
Use the `find-skills` skill for "I need a skill for conference poster and slides".
Use the `find-skills` skill for "Install skill from https://github.com/org/research-skills".
Use the `experiment-bridge` skill on the current repository.
Use the `auto-review-loop` skill for the current paper draft.
Use the `paper-writing` skill with NARRATIVE_REPORT.md.
Use the `research-pipeline` skill end to end for "your research direction".
```

If your Codex environment supports slash-style skill prompts, the same skill names also work in that format.

## Runtime Conventions

### Project config: `AGENTS.md`

Experiment-related skills now look for environment and server settings in `AGENTS.md`, for example:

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

### Feishu config: `~/.codex/feishu.json`

Feishu notifications are optional. The Codex skills read `~/.codex/feishu.json`. Interactive mode uses the local bridge in [`mcp-servers/feishu-bridge/`](mcp-servers/feishu-bridge/).

## Optional MCP Servers

- `llm-chat`: use any OpenAI-compatible review model
- `minimax-chat`: use MiniMax as reviewer
- `feishu-bridge`: mobile notifications and checkpoint replies
- `claude-review`: legacy compatibility only, not part of the default Codex path

Install Python deps per server:

```bash
pip install -r mcp-servers/llm-chat/requirements.txt
pip install -r mcp-servers/minimax-chat/requirements.txt
pip install -r mcp-servers/feishu-bridge/requirements.txt
```

## Templates

See:

- [`templates/RESEARCH_BRIEF_TEMPLATE.md`](templates/RESEARCH_BRIEF_TEMPLATE.md)
- [`templates/EXPERIMENT_PLAN_TEMPLATE.md`](templates/EXPERIMENT_PLAN_TEMPLATE.md)
- [`templates/NARRATIVE_REPORT_TEMPLATE.md`](templates/NARRATIVE_REPORT_TEMPLATE.md)
- [`templates/PAPER_PLAN_TEMPLATE.md`](templates/PAPER_PLAN_TEMPLATE.md)

## Related Docs

- [`docs/CURSOR_ADAPTATION.md`](docs/CURSOR_ADAPTATION.md)
- [`docs/TRAE_ARIS_RUNBOOK_EN.md`](docs/TRAE_ARIS_RUNBOOK_EN.md)
- [`docs/ANTIGRAVITY_ADAPTATION.md`](docs/ANTIGRAVITY_ADAPTATION.md)
- [`docs/LLM_API_MIX_MATCH_GUIDE.md`](docs/LLM_API_MIX_MATCH_GUIDE.md)
- [`docs/MINIMAX_MCP_GUIDE.md`](docs/MINIMAX_MCP_GUIDE.md)
- [`docs/MODELSCOPE_GUIDE.md`](docs/MODELSCOPE_GUIDE.md)

## Legacy Note

Claude-specific materials are still kept in the repository for compatibility and historical reference, but they are no longer the default path in this workspace. If you want a pure Codex setup, install from `skills/` with the provided installer scripts and ignore the Claude overlay directories.
