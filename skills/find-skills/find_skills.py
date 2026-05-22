#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path

EXCLUDED_DIRS = {
    ".system",
    "__pycache__",
    "pdf",
    "shared-references",
    "skills-codex",
    "skills-codex-claude-review",
}

SCAN_SKIP_PARTS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
}


@dataclass
class SkillRecord:
    name: str
    description: str
    repo_path: str | None = None
    installed_path: str | None = None

    @property
    def installed(self) -> bool:
        return self.installed_path is not None


def parse_front_matter(skill_file: Path) -> tuple[str, str]:
    text = skill_file.read_text(encoding="utf-8", errors="ignore")
    name = skill_file.parent.name
    description = ""
    if not text.startswith("---"):
        return name, description

    parts = text.split("---", 2)
    if len(parts) < 3:
        return name, description

    for raw_line in parts[1].splitlines():
        line = raw_line.strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key == "name" and value:
            name = value
        elif key == "description" and value:
            description = value
    return name, description


def find_repo_roots() -> list[Path]:
    roots: list[Path] = []
    seen: set[Path] = set()

    def add_candidate(path: Path) -> None:
        try:
            resolved = path.resolve()
        except OSError:
            return
        if resolved in seen:
            return
        if (resolved / "skills").is_dir():
            seen.add(resolved)
            roots.append(resolved)

    if os.environ.get("ARIS_ROOT"):
        add_candidate(Path(os.environ["ARIS_ROOT"]))

    cwd = Path.cwd()
    for candidate in [cwd, *cwd.parents]:
        add_candidate(candidate)

    script_path = Path(__file__).resolve()
    for candidate in [script_path.parent, *script_path.parents]:
        add_candidate(candidate)

    home = Path.home()
    for candidate in [
        home / "Desktop" / "Auto-claude-code-research-in-sleep",
        home / "auto-claude-code-research-in-sleep",
        home / "repos" / "Auto-claude-code-research-in-sleep",
    ]:
        add_candidate(candidate)

    return roots


def scan_skill_root(root: Path, installed: bool) -> dict[str, SkillRecord]:
    catalog: dict[str, SkillRecord] = {}
    if not root.is_dir():
        return catalog

    for child in sorted(root.iterdir()):
        if not child.is_dir() or child.name in EXCLUDED_DIRS:
            continue
        skill_file = child / "SKILL.md"
        if not skill_file.is_file():
            continue
        name, description = parse_front_matter(skill_file)
        record = catalog.get(name, SkillRecord(name=name, description=description))
        if description and not record.description:
            record.description = description
        if installed:
            record.installed_path = str(child)
        else:
            record.repo_path = str(child)
        catalog[name] = record
    return catalog


def build_catalog(repo_roots: list[Path]) -> dict[str, SkillRecord]:
    combined: dict[str, SkillRecord] = {}

    for root in repo_roots:
        repo_catalog = scan_skill_root(root / "skills", installed=False)
        for name, record in repo_catalog.items():
            current = combined.get(name, SkillRecord(name=name, description=record.description))
            if record.description and not current.description:
                current.description = record.description
            if record.repo_path:
                current.repo_path = record.repo_path
            combined[name] = current

    installed_root = Path.home() / ".codex" / "skills"
    installed_catalog = scan_skill_root(installed_root, installed=True)
    for name, record in installed_catalog.items():
        current = combined.get(name, SkillRecord(name=name, description=record.description))
        if record.description and not current.description:
            current.description = record.description
        if record.installed_path:
            current.installed_path = record.installed_path
        combined[name] = current

    return combined


def is_probable_remote_source(value: str) -> bool:
    lowered = value.lower()
    return lowered.startswith(("http://", "https://", "ssh://", "git@", "file://")) or lowered.endswith(".git")


def is_source_reference(value: str) -> bool:
    return Path(value).expanduser().exists() or is_probable_remote_source(value)


def prepare_source_root(source: str) -> tuple[Path, tempfile.TemporaryDirectory[str] | None]:
    path = Path(source).expanduser()
    if path.exists():
        return path.resolve(), None

    if is_probable_remote_source(source):
        temp_dir = tempfile.TemporaryDirectory(prefix="aris-skill-source-")
        result = subprocess.run(
            ["git", "clone", "--depth", "1", source, temp_dir.name],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            message = result.stderr.strip() or result.stdout.strip() or "git clone failed"
            temp_dir.cleanup()
            raise RuntimeError(message)
        return Path(temp_dir.name).resolve(), temp_dir

    raise FileNotFoundError(f"Source '{source}' was not found.")


def discover_skill_dirs(root: Path) -> list[Path]:
    if (root / "SKILL.md").is_file():
        return [root.resolve()]

    discovered: list[Path] = []
    seen: set[Path] = set()

    for skill_file in root.rglob("SKILL.md"):
        parent = skill_file.parent.resolve()
        if any(part in SCAN_SKIP_PARTS for part in parent.parts):
            continue
        if parent.name in EXCLUDED_DIRS:
            continue
        if parent in seen:
            continue
        seen.add(parent)
        discovered.append(parent)

    discovered.sort(key=lambda item: str(item).lower())
    return discovered


def select_external_skill(source_root: Path, requested_skill: str | None) -> tuple[str, Path]:
    candidates = []
    for candidate_dir in discover_skill_dirs(source_root):
        name, _description = parse_front_matter(candidate_dir / "SKILL.md")
        candidates.append((name, candidate_dir))

    if not candidates:
        raise FileNotFoundError(f"No SKILL.md was found under '{source_root}'.")

    if requested_skill:
        requested = requested_skill.lower()
        matches = [
            (name, path)
            for name, path in candidates
            if name.lower() == requested or path.name.lower() == requested
        ]
        if not matches:
            available = ", ".join(sorted(name for name, _path in candidates))
            raise FileNotFoundError(
                f"Skill '{requested_skill}' was not found in source. Available: {available}"
            )
        return matches[0]

    if len(candidates) == 1:
        return candidates[0]

    available = "\n".join(f"- {name}: {path}" for name, path in candidates)
    raise RuntimeError(
        "Source contains multiple skills. Re-run with --skill.\nAvailable skills:\n" + available
    )


def tokenize(text: str) -> list[str]:
    return [token for token in re.split(r"[^a-z0-9]+", text.lower()) if token]


def score_skill(query: str, record: SkillRecord) -> int:
    if not query.strip():
        return 1

    query_lower = query.lower()
    tokens = tokenize(query)
    score = 0

    if query_lower in record.name.lower():
        score += 20
    if query_lower in record.description.lower():
        score += 12

    for token in tokens:
        if token in record.name.lower():
            score += 8
        if token in record.description.lower():
            score += 4
        if token in (record.repo_path or "").lower():
            score += 1
        if token in (record.installed_path or "").lower():
            score += 1

    if record.installed:
        score += 1
    return score


def render_table(records: list[SkillRecord], scores: dict[str, int]) -> str:
    if not records:
        return "No matching skills found."

    lines = []
    for index, record in enumerate(records, start=1):
        status = "installed" if record.installed else "not installed"
        lines.append(f"{index}. {record.name} [{status}] score={scores[record.name]}")
        if record.description:
            lines.append(f"   {record.description}")
        if record.repo_path:
            lines.append(f"   repo: {record.repo_path}")
        if record.installed_path:
            lines.append(f"   local: {record.installed_path}")
    return "\n".join(lines)


def install_skill(record: SkillRecord, target_root: Path) -> str:
    source = Path(record.repo_path or record.installed_path or "")
    if not source.is_dir():
        raise FileNotFoundError(f"Source for skill '{record.name}' was not found.")

    target_dir = target_root / record.name
    target_dir.mkdir(parents=True, exist_ok=True)
    for item in source.iterdir():
        destination = target_dir / item.name
        if item.is_dir():
            shutil.copytree(item, destination, dirs_exist_ok=True)
        else:
            shutil.copy2(item, destination)

    repo_root = None
    if record.repo_path:
        repo_root = Path(record.repo_path).resolve().parents[1]
    if record.name == "arxiv" and repo_root:
        fetch_script = repo_root / "tools" / "arxiv_fetch.py"
        if fetch_script.is_file():
            shutil.copy2(fetch_script, target_dir / "arxiv_fetch.py")

    return str(target_dir)


def install_skill_dir(source_dir: Path, target_root: Path) -> str:
    skill_file = source_dir / "SKILL.md"
    if not skill_file.is_file():
        raise FileNotFoundError(f"'{source_dir}' does not contain SKILL.md.")

    skill_name, _description = parse_front_matter(skill_file)
    target_dir = target_root / skill_name
    target_dir.mkdir(parents=True, exist_ok=True)

    for item in source_dir.iterdir():
        destination = target_dir / item.name
        if item.is_dir():
            shutil.copytree(item, destination, dirs_exist_ok=True)
        else:
            shutil.copy2(item, destination)

    if skill_name == "arxiv":
        for ancestor in [source_dir.parent, *source_dir.parents]:
            fetch_script = ancestor / "tools" / "arxiv_fetch.py"
            if fetch_script.is_file():
                shutil.copy2(fetch_script, target_dir / "arxiv_fetch.py")
                break

    return str(target_dir)


def cmd_list(args: argparse.Namespace, catalog: dict[str, SkillRecord]) -> int:
    records = sorted(catalog.values(), key=lambda item: item.name.lower())
    if args.json:
        print(json.dumps([asdict(record) | {"installed": record.installed} for record in records], ensure_ascii=False, indent=2))
    else:
        scores = {record.name: 1 for record in records}
        print(render_table(records, scores))
    return 0


def cmd_search(args: argparse.Namespace, catalog: dict[str, SkillRecord]) -> int:
    scored = []
    scores: dict[str, int] = {}
    for record in catalog.values():
        score = score_skill(args.query, record)
        if score <= 0:
            continue
        scores[record.name] = score
        scored.append((score, record.name.lower(), record))

    scored.sort(key=lambda item: (-item[0], item[1]))
    records = [item[2] for item in scored[: args.limit]]

    if args.json:
        payload = []
        for record in records:
            item = asdict(record)
            item["installed"] = record.installed
            item["score"] = scores[record.name]
            payload.append(item)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render_table(records, scores))
    return 0


def cmd_info(args: argparse.Namespace, catalog: dict[str, SkillRecord]) -> int:
    record = catalog.get(args.name)
    if record is None:
        print(f"Skill '{args.name}' was not found.", file=sys.stderr)
        return 1

    payload = asdict(record) | {"installed": record.installed}
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def cmd_install(args: argparse.Namespace, catalog: dict[str, SkillRecord]) -> int:
    target_root = Path(args.target).expanduser()
    target_root.mkdir(parents=True, exist_ok=True)

    record = catalog.get(args.name)
    if record is not None and not is_source_reference(args.name):
        installed_to = install_skill(record, target_root)
        print(f"Installed {record.name} -> {installed_to}")
        return 0

    if not is_source_reference(args.name):
        print(f"Skill or source '{args.name}' was not found.", file=sys.stderr)
        return 1

    temp_dir: tempfile.TemporaryDirectory[str] | None = None
    try:
        source_root, temp_dir = prepare_source_root(args.name)
        skill_name, source_dir = select_external_skill(source_root, args.skill)
        installed_to = install_skill_dir(source_dir, target_root)
        print(f"Installed {skill_name} from {source_root} -> {installed_to}")
        return 0
    finally:
        if temp_dir is not None:
            temp_dir.cleanup()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Find and install ARIS skills.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List discovered skills.")
    list_parser.add_argument("--json", action="store_true", help="Emit JSON.")

    search_parser = subparsers.add_parser("search", help="Search skills by query.")
    search_parser.add_argument("query", help="Search query.")
    search_parser.add_argument("--limit", type=int, default=8, help="Maximum number of matches.")
    search_parser.add_argument("--json", action="store_true", help="Emit JSON.")

    info_parser = subparsers.add_parser("info", help="Show one skill.")
    info_parser.add_argument("name", help="Skill name.")

    install_parser = subparsers.add_parser("install", help="Install one skill into ~/.codex/skills.")
    install_parser.add_argument("name", help="Skill name.")
    install_parser.add_argument(
        "--skill",
        help="When installing from a multi-skill repo or directory, specify which skill to install.",
    )
    install_parser.add_argument(
        "--target",
        default=str(Path.home() / ".codex" / "skills"),
        help="Target skill root.",
    )

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    repo_roots = find_repo_roots()
    catalog = build_catalog(repo_roots)

    if args.command == "list":
        return cmd_list(args, catalog)
    if args.command == "search":
        return cmd_search(args, catalog)
    if args.command == "info":
        return cmd_info(args, catalog)
    if args.command == "install":
        return cmd_install(args, catalog)

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
