from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path, PureWindowsPath
from typing import Any


REPO_MARKER = "Auto-claude-code-research-in-sleep"


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Re-run source-target routing for every case in a benchmark manifest."
    )
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument(
        "--allowed-execution-modes",
        default="pilot,smoke,benchmark,bench",
        help="Comma-separated execution modes passed through to run_source_target_router.",
    )
    return parser.parse_args()


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _localize_path(raw_path: str, repo_root: Path) -> Path:
    path = Path(raw_path)
    if path.exists():
        return path

    pure = PureWindowsPath(raw_path)
    parts = list(pure.parts)
    if REPO_MARKER in parts:
        index = parts.index(REPO_MARKER)
        candidate = repo_root.joinpath(*parts[index + 1 :])
        if candidate.exists():
            return candidate

    candidate = repo_root / raw_path
    if candidate.exists():
        return candidate
    return path


def main() -> int:
    args = _parse_args()
    repo_root = Path.cwd().resolve()
    manifest_path = _localize_path(str(args.manifest), repo_root)
    manifest = _read_json(manifest_path)

    output_root = args.output_root.resolve()
    output_root.mkdir(parents=True, exist_ok=True)
    commands_path = output_root / "commands.jsonl"

    updated_cases = []
    with commands_path.open("w", encoding="utf-8") as command_handle:
        for case in manifest["cases"]:
            model_alias = str(case["model_alias"])
            dataset = str(case["dataset"])
            case_output_dir = output_root / "cases" / model_alias / dataset
            label_paths = [
                str(_localize_path(str(path), repo_root))
                for path in (case.get("label_paths") or {}).values()
            ]
            command = [
                sys.executable,
                "-m",
                "eco_thinker.scripts.run_source_target_router",
                *label_paths,
                "--source-environments",
                ",".join(str(item) for item in case["source_environments"]),
                "--target-environments",
                ",".join(str(item) for item in case["target_environments"]),
                "--allowed-execution-modes",
                args.allowed_execution_modes,
                "--output-dir",
                str(case_output_dir),
            ]
            completed = subprocess.run(
                command,
                cwd=str(repo_root),
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
            command_handle.write(
                json.dumps(
                    {
                        "dataset": dataset,
                        "model_alias": model_alias,
                        "returncode": completed.returncode,
                        "command": command,
                        "stdout": completed.stdout,
                        "output_dir": str(case_output_dir),
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
            command_handle.flush()
            if completed.returncode != 0:
                print(completed.stdout)
                return completed.returncode

            updated_case = dict(case)
            updated_case["source_target_predictions"] = str(
                case_output_dir / "source_target_predictions.jsonl"
            )
            updated_case["source_target_dir"] = str(case_output_dir)
            updated_cases.append(updated_case)
            print(f"completed {model_alias}/{dataset}: {case_output_dir}")

    updated_manifest = dict(manifest)
    updated_manifest["source_manifest"] = str(manifest_path)
    updated_manifest["stamp"] = output_root.name
    updated_manifest["cases"] = updated_cases
    (output_root / "benchmark_manifest.json").write_text(
        json.dumps(updated_manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"wrote updated manifest to {output_root / 'benchmark_manifest.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
