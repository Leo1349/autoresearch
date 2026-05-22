$ErrorActionPreference = "Continue"

$RepoRoot = "E:\Users\Administrator\Desktop\Auto-claude-code-research-in-sleep"
$PidFile = Join-Path $RepoRoot "research\paper_improvement\2026-04-23_t11_remote_phi4_bbh4_orchestrator_attempt2.pid"
$MonitorLog = Join-Path $RepoRoot "research\paper_improvement\2026-04-23_t11_remote_monitor.md"
$StdoutLog = Join-Path $RepoRoot "research\paper_improvement\2026-04-23_t11_remote_phi4_bbh4_orchestrator_attempt2.out.log"
$StderrLog = Join-Path $RepoRoot "research\paper_improvement\2026-04-23_t11_remote_phi4_bbh4_orchestrator_attempt2.err.log"
$RemoteRunDir = "/root/autodl-tmp/Auto-claude-code-research-in-sleep/research/benchmark_runs/2026-04-23_194103_extended_bench"
$SshBase = @(
  "-p", "35435",
  "-o", "BatchMode=yes",
  "-o", "StrictHostKeyChecking=no",
  "-o", "ConnectTimeout=15",
  "root@connect.cqa1.seetacloud.com"
)

function Add-Line {
  param([string]$Text)
  Add-Content -Path $MonitorLog -Value $Text -Encoding UTF8
}

function Add-Section {
  param([string]$Title)
  Add-Line ""
  Add-Line "## $Title"
  Add-Line ""
}

New-Item -ItemType Directory -Force -Path (Split-Path $MonitorLog) | Out-Null
if (-not (Test-Path $MonitorLog)) {
  Add-Line "# T11 Remote Monitor"
  Add-Line ""
  Add-Line "Started: $(Get-Date -Format o)"
}

while ($true) {
  $timestamp = Get-Date -Format o
  Add-Section "Status $timestamp"

  $pidValue = $null
  if (Test-Path $PidFile) {
    $pidValue = (Get-Content $PidFile -ErrorAction SilentlyContinue | Select-Object -First 1)
  }
  $proc = $null
  if ($pidValue) {
    $proc = Get-Process -Id $pidValue -ErrorAction SilentlyContinue
  }
  Add-Line "- local orchestrator pid: $pidValue"
  Add-Line "- local orchestrator alive: $([bool]$proc)"

  if (Test-Path $StdoutLog) {
    Add-Line "- stdout tail:"
    Add-Line '```text'
    Get-Content $StdoutLog -Tail 8 | ForEach-Object { Add-Line $_ }
    Add-Line '```'
  }
  if (Test-Path $StderrLog) {
    $stderrTail = Get-Content $StderrLog -Tail 20
    if ($stderrTail) {
      Add-Line "- stderr tail:"
      Add-Line '```text'
      $stderrTail | ForEach-Object { Add-Line $_ }
      Add-Line '```'
    }
  }

  $remoteCommand = "echo __SCREEN__; screen -ls || true; echo __GPU__; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader || true; echo __RAW__; find $RemoteRunDir/raw -type f -name '*.jsonl' -printf '%s %p\n' 2>/dev/null | sort; echo __SUMMARY__; test -f $RemoteRunDir/phi4_mini.suite_summary.json && tail -n 80 $RemoteRunDir/phi4_mini.suite_summary.json || true; echo __WATCH__; test -f $RemoteRunDir/shutdown_watch.log && tail -n 20 $RemoteRunDir/shutdown_watch.log || true"
  Add-Line "- remote snapshot:"
  Add-Line '```text'
  try {
    & ssh @SshBase $remoteCommand 2>&1 | ForEach-Object { Add-Line $_ }
  } catch {
    Add-Line "REMOTE_SNAPSHOT_ERROR: $($_.Exception.Message)"
  }
  Add-Line '```'

  if (-not $proc) {
    Add-Line ""
    Add-Line "Monitor stopping because local orchestrator is no longer alive."
    break
  }

  Start-Sleep -Seconds 600
}
