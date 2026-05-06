from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path
from typing import Any, Iterable, Mapping

from eco_thinker.budgets import BudgetLevel, DEFAULT_BUDGET_ORDER
from eco_thinker.labels import compute_regret, compute_utility, select_oracle_budget
from eco_thinker.parsers import extract_final_answer_key


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Offline repair for raw pilot JSONL files after parser/selector fixes.",
    )
    parser.add_argument(
        "input_paths",
        nargs="+",
        help="One or more raw run JSONL files produced by run_smoke.py.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Optional directory to place repaired JSONL files. Defaults to each input file's parent.",
    )
    parser.add_argument(
        "--suffix",
        default=".repaired",
        help="Suffix inserted before .jsonl for repaired outputs.",
    )
    return parser.parse_args()


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if not text:
                continue
            rows.append(json.loads(text))
    return rows


def _write_jsonl(path: Path, rows: Iterable[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(dict(row), ensure_ascii=False) + "\n")


def _cost_weight(row: Mapping[str, Any], fallback: float = 0.001) -> float:
    metadata = row.get("metadata")
    if isinstance(metadata, Mapping):
        value = metadata.get("cost_weight")
        if value is not None:
            try:
                return float(value)
            except (TypeError, ValueError):
                pass
    value = row.get("cost_weight")
    if value is not None:
        try:
            return float(value)
        except (TypeError, ValueError):
            pass
    return fallback


def _coerce_candidate_token_list(
    values: Any,
    *,
    count: int,
    fallback: int,
) -> list[int]:
    if not isinstance(values, list):
        values = []

    result: list[int] = []
    for value in values[:count]:
        try:
            result.append(int(value))
        except (TypeError, ValueError):
            result.append(fallback)

    while len(result) < count:
        result.append(fallback)
    return result


def _choose_representative_candidate(
    candidates: list[tuple[int, str, str, int]],
) -> tuple[int, str, str]:
    selected_idx, selected_text, selected_key, _ = min(
        candidates,
        key=lambda item: (
            item[3],
            len(item[1].strip()),
            item[0],
        ),
    )
    return selected_idx, selected_text, selected_key


def _select_prediction_from_texts(
    candidate_texts: list[str],
    candidate_completion_tokens: list[int],
) -> tuple[str, int, str, str, list[str], dict[str, int]]:
    if not candidate_texts:
        return "", 0, "", "empty", [], {}

    candidate_answer_keys = [extract_final_answer_key(text) or "" for text in candidate_texts]
    if len(candidate_texts) == 1:
        answer_key = candidate_answer_keys[0]
        vote_counts = {answer_key: 1} if answer_key else {}
        return candidate_texts[0], 0, answer_key, "single", candidate_answer_keys, vote_counts

    grouped: dict[str, list[tuple[int, str, str, int]]] = {}
    for idx, (text, answer_key, completion_tokens) in enumerate(
        zip(candidate_texts, candidate_answer_keys, candidate_completion_tokens)
    ):
        if answer_key:
            grouped.setdefault(answer_key, []).append((idx, text, answer_key, completion_tokens))

    if not grouped:
        return candidate_texts[0], 0, "", "fallback_first", candidate_answer_keys, {}

    vote_counts = {answer_key: len(group_candidates) for answer_key, group_candidates in grouped.items()}
    winning_key, winning_candidates = min(
        grouped.items(),
        key=lambda item: (
            -len(item[1]),
            min(candidate[3] for candidate in item[1]),
            min(len(candidate[1].strip()) for candidate in item[1]),
            min(candidate[0] for candidate in item[1]),
        ),
    )
    selected_idx, selected_text, selected_key = _choose_representative_candidate(winning_candidates)
    selection_method = "majority_vote" if vote_counts[winning_key] > 1 else "vote_tiebreak"
    return selected_text, selected_idx, selected_key, selection_method, candidate_answer_keys, vote_counts


def _repair_row(row: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    repaired = deepcopy(dict(row))
    metadata = dict(repaired.get("metadata") or {})
    repaired["metadata"] = metadata

    candidate_texts = metadata.get("candidate_texts")
    if isinstance(candidate_texts, list) and candidate_texts:
        normalized_candidate_texts = [str(text) for text in candidate_texts]
    else:
        normalized_candidate_texts = [str(repaired.get("raw_prediction") or "")]

    candidate_completion_tokens = _coerce_candidate_token_list(
        metadata.get("candidate_completion_tokens"),
        count=len(normalized_candidate_texts),
        fallback=int(repaired.get("completion_tokens") or 0),
    )

    (
        raw_prediction,
        selected_idx,
        selected_answer_key,
        selection_method,
        candidate_answer_keys,
        candidate_vote_counts,
    ) = _select_prediction_from_texts(normalized_candidate_texts, candidate_completion_tokens)

    parsed_target = extract_final_answer_key(str(repaired.get("target") or "")) or ""
    parsed_prediction = selected_answer_key
    cost = float(repaired.get("cost") or 0.0)
    cost_weight = _cost_weight(repaired)
    correct = bool(parsed_prediction) and parsed_prediction == parsed_target
    utility = compute_utility(correct=correct, cost=cost, cost_weight=cost_weight)

    previous_state = {
        "parsed_prediction": repaired.get("parsed_prediction"),
        "parsed_target": repaired.get("parsed_target"),
        "selected_answer_key": repaired.get("selected_answer_key"),
        "selected_candidate_index": repaired.get("selected_candidate_index"),
        "selection_method": repaired.get("selection_method"),
        "candidate_answer_keys": repaired.get("candidate_answer_keys"),
        "candidate_vote_counts": repaired.get("candidate_vote_counts"),
        "correct": repaired.get("correct"),
        "utility": repaired.get("utility"),
    }

    repaired["raw_prediction"] = raw_prediction
    repaired["parsed_prediction"] = parsed_prediction
    repaired["parsed_target"] = parsed_target
    repaired["correct"] = correct
    repaired["utility"] = utility
    repaired["selected_from_candidates"] = len(normalized_candidate_texts)
    repaired["selected_candidate_index"] = selected_idx
    repaired["selected_answer_key"] = selected_answer_key
    repaired["selection_method"] = selection_method
    repaired["candidate_answer_keys"] = candidate_answer_keys
    repaired["candidate_vote_counts"] = candidate_vote_counts

    changed = {
        "parsed_prediction_changed": previous_state["parsed_prediction"] != parsed_prediction,
        "selected_answer_key_changed": previous_state["selected_answer_key"] != selected_answer_key,
        "selected_candidate_index_changed": previous_state["selected_candidate_index"] != selected_idx,
        "selection_method_changed": previous_state["selection_method"] != selection_method,
        "correct_changed": previous_state["correct"] != correct,
        "utility_changed": previous_state["utility"] != utility,
    }
    metadata["repair_info"] = {
        "repair_stage": "offline_reparse",
        "parser_fix": "explicit-final-priority-step-safe",
        "changed": any(changed.values()),
        "previous": previous_state,
    }
    return repaired, changed


def _recompute_oracle_and_regret(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[str(row.get("example_id") or "")].append(row)

    budget_order = [budget.value for budget in DEFAULT_BUDGET_ORDER]
    order_index = {budget: idx for idx, budget in enumerate(budget_order)}
    oracle_counter: Counter[str] = Counter()

    for example_rows in grouped.values():
        example_rows.sort(key=lambda item: order_index.get(str(item.get("budget")), 999))
        utilities = {
            BudgetLevel(str(row["budget"])): float(row["utility"])
            for row in example_rows
            if str(row.get("budget")) in order_index
        }
        if not utilities:
            continue
        oracle_budget = select_oracle_budget(utilities)
        oracle_counter[oracle_budget.value] += 1
        for row in example_rows:
            budget = BudgetLevel(str(row["budget"]))
            row["oracle_budget"] = oracle_budget.value
            row["regret"] = compute_regret(selected_budget=budget, utilities=utilities)

    summary = {
        "example_count": len(grouped),
        "oracle_budget_counts": dict(sorted(oracle_counter.items())),
    }
    return rows, summary


def _build_output_path(input_path: Path, output_dir: Path | None, suffix: str) -> Path:
    target_dir = output_dir or input_path.parent
    if input_path.suffix == ".jsonl":
        return target_dir / f"{input_path.stem}{suffix}.jsonl"
    return target_dir / f"{input_path.name}{suffix}"


def _build_summary(
    *,
    input_path: Path,
    output_path: Path,
    rows: list[dict[str, Any]],
    changes: list[dict[str, Any]],
    oracle_summary: Mapping[str, Any],
) -> dict[str, Any]:
    changed_rows = sum(1 for item in changes if any(item.values()))
    parsed_prediction_changed = sum(1 for item in changes if item["parsed_prediction_changed"])
    correct_changed = sum(1 for item in changes if item["correct_changed"])
    changed_by_budget = Counter(
        str(row.get("budget"))
        for row, item in zip(rows, changes)
        if any(item.values())
    )
    return {
        "input_file": str(input_path),
        "output_file": str(output_path),
        "row_count": len(rows),
        "changed_rows": changed_rows,
        "parsed_prediction_changed_rows": parsed_prediction_changed,
        "correct_changed_rows": correct_changed,
        "changed_rows_by_budget": dict(sorted(changed_by_budget.items())),
        **dict(oracle_summary),
    }


def main() -> int:
    args = _parse_args()

    for raw_path in args.input_paths:
        input_path = Path(raw_path).resolve()
        output_path = _build_output_path(input_path, args.output_dir, args.suffix).resolve()
        summary_path = output_path.with_suffix(".repair.summary.json")

        rows = _read_jsonl(input_path)
        repaired_rows: list[dict[str, Any]] = []
        changes: list[dict[str, Any]] = []

        for row in rows:
            repaired, changed = _repair_row(row)
            repaired_rows.append(repaired)
            changes.append(changed)

        repaired_rows, oracle_summary = _recompute_oracle_and_regret(repaired_rows)
        _write_jsonl(output_path, repaired_rows)

        summary = _build_summary(
            input_path=input_path,
            output_path=output_path,
            rows=repaired_rows,
            changes=changes,
            oracle_summary=oracle_summary,
        )
        summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(summary, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
