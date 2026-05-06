from __future__ import annotations

import argparse
import glob
import json
import math
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

from eco_thinker.analysis.metrics import safe_mean
from eco_thinker.budgets import DEFAULT_BUDGET_ORDER


DEFAULT_OUTPUT = Path("research") / "labels.jsonl"
DEFAULT_COST_WEIGHT = 0.001


def _budget_order_from_defaults() -> list[str]:
    return [budget.value for budget in DEFAULT_BUDGET_ORDER]


def _parse_csv(value: str) -> list[str]:
    items = [item.strip() for item in value.split(",")]
    return [item for item in items if item]


def _coerce_str(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def _coerce_bool(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if value in (0, 1):
            return bool(value)
    text = str(value).strip().lower()
    if text in {"true", "t", "yes", "y", "1"}:
        return True
    if text in {"false", "f", "no", "n", "0"}:
        return False
    return None


def _coerce_float(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return float(value)
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(result) or math.isinf(result):
        return None
    return result


def _coerce_int(value: Any) -> int | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return int(value)
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _expand_input_paths(raw_inputs: Sequence[str]) -> list[Path]:
    paths: list[Path] = []
    seen: set[Path] = set()
    for raw in raw_inputs:
        candidates = [Path(match) for match in glob.glob(raw, recursive=True)] if any(ch in raw for ch in "*?[]") else [Path(raw)]
        for candidate in candidates:
            if candidate.is_dir():
                for jsonl in sorted(candidate.rglob("*.jsonl")):
                    resolved = jsonl.resolve()
                    if resolved not in seen:
                        seen.add(resolved)
                        paths.append(resolved)
                continue
            if candidate.exists():
                resolved = candidate.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    paths.append(resolved)
    return paths


def _read_jsonl_files(
    input_paths: Sequence[Path],
    *,
    skip_invalid: bool,
) -> tuple[list[dict[str, Any]], list[str]]:
    rows: list[dict[str, Any]] = []
    warnings: list[str] = []
    for path in input_paths:
        with path.open("r", encoding="utf-8") as handle:
            for line_no, line in enumerate(handle, start=1):
                text = line.strip()
                if not text:
                    continue
                try:
                    row = json.loads(text)
                except json.JSONDecodeError as exc:
                    message = f"Skipping invalid JSON at {path}:{line_no}: {exc}"
                    if skip_invalid:
                        warnings.append(message)
                        continue
                    raise ValueError(message) from exc
                if not isinstance(row, dict):
                    message = f"Skipping non-object JSON at {path}:{line_no}"
                    if skip_invalid:
                        warnings.append(message)
                        continue
                    raise ValueError(message)
                row.setdefault("_source_file", str(path))
                row.setdefault("_source_line", line_no)
                rows.append(row)
    return rows, warnings


def _default_cost_weight(row: Mapping[str, Any], fallback: float) -> float:
    metadata = row.get("metadata")
    if isinstance(metadata, Mapping):
        value = _coerce_float(metadata.get("cost_weight"))
        if value is not None:
            return value
    value = _coerce_float(row.get("cost_weight"))
    if value is not None:
        return value
    return fallback


def _extract_utility(
    row: Mapping[str, Any],
    *,
    utility_key: str,
    cost_key: str,
    correct_key: str,
    cost_weight: float,
) -> float | None:
    utility = _coerce_float(row.get(utility_key))
    if utility is not None:
        return utility

    correct = _coerce_bool(row.get(correct_key))
    cost = _coerce_float(row.get(cost_key))
    if correct is None or cost is None:
        return None
    return float(correct) - (cost_weight * cost)


def _selected_fields_uniform(rows: Sequence[Mapping[str, Any]], keys: Sequence[str]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key in keys:
        values = [_coerce_str(row.get(key)) for row in rows if key in row]
        if not values:
            continue
        if len(set(values)) == 1:
            value = rows[0].get(key)
            result[key] = value
    return result


def _budget_sort_key(label: str, order_index: Mapping[str, int]) -> tuple[int, int, str]:
    normalized = label.strip().lower()
    if normalized in order_index:
        return (0, order_index[normalized], normalized)
    digits = "".join(ch for ch in normalized if ch.isdigit())
    if digits:
        return (1, int(digits), normalized)
    return (2, 0, normalized)


@dataclass(frozen=True)
class BudgetAggregate:
    budget: str
    count: int
    utility_mean: float | None
    cost_mean: float | None
    accuracy_mean: float | None
    utility_values: list[float]
    source_rows: list[dict[str, Any]]

    def to_json_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class LabelRecord:
    example_id: str
    environment: str
    group_keys: dict[str, Any]
    budget_order: list[str]
    utility_by_budget: dict[str, float | None]
    cost_by_budget: dict[str, float | None]
    accuracy_by_budget: dict[str, float | None]
    regret_by_budget: dict[str, float | None]
    utility_vector: list[float | None]
    cost_vector: list[float | None]
    accuracy_vector: list[float | None]
    regret_vector: list[float | None]
    budget_counts: dict[str, int]
    oracle_budget: str
    oracle_utility: float
    second_best_budget: str | None
    second_best_utility: float | None
    oracle_margin: float | None
    source_row_count: int
    complete_budget_coverage: bool
    budget_coverage_rate: float
    task: str | None = None
    model: str | None = None
    doc_id: int | None = None
    target: str | None = None
    parsed_target: str | None = None
    metadata: dict[str, Any] | None = None

    def to_json_dict(self) -> dict[str, Any]:
        return asdict(self)


def _build_group_aggregate(
    rows: Sequence[Mapping[str, Any]],
    *,
    budget_order: Sequence[str],
    budget_key: str,
    utility_key: str,
    cost_key: str,
    correct_key: str,
    cost_weight: float,
) -> tuple[list[BudgetAggregate], dict[str, float], dict[str, float], dict[str, float]]:
    order_index = {budget.lower(): idx for idx, budget in enumerate(budget_order)}
    budget_rows: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for row in rows:
        budget_value = _coerce_str(row.get(budget_key)).strip().lower()
        if not budget_value:
            continue
        budget_rows[budget_value].append(row)

    aggregates: list[BudgetAggregate] = []
    utility_map: dict[str, float] = {}
    cost_map: dict[str, float] = {}
    accuracy_map: dict[str, float] = {}

    for budget in sorted(budget_rows, key=lambda item: _budget_sort_key(item, order_index)):
        budget_group = budget_rows[budget]
        utilities: list[float] = []
        costs: list[float] = []
        accuracies: list[float] = []
        source_rows: list[dict[str, Any]] = []
        for row in budget_group:
            utility = _extract_utility(
                row,
                utility_key=utility_key,
                cost_key=cost_key,
                correct_key=correct_key,
                cost_weight=_default_cost_weight(row, cost_weight),
            )
            if utility is not None:
                utilities.append(utility)
            cost = _coerce_float(row.get(cost_key))
            if cost is not None:
                costs.append(cost)
            correct = _coerce_bool(row.get(correct_key))
            if correct is not None:
                accuracies.append(float(correct))
            source_rows.append(
                {
                    "_source_file": row.get("_source_file"),
                    "_source_line": row.get("_source_line"),
                    "utility": utility,
                    "cost": cost,
                    "correct": correct,
                }
            )

        utility_mean = safe_mean(utilities) if utilities else None
        cost_mean = safe_mean(costs) if costs else None
        accuracy_mean = safe_mean(accuracies) if accuracies else None

        aggregates.append(
            BudgetAggregate(
                budget=budget,
                count=len(budget_group),
                utility_mean=utility_mean,
                cost_mean=cost_mean,
                accuracy_mean=accuracy_mean,
                utility_values=utilities,
                source_rows=source_rows,
            )
        )
        if utility_mean is not None:
            utility_map[budget] = utility_mean
        if cost_mean is not None:
            cost_map[budget] = cost_mean
        if accuracy_mean is not None:
            accuracy_map[budget] = accuracy_mean

    return aggregates, utility_map, cost_map, accuracy_map


def _oracle_from_utilities(
    utility_map: Mapping[str, float],
    *,
    budget_order: Sequence[str],
) -> tuple[str, float, str | None, float | None, float | None]:
    ordered = [(budget, utility_map[budget]) for budget in budget_order if budget in utility_map]
    if not ordered:
        return "", 0.0, None, None, None
    oracle_budget, oracle_utility = max(
        ordered,
        key=lambda item: (item[1], -budget_order.index(item[0])),
    )
    others = [(budget, value) for budget, value in ordered if budget != oracle_budget]
    if not others:
        return oracle_budget, oracle_utility, None, None, None
    second_best_budget, second_best_utility = max(
        others,
        key=lambda item: (item[1], -budget_order.index(item[0])),
    )
    margin = oracle_utility - second_best_utility
    return oracle_budget, oracle_utility, second_best_budget, second_best_utility, margin


def _vectorize(mapping: Mapping[str, float | None], budget_order: Sequence[str]) -> list[float | None]:
    return [mapping.get(budget) for budget in budget_order]


def _group_rows(rows: Sequence[Mapping[str, Any]], group_keys: Sequence[str]) -> dict[tuple[str, ...], list[Mapping[str, Any]]]:
    grouped: dict[tuple[str, ...], list[Mapping[str, Any]]] = defaultdict(list)
    for row in rows:
        key = tuple(_coerce_str(row.get(group_key)) for group_key in group_keys)
        grouped[key].append(row)
    return grouped


def _summarize_groups(
    grouped_rows: Mapping[tuple[str, ...], list[Mapping[str, Any]]],
    *,
    group_keys: Sequence[str],
    budget_order: Sequence[str],
    budget_key: str,
    utility_key: str,
    cost_key: str,
    correct_key: str,
    cost_weight: float,
) -> tuple[list[LabelRecord], dict[str, Any]]:
    records: list[LabelRecord] = []
    aggregate_budget_utilities: dict[str, list[float]] = defaultdict(list)
    aggregate_budget_costs: dict[str, list[float]] = defaultdict(list)
    aggregate_budget_accuracies: dict[str, list[float]] = defaultdict(list)
    aggregate_budget_regrets: dict[str, list[float]] = defaultdict(list)
    oracle_budget_counts: Counter[str] = Counter()
    complete_coverage_count = 0
    group_sizes: list[int] = []
    oracle_utilities: list[float] = []
    oracle_margins: list[float] = []
    total_budget_slots = 0
    populated_budget_slots = 0

    for key_tuple, rows in sorted(grouped_rows.items(), key=lambda item: item[0]):
        groups = {group_keys[idx]: key_tuple[idx] for idx in range(len(group_keys))}
        aggregates, utility_map, cost_map, accuracy_map = _build_group_aggregate(
            rows,
            budget_order=budget_order,
            budget_key=budget_key,
            utility_key=utility_key,
            cost_key=cost_key,
            correct_key=correct_key,
            cost_weight=cost_weight,
        )

        all_budget_utilities = {budget: utility_map.get(budget) for budget in budget_order}
        all_budget_costs = {budget: cost_map.get(budget) for budget in budget_order}
        all_budget_accuracies = {budget: accuracy_map.get(budget) for budget in budget_order}
        oracle_budget, oracle_utility, second_budget, second_utility, oracle_margin = _oracle_from_utilities(
            utility_map,
            budget_order=budget_order,
        )
        regret_map: dict[str, float | None] = {}
        for budget in budget_order:
            utility = all_budget_utilities.get(budget)
            regret = None if utility is None else max(0.0, oracle_utility - utility)
            regret_map[budget] = regret
            if utility is not None:
                aggregate_budget_utilities[budget].append(utility)
            cost = all_budget_costs.get(budget)
            if cost is not None:
                aggregate_budget_costs[budget].append(cost)
            accuracy = all_budget_accuracies.get(budget)
            if accuracy is not None:
                aggregate_budget_accuracies[budget].append(accuracy)
            if regret is not None:
                aggregate_budget_regrets[budget].append(regret)
            total_budget_slots += 1
            if utility is not None:
                populated_budget_slots += 1

        budget_counts = {
            budget: sum(1 for row in rows if _coerce_str(row.get(budget_key)).strip().lower() == budget)
            for budget in budget_order
        }
        complete_coverage = all(count > 0 for count in budget_counts.values())
        if complete_coverage:
            complete_coverage_count += 1
        oracle_budget_counts[oracle_budget or "__missing__"] += 1
        group_sizes.append(len(rows))
        oracle_utilities.append(oracle_utility)
        if oracle_margin is not None:
            oracle_margins.append(oracle_margin)

        common_fields = _selected_fields_uniform(
            rows,
            keys=("task", "model", "target", "parsed_target"),
        )
        doc_id = None
        doc_ids = {_coerce_int(row.get("doc_id")) for row in rows if _coerce_int(row.get("doc_id")) is not None}
        if len(doc_ids) == 1:
            doc_id = next(iter(doc_ids))

        metadata: dict[str, Any] = {
            "row_count": len(rows),
            "source_files": sorted({str(row.get("_source_file")) for row in rows if row.get("_source_file")}),
            "source_lines": [int(row.get("_source_line", 0)) for row in rows if row.get("_source_line") is not None],
            "budget_coverage": {budget: budget_counts[budget] for budget in budget_order},
            "field_names": {
                "budget": budget_key,
                "utility": utility_key,
                "cost": cost_key,
                "correct": correct_key,
            },
        }

        records.append(
            LabelRecord(
                example_id=_coerce_str(rows[0].get("example_id")),
                environment=_coerce_str(rows[0].get("environment")),
                group_keys=groups,
                budget_order=list(budget_order),
                utility_by_budget=all_budget_utilities,
                cost_by_budget=all_budget_costs,
                accuracy_by_budget=all_budget_accuracies,
                regret_by_budget=regret_map,
                utility_vector=_vectorize(all_budget_utilities, budget_order),
                cost_vector=_vectorize(all_budget_costs, budget_order),
                accuracy_vector=_vectorize(all_budget_accuracies, budget_order),
                regret_vector=_vectorize(regret_map, budget_order),
                budget_counts=budget_counts,
                oracle_budget=oracle_budget,
                oracle_utility=oracle_utility,
                second_best_budget=second_budget,
                second_best_utility=second_utility,
                oracle_margin=oracle_margin,
                source_row_count=len(rows),
                complete_budget_coverage=complete_coverage,
                budget_coverage_rate=(sum(1 for count in budget_counts.values() if count > 0) / len(budget_order))
                if budget_order
                else 0.0,
                task=common_fields.get("task"),
                model=common_fields.get("model"),
                doc_id=doc_id,
                target=common_fields.get("target"),
                parsed_target=common_fields.get("parsed_target"),
                metadata=metadata,
            )
        )

    total_groups = len(records)
    summary = {
        "total_rows": sum(group_sizes),
        "total_groups": total_groups,
        "complete_budget_coverage_groups": complete_coverage_count,
        "complete_budget_coverage_rate": (complete_coverage_count / total_groups) if total_groups else 0.0,
        "mean_group_size": safe_mean(group_sizes),
        "budget_order": list(budget_order),
        "budget_presence_rate": {
            budget: (len(aggregate_budget_utilities[budget]) / total_groups) if total_groups else 0.0
            for budget in budget_order
        },
        "utility_mean_by_budget": {budget: safe_mean(aggregate_budget_utilities[budget]) for budget in budget_order},
        "cost_mean_by_budget": {budget: safe_mean(aggregate_budget_costs[budget]) for budget in budget_order},
        "accuracy_mean_by_budget": {budget: safe_mean(aggregate_budget_accuracies[budget]) for budget in budget_order},
        "regret_mean_by_budget": {budget: safe_mean(aggregate_budget_regrets[budget]) for budget in budget_order},
        "oracle_budget_counts": dict(oracle_budget_counts),
        "oracle_budget_rate": {
            budget: (oracle_budget_counts.get(budget, 0) / total_groups) if total_groups else 0.0
            for budget in budget_order
        },
        "mean_oracle_utility": safe_mean(oracle_utilities),
        "mean_oracle_margin": safe_mean(oracle_margins),
        "budget_slot_coverage_rate": (populated_budget_slots / total_budget_slots) if total_budget_slots else 0.0,
    }
    return records, summary


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build utility/oracle labels from budget-execution JSONL rows."
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="Input JSONL files, directories, or glob patterns.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output path for label records. Defaults to research/labels.jsonl.",
    )
    parser.add_argument(
        "--summary-output",
        type=Path,
        default=None,
        help="Optional JSON summary output path. Defaults to <output>.summary.json for JSONL output.",
    )
    parser.add_argument(
        "--format",
        choices=("jsonl", "json"),
        default="jsonl",
        help="Output format for --output.",
    )
    parser.add_argument(
        "--group-keys",
        default="example_id,environment",
        help="Comma-separated keys used to group rows into one training example.",
    )
    parser.add_argument(
        "--budget-key",
        default="budget",
        help="Field name containing the budget label.",
    )
    parser.add_argument(
        "--utility-key",
        default="utility",
        help="Field name containing the precomputed utility, if present.",
    )
    parser.add_argument(
        "--cost-key",
        default="cost",
        help="Field name containing the execution cost.",
    )
    parser.add_argument(
        "--correct-key",
        default="correct",
        help="Field name containing the correctness flag.",
    )
    parser.add_argument(
        "--cost-weight",
        type=float,
        default=DEFAULT_COST_WEIGHT,
        help="Fallback cost weight used when utility is missing.",
    )
    parser.add_argument(
        "--budget-order",
        default=",".join(_budget_order_from_defaults()),
        help="Comma-separated canonical budget order.",
    )
    parser.add_argument(
        "--skip-invalid",
        action="store_true",
        help="Skip malformed JSON lines instead of failing.",
    )
    return parser.parse_args()


def _write_jsonl(path: Path, records: Sequence[Mapping[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def _write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def main() -> int:
    args = _parse_args()
    input_paths = _expand_input_paths(args.inputs)
    if not input_paths:
        raise SystemExit("No input JSONL files matched the provided paths.")

    rows, warnings = _read_jsonl_files(input_paths, skip_invalid=args.skip_invalid)
    if not rows:
        raise SystemExit("No valid JSON objects were found in the input files.")

    group_keys = _parse_csv(args.group_keys)
    budget_order = _parse_csv(args.budget_order)
    if not group_keys:
        raise SystemExit("--group-keys must contain at least one key.")
    if not budget_order:
        raise SystemExit("--budget-order must contain at least one budget.")

    grouped_rows = _group_rows(rows, group_keys)
    records, summary = _summarize_groups(
        grouped_rows,
        group_keys=group_keys,
        budget_order=budget_order,
        budget_key=args.budget_key,
        utility_key=args.utility_key,
        cost_key=args.cost_key,
        correct_key=args.correct_key,
        cost_weight=args.cost_weight,
    )
    summary.update(
        {
            "input_files": [str(path) for path in input_paths],
            "group_keys": list(group_keys),
            "field_names": {
                "budget": args.budget_key,
                "utility": args.utility_key,
                "cost": args.cost_key,
                "correct": args.correct_key,
            },
            "cost_weight": args.cost_weight,
        }
    )

    if args.format == "jsonl":
        _write_jsonl(args.output, [record.to_json_dict() for record in records])
        summary_path = args.summary_output or args.output.with_suffix(".summary.json")
        _write_json(summary_path, summary)
    else:
        payload = {
            "labels": [record.to_json_dict() for record in records],
            "summary": summary,
        }
        _write_json(args.output, payload)
        if args.summary_output is not None:
            _write_json(args.summary_output, summary)

    print("label builder complete")
    print(f"- inputs: {len(input_paths)} files")
    print(f"- rows: {len(rows)}")
    print(f"- groups: {len(records)}")
    print(f"- output: {args.output}")
    if args.format == "jsonl":
        summary_path = args.summary_output or args.output.with_suffix(".summary.json")
        print(f"- summary: {summary_path}")
    for warning in warnings:
        print(f"warning: {warning}")
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
