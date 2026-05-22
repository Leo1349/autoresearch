from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Sequence

from eco_thinker.analysis.pac_delta import simulate_pac_delta, summary_markdown
from eco_thinker.analysis.tacit_features import write_csv, write_json, write_jsonl


DEFAULT_OUTPUT = Path("research/local_validation/pac_delta_2026-05-20")


def build_proxy_rows_from_predictions(
    prediction_rows: Sequence[dict[str, Any]],
    *,
    lambda_value: float = 0.001,
) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], dict[str, dict[str, Any]]] = {}
    for row in prediction_rows:
        budget = _fixed_budget(row)
        if budget not in {"b0", "b1"}:
            continue
        key = (str(row.get("environment", "")), str(row.get("example_id", "")))
        grouped.setdefault(key, {})[budget] = row

    rows: list[dict[str, Any]] = []
    for (environment, example_id), by_budget in sorted(grouped.items()):
        if "b0" not in by_budget or "b1" not in by_budget:
            continue
        b0 = by_budget["b0"]
        b1 = by_budget["b1"]
        cost_delta = _float(b1.get("cost")) - _float(b0.get("cost"))
        record: dict[str, Any] = {
            "example_id": example_id,
            "environment": environment,
            "task": b0.get("task") or b1.get("task"),
            "model": b0.get("model") or b1.get("model"),
            "target": b0.get("target") or b1.get("target"),
            "parsed_target": b0.get("parsed_target") or b1.get("parsed_target"),
            "budget_order": ["b0", "b1"],
            "utility_by_budget": {
                "b0": _round(_float(b0.get("utility"))),
                "b1": _round(_float(b1.get("utility"))),
            },
            "regret_by_budget": {
                "b0": _round(_float(b0.get("regret"))),
                "b1": _round(_float(b1.get("regret"))),
            },
            "accuracy_by_budget": {
                "b0": _round(_float(b0.get("accuracy"))),
                "b1": _round(_float(b1.get("accuracy"))),
            },
            "cost_by_budget": {
                "b0": _round(_float(b0.get("cost"))),
                "b1": _round(_float(b1.get("cost"))),
            },
            "cost_only_proxy": _round(-float(lambda_value) * cost_delta),
        }
        if _is_number(b0.get("prompt_tokens")) and _is_number(b1.get("prompt_tokens")):
            token_delta = _float(b1.get("prompt_tokens")) - _float(b0.get("prompt_tokens"))
            record["prompt_tokens_only_proxy"] = _round(-float(lambda_value) * token_delta)
        if _is_number(b0.get("prompt_chars")) and _is_number(b1.get("prompt_chars")):
            char_delta = _float(b1.get("prompt_chars")) - _float(b0.get("prompt_chars"))
            record["prompt_chars_only_proxy"] = _round(-float(lambda_value) * char_delta)
        if _has_nonzero_pair(b0.get("log_prob"), b1.get("log_prob")):
            record["log_prob_delta_proxy"] = _round(
                _float(b1.get("log_prob")) - _float(b0.get("log_prob"))
            )
        rows.append(record)
    return rows


def main() -> int:
    args = _parse_args()
    prediction_rows = _read_jsonl(args.input)
    proxy_rows = build_proxy_rows_from_predictions(prediction_rows, lambda_value=args.lambda_value)
    if not proxy_rows:
        print("No complete b0/b1 fixed-policy rows found.")
        return 1

    proxy_fields = available_proxy_fields(proxy_rows, _parse_csv(args.proxy_fields))
    results = simulate_pac_delta(
        proxy_rows,
        k_values=_parse_ints(args.k_values),
        seeds=_parse_ints(args.seeds),
        proxy_fields=proxy_fields,
        audit_ratio_threshold=args.audit_ratio_threshold,
        z=args.z,
    )

    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(args.output_dir / "pac_delta_proxy_rows.jsonl", proxy_rows)
    write_csv(args.output_dir / "pac_delta_results.csv", results)
    write_json(
        args.output_dir / "pac_delta_summary.json",
        {
            "input": str(args.input),
            "row_count": len(proxy_rows),
            "proxy_fields": proxy_fields,
            "k_values": _parse_ints(args.k_values),
            "seeds": _parse_ints(args.seeds),
            "result_count": len(results),
            "aggregate": _aggregate_results(results),
            "comparison": build_comparison_rows(results, protocol=args.output_dir.name),
        },
    )
    write_csv(
        args.output_dir / "pac_delta_comparison.csv",
        build_comparison_rows(results, protocol=args.output_dir.name),
    )
    (args.output_dir / "pac_delta_summary.md").write_text(
        summary_markdown(results, title="PAC-Delta Offline Summary"),
        encoding="utf-8",
    )
    print(f"Wrote PAC-Delta outputs to {args.output_dir}")
    return 0


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run PAC-Delta offline phase-1 analysis.")
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--lambda-value", type=float, default=0.001)
    parser.add_argument("--k-values", default="2,4,8,16")
    parser.add_argument("--seeds", default="0,1,2,3,4")
    parser.add_argument(
        "--proxy-fields",
        default=(
            "target_only_point,target_only,cost_only_proxy,"
            "prompt_tokens_only_proxy,prompt_chars_only_proxy,log_prob_delta_proxy"
        ),
    )
    parser.add_argument("--audit-ratio-threshold", type=float, default=1.0)
    parser.add_argument("--z", type=float, default=1.64)
    return parser.parse_args()


def build_comparison_rows(
    results: Sequence[dict[str, Any]],
    *,
    protocol: str,
) -> list[dict[str, Any]]:
    aggregate = _aggregate_results(results)
    target_by_k = {
        int(row["k"]): row
        for row in aggregate
        if row["proxy_field"] == "target_only"
    }
    records: list[dict[str, Any]] = []
    for row in aggregate:
        k = int(row["k"])
        target = target_by_k.get(k, row)
        records.append(
            {
                "protocol": protocol,
                "method": _method_name(str(row["proxy_field"])),
                "proxy_field": row["proxy_field"],
                "k": k,
                "cases": row["cases"],
                "mean_utility": row["mean_utility"],
                "mean_regret": row["mean_regret"],
                "mean_accuracy": row["mean_accuracy"],
                "mean_cost": row["mean_cost"],
                "sign_accuracy": row["sign_accuracy"],
                "proxy_use_rate": row["proxy_use_rate"],
                "mean_ci_width": row["mean_ci_width"],
                "over_escalation_rate": row["over_escalation_rate"],
                "under_escalation_rate": row["under_escalation_rate"],
                "utility_delta_vs_target_only_ci": _round(
                    _float(row["mean_utility"]) - _float(target["mean_utility"])
                ),
                "regret_delta_vs_target_only_ci": _round(
                    _float(row["mean_regret"]) - _float(target["mean_regret"])
                ),
                "sign_accuracy_delta_vs_target_only_ci": _round(
                    _float(row["sign_accuracy"]) - _float(target["sign_accuracy"])
                ),
                "ci_width_delta_vs_target_only_ci": _round(
                    _float(row["mean_ci_width"]) - _float(target["mean_ci_width"])
                ),
            }
        )
    return records


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            raw = line.strip()
            if raw:
                rows.append(json.loads(raw))
    return rows


def available_proxy_fields(rows: Sequence[dict[str, Any]], requested: Sequence[str]) -> list[str]:
    fields: list[str] = []
    for field in requested:
        if field in {"target_only", "target_only_point"}:
            fields.append(field)
            continue
        if any(_is_number(row.get(field)) for row in rows):
            fields.append(field)
    return fields


def _aggregate_results(rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for row in rows:
        grouped.setdefault((str(row["proxy_field"]), int(row["k"])), []).append(row)

    records: list[dict[str, Any]] = []
    for (proxy_field, k), items in sorted(grouped.items()):
        records.append(
            {
                "proxy_field": proxy_field,
                "k": k,
                "cases": len(items),
                "mean_utility": _round(_mean(_float(item.get("mean_utility")) for item in items)),
                "mean_regret": _round(_mean(_float(item.get("mean_regret")) for item in items)),
                "mean_accuracy": _round(_mean(_float(item.get("mean_accuracy")) for item in items)),
                "mean_cost": _round(_mean(_float(item.get("mean_cost")) for item in items)),
                "sign_accuracy": _round(_mean(1.0 if item.get("sign_correct") else 0.0 for item in items)),
                "proxy_use_rate": _round(_mean(1.0 if item.get("proxy_used") else 0.0 for item in items)),
                "mean_ci_width": _round(_mean(_float(item.get("ci_width")) for item in items)),
                "over_escalation_rate": _round(_mean(1.0 if item.get("over_escalation") else 0.0 for item in items)),
                "under_escalation_rate": _round(_mean(1.0 if item.get("under_escalation") else 0.0 for item in items)),
            }
        )
    return records


def _method_name(proxy_field: str) -> str:
    if proxy_field == "target_only_point":
        return "SASC target-only point"
    if proxy_field == "target_only":
        return "PAC target-only CI"
    return f"PAC {proxy_field}"


def _fixed_budget(row: dict[str, Any]) -> str | None:
    policy = str(row.get("policy", ""))
    if policy == "always_b0":
        return "b0"
    if policy == "always_b1":
        return "b1"
    note = str(row.get("note", ""))
    if note == "fixed:b0":
        return "b0"
    if note == "fixed:b1":
        return "b1"
    return None


def _parse_ints(raw: str) -> list[int]:
    return [int(item.strip()) for item in raw.split(",") if item.strip()]


def _parse_csv(raw: str) -> list[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


def _mean(values) -> float:
    materialized = [float(value) for value in values]
    return sum(materialized) / len(materialized) if materialized else 0.0


def _is_number(value: object) -> bool:
    if value in (None, ""):
        return False
    try:
        float(value)
    except (TypeError, ValueError):
        return False
    return True


def _has_nonzero_pair(left: object, right: object) -> bool:
    if not _is_number(left) or not _is_number(right):
        return False
    return abs(_float(left)) > 1e-12 or abs(_float(right)) > 1e-12


def _float(value: object) -> float:
    if value in (None, ""):
        return 0.0
    return float(value)


def _round(value: float) -> float:
    rounded = round(float(value), 6)
    return 0.0 if rounded == -0.0 else rounded


if __name__ == "__main__":
    raise SystemExit(main())
