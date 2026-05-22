from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Enrich source_target_predictions.jsonl with label-free vote-consistency "
            "features recovered from the underlying raw budget runs."
        )
    )
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Path to the enriched JSONL output.",
    )
    return parser.parse_args()


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def _derive_raw_path_from_label_path(label_path: Path) -> Path:
    if label_path.name.endswith(".labels.jsonl"):
        return label_path.with_name(label_path.name.replace(".labels.jsonl", ".jsonl"))
    return label_path


def _candidate_raw_paths(label_row: dict[str, Any], label_path: Path) -> list[Path]:
    metadata = label_row.get("metadata") or {}
    candidates: list[Path] = []
    for source_file in metadata.get("source_files") or []:
        candidate = Path(str(source_file))
        if candidate not in candidates:
            candidates.append(candidate)
    derived = _derive_raw_path_from_label_path(label_path)
    if derived not in candidates:
        candidates.append(derived)
    return candidates


def _load_label_index(label_path: Path) -> dict[tuple[str, str], dict[str, Any]]:
    index: dict[tuple[str, str], dict[str, Any]] = {}
    if not label_path.exists():
        return index
    for row in _read_jsonl(label_path):
        example_id = str(row.get("example_id", "")).strip()
        environment = str(row.get("environment", "")).strip()
        if example_id and environment:
            index[(example_id, environment)] = row
    return index


def _load_raw_index(raw_path: Path) -> dict[tuple[str, str, str], dict[str, Any]]:
    index: dict[tuple[str, str, str], dict[str, Any]] = {}
    if not raw_path.exists():
        return index
    for row in _read_jsonl(raw_path):
        example_id = str(row.get("example_id", "")).strip()
        environment = str(row.get("environment", "")).strip()
        budget = str(row.get("budget", "")).strip().lower()
        if example_id and environment and budget:
            index[(example_id, environment, budget)] = row
    return index


def _vote_features(raw_row: dict[str, Any] | None) -> dict[str, float | int]:
    if raw_row is None:
        return {
            "b2_vote_agreement": 0.0,
            "b2_vote_margin": 0.0,
            "b2_vote_unique_answers": 0,
            "b2_candidate_count": 0,
        }

    vote_counts = raw_row.get("candidate_vote_counts") or {}
    counts = sorted((int(value) for value in vote_counts.values()), reverse=True)
    total = sum(counts)
    if total <= 0:
        total = int(raw_row.get("selected_from_candidates", 0) or 0)
    if total <= 0:
        return {
            "b2_vote_agreement": 0.0,
            "b2_vote_margin": 0.0,
            "b2_vote_unique_answers": 0,
            "b2_candidate_count": 0,
        }

    top = counts[0] if counts else total
    second = counts[1] if len(counts) > 1 else 0
    return {
        "b2_vote_agreement": float(top / total),
        "b2_vote_margin": float((top - second) / total),
        "b2_vote_unique_answers": int(len(counts)),
        "b2_candidate_count": int(total),
    }


def main() -> None:
    args = _parse_args()
    input_path = args.input.resolve()
    output_path = args.output.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    rows = _read_jsonl(input_path)
    label_cache: dict[Path, dict[tuple[str, str], dict[str, Any]]] = {}
    raw_cache: dict[Path, dict[tuple[str, str, str], dict[str, Any]]] = {}

    with output_path.open("w", encoding="utf-8") as handle:
        for row in rows:
            label_path = Path(str(row.get("source_label_file", "")).strip())
            if label_path not in label_cache:
                label_cache[label_path] = _load_label_index(label_path)
            label_row = label_cache[label_path].get(
                (str(row.get("example_id", "")), str(row.get("environment", "")))
            )

            raw_row = None
            if label_row is not None:
                for raw_path in _candidate_raw_paths(label_row, label_path):
                    if raw_path not in raw_cache:
                        raw_cache[raw_path] = _load_raw_index(raw_path)
                    raw_row = raw_cache[raw_path].get(
                        (
                            str(row.get("example_id", "")),
                            str(row.get("environment", "")),
                            "b2",
                        )
                    )
                    if raw_row is not None:
                        break

            enriched = dict(row)
            enriched.update(_vote_features(raw_row))
            handle.write(json.dumps(enriched, ensure_ascii=False) + "\n")

    print(f"wrote enriched structure-aware rows to {output_path}")


if __name__ == "__main__":
    main()
