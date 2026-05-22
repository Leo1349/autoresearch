from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any

from eco_thinker.analysis.metrics import safe_mean
from eco_thinker.budgets import BudgetLevel, DEFAULT_BUDGET_ORDER
from eco_thinker.labels import compute_regret, compute_utility
from eco_thinker.models import HFCausalLMAdapter
from eco_thinker.parsers import extract_final_answer_key
from eco_thinker.scripts.run_smoke import (
    RunRow,
    _extract_target,
    _iter_docs,
    _load_task,
    _render_prompt,
    _run_budget,
)
from eco_thinker.selection import select_answer_candidate


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run a batch of budget-evaluation jobs while loading the model only once."
    )
    parser.add_argument("--spec", type=Path, required=True, help="JSON file describing suite jobs.")
    parser.add_argument("--model", required=True, help="HF model name used for every job in the suite.")
    parser.add_argument("--device", default="cpu", help="Torch device, e.g. cpu or cuda:0.")
    parser.add_argument(
        "--torch-dtype",
        default="",
        help="Optional torch dtype such as float16 or bfloat16.",
    )
    parser.add_argument(
        "--trust-remote-code",
        action="store_true",
        help="Pass trust_remote_code=True to the HF loaders.",
    )
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--cost-weight", type=float, default=0.001)
    parser.add_argument("--execution-mode", default="benchmark")
    parser.add_argument("--run-note", default="")
    parser.add_argument(
        "--summary-output",
        type=Path,
        default=None,
        help="Optional JSON summary path. Defaults to <spec>.suite_summary.json in the spec directory.",
    )
    return parser.parse_args()


def _seed_everything(seed: int) -> None:
    random.seed(seed)
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except Exception:
        pass


def _read_spec(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Suite spec must be a JSON object.")
    jobs = payload.get("jobs")
    if not isinstance(jobs, list) or not jobs:
        raise ValueError("Suite spec must contain a non-empty 'jobs' list.")
    return payload


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> int:
    args = _parse_args()
    _seed_everything(args.seed)

    spec = _read_spec(args.spec.resolve())
    jobs: list[dict[str, Any]] = list(spec["jobs"])
    adapter = HFCausalLMAdapter.from_pretrained(
        model_name=args.model,
        device=args.device,
        trust_remote_code=args.trust_remote_code,
        torch_dtype=args.torch_dtype or None,
    )

    overall_rows = 0
    job_summaries: list[dict[str, Any]] = []

    for job_index, job in enumerate(jobs, start=1):
        task_name = str(job["task"]).strip()
        environment = str(job["environment"]).strip()
        output_path = Path(str(job["output_path"])).resolve()
        limit = int(job.get("limit", 1))
        offset = int(job.get("offset", 0))
        note = str(job.get("run_note", "")).strip()
        merged_note = ", ".join(part for part in (args.run_note, note) if part)

        task = _load_task(task_name)
        docs = _iter_docs(task, limit, offset)
        if not docs:
            raise RuntimeError(f"No docs found for task={task_name}, limit={limit}, offset={offset}.")

        rows: list[RunRow] = []
        regrets: list[float] = []
        utilities: list[float] = []

        for doc_id, doc in docs:
            prompt = _render_prompt(task, doc)
            target = _extract_target(task, doc)
            parsed_target = extract_final_answer_key(target) or ""

            raw_predictions: dict[BudgetLevel, list[Any]] = {}
            token_costs: dict[BudgetLevel, tuple[int, int]] = {}
            for budget_level in DEFAULT_BUDGET_ORDER:
                predictions, prompt_tokens, completion_tokens = _run_budget(adapter, prompt, budget_level)
                raw_predictions[budget_level] = predictions
                token_costs[budget_level] = (prompt_tokens, completion_tokens)

            utilities_by_budget: dict[BudgetLevel, float] = {}
            decision_info: dict[BudgetLevel, dict[str, Any]] = {}
            for budget_level in DEFAULT_BUDGET_ORDER:
                candidates = raw_predictions[budget_level]
                selection = select_answer_candidate(
                    [candidate.text for candidate in candidates],
                    candidate_completion_tokens=[candidate.completion_tokens for candidate in candidates],
                )
                selected = candidates[selection.selected_index] if candidates else None
                parsed_prediction = selection.selected_answer_key
                prompt_tokens, completion_tokens = token_costs[budget_level]
                cost = float(prompt_tokens + completion_tokens)
                correct = bool(parsed_prediction) and parsed_prediction == parsed_target
                log_prob = float(selected.log_prob) if selected is not None else 0.0
                utility = compute_utility(correct=correct, cost=cost, cost_weight=args.cost_weight)
                utilities_by_budget[budget_level] = utility
                decision_info[budget_level] = {
                    "selected": selected,
                    "parsed_prediction": parsed_prediction,
                    "cost": cost,
                    "correct": correct,
                    "prompt_tokens": prompt_tokens,
                    "completion_tokens": completion_tokens,
                    "log_prob": log_prob,
                    "selection": selection,
                    "candidate_texts": [candidate.text for candidate in candidates],
                    "candidate_completion_tokens": [candidate.completion_tokens for candidate in candidates],
                    "candidate_log_probs": [float(candidate.log_prob) for candidate in candidates],
                }

            oracle_budget = max(
                DEFAULT_BUDGET_ORDER,
                key=lambda budget: (utilities_by_budget[budget], -DEFAULT_BUDGET_ORDER.index(budget)),
            )

            for budget_level in DEFAULT_BUDGET_ORDER:
                info = decision_info[budget_level]
                utility = utilities_by_budget[budget_level]
                regret = compute_regret(
                    selected_budget=budget_level,
                    utilities=utilities_by_budget,
                )
                regrets.append(regret)
                utilities.append(utility)
                selected = info["selected"]
                selection = info["selection"]
                rows.append(
                    RunRow(
                        example_id=f"{task_name}:{doc_id}",
                        doc_id=int(doc_id),
                        environment=environment,
                        task=task_name,
                        budget=budget_level.value,
                        model=args.model,
                        prompt=prompt,
                        target=target,
                        raw_prediction=selected.text if selected is not None else "",
                        parsed_prediction=str(info["parsed_prediction"]),
                        parsed_target=parsed_target,
                        correct=bool(info["correct"]),
                        cost=float(info["cost"]),
                        prompt_tokens=int(info["prompt_tokens"]),
                        completion_tokens=int(info["completion_tokens"]),
                        utility=float(utility),
                        regret=float(regret),
                        oracle_budget=oracle_budget.value,
                        selected_from_candidates=len(info["candidate_texts"]),
                        selected_candidate_index=int(selection.selected_index),
                        selected_answer_key=str(selection.selected_answer_key),
                        log_prob=float(info["log_prob"]),
                        selection_method=str(selection.selection_method),
                        candidate_answer_keys=list(selection.candidate_answer_keys),
                        candidate_vote_counts=dict(selection.candidate_vote_counts),
                        metadata={
                            "seed": args.seed,
                            "cost_weight": args.cost_weight,
                            "execution_mode": args.execution_mode,
                            "paper_target_model": str(spec.get("paper_target_model", "")),
                            "prompt_preview": prompt[:120],
                            "run_note": merged_note,
                            "suite_job_index": job_index,
                            "suite_job_name": str(job.get("name", task_name)),
                            "candidate_texts": info["candidate_texts"],
                            "candidate_completion_tokens": info["candidate_completion_tokens"],
                            "candidate_log_probs": info["candidate_log_probs"],
                        },
                    )
                )

        _write_jsonl(output_path, [row.to_json_dict() for row in rows])
        overall_rows += len(rows)
        job_summaries.append(
            {
                "job_index": job_index,
                "name": str(job.get("name", task_name)),
                "task": task_name,
                "environment": environment,
                "limit": limit,
                "offset": offset,
                "output_path": str(output_path),
                "row_count": len(rows),
                "example_count": len(docs),
                "mean_utility": safe_mean(utilities),
                "mean_regret": safe_mean(regrets),
            }
        )
        print(
            f"[{job_index}/{len(jobs)}] {task_name} -> {environment} "
            f"rows={len(rows)} examples={len(docs)} output={output_path}"
        )

    summary = {
        "spec": str(args.spec.resolve()),
        "model": args.model,
        "device": args.device,
        "torch_dtype": args.torch_dtype or None,
        "execution_mode": args.execution_mode,
        "job_count": len(jobs),
        "row_count": overall_rows,
        "jobs": job_summaries,
    }
    summary_path = args.summary_output or args.spec.resolve().with_name(f"{args.spec.stem}.suite_summary.json")
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"suite complete: jobs={len(jobs)} rows={overall_rows}")
    print(f"summary={summary_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
