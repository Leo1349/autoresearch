from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any, Mapping, Sequence

from eco_thinker.models.hf_adapter import HFCausalLMAdapter
from eco_thinker.parsers.numeric import extract_final_answer_key, normalize_answer_text


YES_NO_KEYS = ("yes", "no")
LETTER_KEYS = ("a", "b", "c", "d", "e")


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Add option-level answer confidence fields to raw budget-suite JSONL "
            "artifacts without rerunning generation."
        )
    )
    parser.add_argument("inputs", nargs="+", type=Path, help="Raw JSONL artifact paths.")
    parser.add_argument("--model-name", required=True, help="HF model id or local model path.")
    parser.add_argument("--device", default="cuda", help="Torch device, e.g. cuda or cpu.")
    parser.add_argument("--torch-dtype", default=None, help="Optional torch dtype name, e.g. float16.")
    parser.add_argument("--trust-remote-code", action="store_true")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for enriched JSONL files. Defaults to each input directory.",
    )
    parser.add_argument(
        "--output-suffix",
        default=".answer_confidence.jsonl",
        help="Suffix appended after the input stem.",
    )
    parser.add_argument("--max-rows", type=int, default=None, help="Debug limit per input file.")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing outputs.")
    parser.add_argument("--summary-path", type=Path, default=None, help="Optional JSON summary path.")
    return parser.parse_args()


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def _write_jsonl(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def _normalize_key(value: Any) -> str:
    text = str(value or "").strip()
    if not text:
        return ""
    return normalize_answer_text(text).strip()


def _append_unique(items: list[str], value: str) -> None:
    if value and value not in items:
        items.append(value)


def _candidate_keys_from_texts(row: Mapping[str, Any]) -> list[str]:
    metadata = row.get("metadata") or {}
    keys: list[str] = []
    candidate_answer_keys = (
        row.get("candidate_answer_keys")
        or metadata.get("candidate_answer_keys")
        or []
    )
    for raw_key in candidate_answer_keys:
        _append_unique(keys, _normalize_key(raw_key))

    candidate_texts = row.get("candidate_texts") or metadata.get("candidate_texts") or []
    for text in candidate_texts:
        key = extract_final_answer_key(str(text))
        if key:
            _append_unique(keys, _normalize_key(key))
    return keys


def _infer_option_keys(row: Mapping[str, Any]) -> list[str]:
    selected_key = _normalize_key(
        row.get("selected_answer_key")
        or row.get("parsed_prediction")
        or row.get("prediction")
    )
    target_key = _normalize_key(row.get("target"))
    observed_keys: list[str] = []
    _append_unique(observed_keys, selected_key)
    for key in _candidate_keys_from_texts(row):
        _append_unique(observed_keys, key)

    task_hint = f"{row.get('task', '')} {row.get('environment', '')}".lower()
    if (
        selected_key in YES_NO_KEYS
        or target_key in YES_NO_KEYS
        or "strategyqa" in task_hint
    ):
        return list(YES_NO_KEYS)

    if any(len(key) == 1 and key in LETTER_KEYS for key in observed_keys):
        return list(LETTER_KEYS)

    short_observed = [
        key
        for key in observed_keys
        if key and len(key) <= 80 and "\n" not in key and "\t" not in key
    ]
    return short_observed[:8]


def _continuation_for_key(key: str) -> str:
    if key in YES_NO_KEYS:
        return f" {key.capitalize()}"
    if len(key) == 1 and key in LETTER_KEYS:
        return f" {key.upper()}"
    return f" {key}"


def _softmax(scores: Sequence[float]) -> list[float]:
    finite_scores = [score for score in scores if math.isfinite(score)]
    if not finite_scores:
        return [0.0 for _ in scores]
    offset = max(finite_scores)
    exp_scores = [math.exp(score - offset) if math.isfinite(score) else 0.0 for score in scores]
    denominator = sum(exp_scores)
    if denominator <= 0.0:
        return [0.0 for _ in scores]
    return [score / denominator for score in exp_scores]


def _enrich_row(
    row: Mapping[str, Any],
    *,
    adapter: HFCausalLMAdapter,
) -> tuple[dict[str, Any], bool, str]:
    selected_key = _normalize_key(
        row.get("selected_answer_key")
        or row.get("parsed_prediction")
        or row.get("prediction")
    )
    prompt = str(row.get("prompt", "") or "")
    option_keys = _infer_option_keys(row)
    closed_option_set = set(option_keys) in (set(YES_NO_KEYS), set(LETTER_KEYS))
    if selected_key and selected_key not in option_keys and not closed_option_set:
        option_keys = [selected_key] + option_keys

    enriched = dict(row)
    metadata = dict(row.get("metadata") or {})
    if not prompt or not selected_key or not option_keys:
        metadata["answer_confidence_error"] = "missing_prompt_selected_key_or_options"
        enriched["metadata"] = metadata
        return enriched, False, "missing"
    if selected_key not in option_keys:
        metadata["answer_confidence_error"] = "selected_key_outside_closed_options"
        metadata["answer_confidence_key"] = selected_key
        metadata["answer_confidence_options"] = option_keys
        enriched["metadata"] = metadata
        return enriched, False, "missing"

    continuations = [_continuation_for_key(key) for key in option_keys]
    continuation_scores = adapter.score_continuations(
        prompt=prompt,
        continuations=continuations,
    )
    log_prob_sums = [float(score["log_prob_sum"]) for score in continuation_scores]
    probabilities = _softmax(log_prob_sums) if len(option_keys) >= 2 else []
    selected_index = option_keys.index(selected_key)
    selected_score = log_prob_sums[selected_index]
    other_scores = [
        score for index, score in enumerate(log_prob_sums) if index != selected_index
    ]
    top_index = max(range(len(option_keys)), key=lambda index: log_prob_sums[index])

    answer_probability = probabilities[selected_index] if probabilities else None
    answer_margin = selected_score - max(other_scores) if other_scores else None
    answer_score = {
        "key": selected_key,
        "continuation": continuations[selected_index],
        "token_count": int(continuation_scores[selected_index]["token_count"]),
        "log_prob_sum": selected_score,
        "log_prob_mean": float(continuation_scores[selected_index]["log_prob_mean"]),
    }
    compact_scores = []
    for key, continuation, score, probability in zip(
        option_keys,
        continuations,
        continuation_scores,
        probabilities or [None] * len(option_keys),
    ):
        compact_scores.append(
            {
                "key": key,
                "continuation": continuation,
                "token_count": int(score["token_count"]),
                "log_prob_sum": float(score["log_prob_sum"]),
                "log_prob_mean": float(score["log_prob_mean"]),
                "probability": probability,
            }
        )

    values = {
        "answer_confidence_method": (
            "option_continuation_softmax"
            if len(option_keys) >= 2
            else "selected_continuation_score_only"
        ),
        "answer_confidence_key": selected_key,
        "answer_probability": answer_probability,
        "answer_margin": answer_margin,
        "answer_score": answer_score,
        "answer_top_key": option_keys[top_index],
        "answer_confidence_options": option_keys,
        "answer_continuation_scores": compact_scores,
    }
    enriched.update(values)
    metadata.update(values)
    enriched["metadata"] = metadata
    return enriched, answer_probability is not None, "scored"


def _output_path_for(input_path: Path, *, output_dir: Path | None, suffix: str) -> Path:
    directory = output_dir or input_path.parent
    if input_path.name.endswith(".jsonl"):
        stem = input_path.name[: -len(".jsonl")]
    else:
        stem = input_path.stem
    return directory / f"{stem}{suffix}"


def main() -> int:
    args = _parse_args()
    adapter = HFCausalLMAdapter.from_pretrained(
        model_name=args.model_name,
        device=args.device,
        trust_remote_code=args.trust_remote_code,
        torch_dtype=args.torch_dtype,
    )

    summary: dict[str, Any] = {
        "model_name": args.model_name,
        "device": args.device,
        "inputs": {},
    }
    for input_path in args.inputs:
        if not input_path.exists():
            raise FileNotFoundError(input_path)
        output_path = _output_path_for(
            input_path,
            output_dir=args.output_dir,
            suffix=args.output_suffix,
        )
        if output_path.exists() and not args.overwrite:
            raise FileExistsError(f"{output_path} exists; pass --overwrite to replace it")

        rows = _read_jsonl(input_path)
        if args.max_rows is not None:
            rows = rows[: args.max_rows]

        enriched_rows: list[dict[str, Any]] = []
        scored_rows = 0
        probability_rows = 0
        status_counts: dict[str, int] = {}
        for row in rows:
            enriched, has_probability, status = _enrich_row(row, adapter=adapter)
            enriched_rows.append(enriched)
            if status == "scored":
                scored_rows += 1
            if has_probability:
                probability_rows += 1
            status_counts[status] = status_counts.get(status, 0) + 1

        _write_jsonl(output_path, enriched_rows)
        summary["inputs"][str(input_path)] = {
            "output_path": str(output_path),
            "rows": len(rows),
            "scored_rows": scored_rows,
            "answer_probability_rows": probability_rows,
            "status_counts": status_counts,
        }
        print(json.dumps(summary["inputs"][str(input_path)], ensure_ascii=False))

    if args.summary_path:
        args.summary_path.parent.mkdir(parents=True, exist_ok=True)
        args.summary_path.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
