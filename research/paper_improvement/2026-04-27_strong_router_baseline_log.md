# Strong Router Baseline Execution Log (2026-04-27)

This log records every local command, code modification, and experiment result for the strong learned router baseline work. Remote GPU work is intentionally deferred until the remote machine is available.

## Initial Scope

- User request:补齐“缺少真正强 contemporary hidden-state/RL/query-level router 复现对比”的短板。
- Constraint update:远端尚未开启；先执行不需要远端的任务；允许使用多个 agents。
- Local workspace:`e:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep`
- Local Python:`E:\anaconda3\python.exe`
- Start time:`2026-04-27T16:11:30.7385739+08:00`

## Commands

```powershell
Get-Content C:\Users\Administrator\.codex\skills\run-experiment\SKILL.md
ssh -p 35435 root@connect.cqa1.seetacloud.com "nvidia-smi --query-gpu=index,memory.used,memory.total,name --format=csv,noheader"
ssh -p 35435 root@connect.cqa1.seetacloud.com "cd /root/autodl-tmp/Auto-claude-code-research-in-sleep && pwd && git status --short | head -40 && ls -d research/benchmark_runs/2026-04-02_163308_extended_bench 2>/dev/null || true"
Get-Content AGENTS.md
Get-Date -Format o
```

## Observations

- Remote SSH attempts failed with `Connection closed by 198.18.0.64 port 35435`; remote work is deferred.
- Local strong-baseline implementation can proceed using existing label/raw artifacts and source-target router infrastructure.

## Code Changes

Pending.

## Local Results

Pending.

## Remote Follow-up

Pending.
