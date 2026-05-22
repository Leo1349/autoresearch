from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import tarfile
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass
class WatchSnapshot:
    timestamp: float
    main_done: bool
    post_done: bool
    main_screen_running: bool
    post_screen_running: bool
    remote_gpu_status: str
    main_log_tail: str
    post_log_tail: str
    action: str
    archive_downloaded: bool = False
    shutdown_confirmed: bool = False
    notes: list[str] | None = None


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Watch the paper-improvement remote run, archive commands/code/results locally, "
            "then shut down the remote host after preservation completes."
        )
    )
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--user", required=True)
    parser.add_argument("--remote-code-dir", required=True)
    parser.add_argument("--main-session", required=True)
    parser.add_argument("--post-session", required=True)
    parser.add_argument("--main-log", required=True)
    parser.add_argument("--post-log", required=True)
    parser.add_argument("--local-archive-dir", type=Path, required=True)
    parser.add_argument("--poll-seconds", type=int, default=60)
    parser.add_argument("--tail-lines", type=int, default=40)
    parser.add_argument(
        "--shutdown",
        action="store_true",
        help="Issue remote shutdown after local preservation succeeds.",
    )
    parser.add_argument(
        "--remote-archive-name",
        default="/tmp/paper_improvement_2026-04-21_artifacts.tar.gz",
        help="Remote tar.gz path used for preservation.",
    )
    parser.add_argument(
        "--preserve-path",
        action="append",
        default=[],
        help="Relative path under remote-code-dir to preserve. Repeat as needed.",
    )
    return parser.parse_args()


def _run(
    command: list[str],
    *,
    command_log: Path,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    command_log.parent.mkdir(parents=True, exist_ok=True)
    with command_log.open("a", encoding="utf-8") as handle:
        handle.write(f"[{timestamp}]$ {' '.join(command)}\n")
    result = subprocess.run(
        command,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )
    with command_log.open("a", encoding="utf-8") as handle:
        if result.stdout:
            handle.write(result.stdout)
            if not result.stdout.endswith("\n"):
                handle.write("\n")
        if result.stderr:
            handle.write("[stderr]\n")
            handle.write(result.stderr)
            if not result.stderr.endswith("\n"):
                handle.write("\n")
        handle.write(f"[exit_code]={result.returncode}\n")
    if check and result.returncode != 0:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(command)}\n{result.stderr}"
        )
    return result


def _ssh(
    args: argparse.Namespace,
    remote_command: str,
    *,
    command_log: Path,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    return _run(
        [
            "ssh",
            "-p",
            str(args.port),
            f"{args.user}@{args.host}",
            remote_command,
        ],
        command_log=command_log,
        check=check,
    )


def _scp_from(
    args: argparse.Namespace,
    remote_path: str,
    local_path: Path,
    *,
    command_log: Path,
) -> None:
    local_path.parent.mkdir(parents=True, exist_ok=True)
    _run(
        [
            "scp",
            "-P",
            str(args.port),
            f"{args.user}@{args.host}:{remote_path}",
            str(local_path),
        ],
        command_log=command_log,
        check=True,
    )


def _extract_between(text: str, start: str, end: str | None = None) -> str:
    if start not in text:
        return ""
    tail = text.split(start, 1)[1]
    if end and end in tail:
        tail = tail.split(end, 1)[0]
    return tail.strip()


def _poll_remote(args: argparse.Namespace, *, command_log: Path) -> dict[str, Any]:
    tail_lines = max(1, int(args.tail_lines))
    script = f"""
set -euo pipefail
cd {shlex.quote(args.remote_code_dir)}
echo "__MAIN_DONE__"
if grep -q 'ALL_DONE' {shlex.quote(args.main_log)} 2>/dev/null; then echo YES; else echo NO; fi
echo "__POST_DONE__"
if grep -q 'POST_DONE' {shlex.quote(args.post_log)} 2>/dev/null; then echo YES; else echo NO; fi
echo "__SCREEN__"
screen -ls || true
echo "__GPU__"
nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv,noheader || true
echo "__MAIN_TAIL__"
tail -n {tail_lines} {shlex.quote(args.main_log)} 2>/dev/null || true
echo "__POST_TAIL__"
tail -n {tail_lines} {shlex.quote(args.post_log)} 2>/dev/null || true
"""
    result = _ssh(
        args,
        f"bash -lc {shlex.quote(script)}",
        command_log=command_log,
        check=True,
    )
    output = result.stdout
    screen_text = _extract_between(output, "__SCREEN__", "__GPU__")
    gpu_text = _extract_between(output, "__GPU__", "__MAIN_TAIL__")
    main_tail = _extract_between(output, "__MAIN_TAIL__", "__POST_TAIL__")
    post_tail = _extract_between(output, "__POST_TAIL__")
    return {
        "main_done": "__MAIN_DONE__\nYES" in output,
        "post_done": "__POST_DONE__\nYES" in output,
        "main_screen_running": args.main_session in screen_text,
        "post_screen_running": args.post_session in screen_text,
        "remote_gpu_status": gpu_text,
        "main_log_tail": main_tail,
        "post_log_tail": post_tail,
    }


def _write_status(path: Path, snapshot: WatchSnapshot) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(asdict(snapshot), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def _build_remote_archive(args: argparse.Namespace, *, command_log: Path) -> None:
    preserve_paths = args.preserve_path[:]
    if not preserve_paths:
        raise ValueError("At least one --preserve-path is required.")
    quoted_paths = " ".join(shlex.quote(path) for path in preserve_paths)
    manifest_path = "research/paper_improvement/2026-04-21_remote_preservation_manifest.txt"
    archive_path = args.remote_archive_name
    checksum_path = f"{archive_path}.sha256"
    script = f"""
set -euo pipefail
cd {shlex.quote(args.remote_code_dir)}
mkdir -p research/paper_improvement
paths=({quoted_paths})
existing=()
for path in "${{paths[@]}}"; do
  if [ -e "$path" ]; then
    existing+=("$path")
  fi
done
if [ "${{#existing[@]}}" -eq 0 ]; then
  echo "No preserve paths found." >&2
  exit 1
fi
printf '%s\\n' "${{existing[@]}}" > {shlex.quote(manifest_path)}
tar -czf {shlex.quote(archive_path)} "${{existing[@]}}" {shlex.quote(manifest_path)}
sha256sum {shlex.quote(archive_path)} > {shlex.quote(checksum_path)}
"""
    _ssh(
        args,
        f"bash -lc {shlex.quote(script)}",
        command_log=command_log,
        check=True,
    )


def _probe_remote_online(args: argparse.Namespace, *, command_log: Path) -> bool:
    result = _run(
        [
            "ssh",
            "-p",
            str(args.port),
            "-o",
            "ConnectTimeout=10",
            f"{args.user}@{args.host}",
            "echo ONLINE",
        ],
        command_log=command_log,
        check=False,
    )
    return result.returncode == 0 and "ONLINE" in result.stdout


def _extract_archive(archive_path: Path, extract_dir: Path) -> None:
    extract_dir.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive_path, "r:gz") as handle:
        handle.extractall(extract_dir)


def main() -> int:
    args = _parse_args()
    local_archive_dir = args.local_archive_dir.resolve()
    local_archive_dir.mkdir(parents=True, exist_ok=True)
    command_log = local_archive_dir / "watcher_command_log.txt"
    status_path = local_archive_dir / "watcher_status.json"
    downloaded_archive = local_archive_dir / Path(args.remote_archive_name).name
    downloaded_checksum = local_archive_dir / f"{downloaded_archive.name}.sha256"
    extract_dir = local_archive_dir / "extracted"

    notes = [
        "Waiting for remote post-analysis completion marker POST_DONE.",
        "After POST_DONE, preserve remote commands/code/results locally before shutdown.",
    ]

    while True:
        poll = _poll_remote(args, command_log=command_log)
        action = "poll"
        if poll["post_done"]:
            action = "preserve"
        elif not poll["post_screen_running"] and not poll["post_done"]:
            action = "post_screen_missing_without_post_done"

        snapshot = WatchSnapshot(
            timestamp=time.time(),
            main_done=bool(poll["main_done"]),
            post_done=bool(poll["post_done"]),
            main_screen_running=bool(poll["main_screen_running"]),
            post_screen_running=bool(poll["post_screen_running"]),
            remote_gpu_status=str(poll["remote_gpu_status"]).strip(),
            main_log_tail=str(poll["main_log_tail"]),
            post_log_tail=str(poll["post_log_tail"]),
            action=action,
            notes=notes,
        )
        _write_status(status_path, snapshot)

        if action == "post_screen_missing_without_post_done":
            raise RuntimeError("Remote post-analysis screen exited before POST_DONE.")
        if action == "preserve":
            break
        time.sleep(max(5, int(args.poll_seconds)))

    _build_remote_archive(args, command_log=command_log)
    _scp_from(args, args.remote_archive_name, downloaded_archive, command_log=command_log)
    _scp_from(
        args,
        f"{args.remote_archive_name}.sha256",
        downloaded_checksum,
        command_log=command_log,
    )
    _extract_archive(downloaded_archive, extract_dir)

    snapshot = WatchSnapshot(
        timestamp=time.time(),
        main_done=True,
        post_done=True,
        main_screen_running=False,
        post_screen_running=False,
        remote_gpu_status="",
        main_log_tail="",
        post_log_tail="",
        action="archive_downloaded",
        archive_downloaded=True,
        notes=notes + ["Remote archive downloaded and extracted locally."],
    )
    _write_status(status_path, snapshot)

    shutdown_confirmed = False
    if args.shutdown:
        _ssh(
            args,
            "sync && shutdown -h now",
            command_log=command_log,
            check=False,
        )
        time.sleep(15)
        shutdown_confirmed = not _probe_remote_online(args, command_log=command_log)

    snapshot = WatchSnapshot(
        timestamp=time.time(),
        main_done=True,
        post_done=True,
        main_screen_running=False,
        post_screen_running=False,
        remote_gpu_status="",
        main_log_tail="",
        post_log_tail="",
        action="done",
        archive_downloaded=True,
        shutdown_confirmed=shutdown_confirmed,
        notes=notes
        + [
            f"Local archive: {downloaded_archive}",
            f"Local extract dir: {extract_dir}",
            f"Shutdown requested: {str(bool(args.shutdown)).lower()}",
        ],
    )
    _write_status(status_path, snapshot)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
