from __future__ import annotations

import argparse
import json
import random
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from eco_thinker.analysis.metrics import safe_mean, summarize_regret_run
from eco_thinker.budgets import BudgetLevel, DEFAULT_BUDGET_ORDER, get_budget_spec
from eco_thinker.labels import compute_regret, compute_utility
from eco_thinker.models import HFCausalLMAdapter
from eco_thinker.models.base import GenerationResult
from eco_thinker.parsers import extract_final_answer_key
from eco_thinker.selection import select_answer_candidate
from eco_thinker.tasks import build_task_manager, get_environment


DEFAULT_MODEL = "sshleifer/tiny-gpt2"
DEFAULT_TASK = "eco_gsm8k_direct"
DEFAULT_OUTPUT = Path("research") / "smoke_results.jsonl"
DEFAULT_EXECUTION_MODE = "smoke"


@dataclass(frozen=True)
class RunRow:
    """One smoke-test record written to JSONL."""

    example_id: str
    doc_id: int
    environment: str
    task: str
    budget: str
    model: str
    prompt: str
    target: str
    raw_prediction: str
    parsed_prediction: str
    parsed_target: str
    correct: bool
    cost: float
    prompt_tokens: int
    completion_tokens: int
    utility: float
    regret: float
    oracle_budget: str
    selected_from_candidates: int = 1
    selected_candidate_index: int = 0
    selected_answer_key: str = ""
    log_prob: float = 0.0
    selection_method: str = "single"
    candidate_answer_keys: list[str] = field(default_factory=list)
    candidate_vote_counts: dict[str, int] = field(default_factory=dict)
    metadata: dict[str, Any] | None = None

    def to_json_dict(self) -> dict[str, Any]:
        return asdict(self)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="CPU-friendly smoke runner for the shift-aware value-of-compute project."
    )
    parser.add_argument(
        "--task",
        default=DEFAULT_TASK,
        help="Custom lm-eval task name from eco_thinker/lm_eval_tasks.",
    )
    parser.add_argument(
        "--environment",
        default="",
        help="Optional paper environment name such as S1, T1, or T4.",
    )
    parser.add_argument(
        "--environment-label",
        default="",
        help="Optional free-form environment label used when --environment is not registered.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=2,
        help="Number of test docs to process.",
    )
    parser.add_argument(
        "--offset",
        type=int,
        default=0,
        help="Optional start offset into the task evaluation docs before taking --limit rows.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help="Tiny Hugging Face causal LM suitable for CPU smoke tests.",
    )
    parser.add_argument(
        "--output-path",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="JSONL file to write smoke-test records to.",
    )
    parser.add_argument(
        "--device",
        default="cpu",
        help="Torch device for the tiny model.",
    )
    parser.add_argument(
        "--torch-dtype",
        default="",
        help="Optional torch dtype name such as float16 or bfloat16 for remote GPU runs.",
    )
    parser.add_argument(
        "--trust-remote-code",
        action="store_true",
        help="Pass trust_remote_code=True to Hugging Face model/tokenizer loaders.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=13,
        help="Random seed for reproducibility.",
    )
    parser.add_argument(
        "--cost-weight",
        type=float,
        default=0.001,
        help="Cost weight for utility = correct - cost_weight * cost.",
    )
    parser.add_argument(
        "--execution-mode",
        default=DEFAULT_EXECUTION_MODE,
        help="Execution mode label stored in metadata, e.g. smoke or pilot.",
    )
    parser.add_argument(
        "--run-note",
        default="",
        help="Optional free-form note recorded in metadata for later analysis.",
    )
    return parser.parse_args()


def _seed_everything(seed: int) -> None:
    random.seed(seed)
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():  # pragma: no cover - CPU smoke path
            torch.cuda.manual_seed_all(seed)
    except Exception:
        pass


def _load_task(task_name: str):
    task_manager = build_task_manager()
    loaded = task_manager.load([task_name])
    task = loaded["tasks"][task_name]
    return task


def _iter_docs(task, limit: int, offset: int = 0):
    if offset < 0:
        raise ValueError("--offset must be >= 0")
    if offset == 0:
        return list(task.doc_iterator(limit=limit))
    sample_ids = list(range(offset, offset + limit))
    return list(task.doc_iterator(samples=sample_ids))


def _render_prompt(task, doc: dict[str, Any]) -> str:
    prompt = task.doc_to_text(doc)
    return prompt.strip()


def _extract_target(task, doc: dict[str, Any]) -> str:
    target = task.doc_to_target(doc)
    if isinstance(target, list):
        target = target[0] if target else ""
    return str(target).strip()


def _run_budget(
    adapter: HFCausalLMAdapter,
    prompt: str,
    budget_level: BudgetLevel,
) -> tuple[list[GenerationResult], int, int]:
    spec = get_budget_spec(budget_level)
    if spec.do_sample and spec.num_samples > 1:
        outputs = adapter.generate_many(prompt=prompt, budget=spec, num_generations=spec.num_samples)
    else:
        outputs = [adapter.generate(prompt=prompt, budget=spec)]

    prompt_tokens = outputs[0].prompt_tokens if outputs else 0
    completion_tokens = sum(output.completion_tokens for output in outputs)
    return outputs, prompt_tokens, completion_tokens


def main() -> int:
    args = _parse_args()
    _seed_everything(args.seed)

    environment_name = args.environment.strip()
    paper_target_model = ""
    task_name = args.task
    custom_environment_label = args.environment_label.strip()
    if environment_name:
        environment = get_environment(environment_name)
        task_name = environment.task_name
        paper_target_model = environment.model
    elif custom_environment_label:
        environment_name = custom_environment_label

    task = _load_task(task_name)
    docs = _iter_docs(task, args.limit, args.offset)
    if not docs:
        print(f"No docs found for task {task_name}.")
        return 1

    adapter = HFCausalLMAdapter.from_pretrained(
        model_name=args.model,
        device=args.device,
        trust_remote_code=args.trust_remote_code,
        torch_dtype=args.torch_dtype or None,
    )

    args.output_path.parent.mkdir(parents=True, exist_ok=True)
    rows: list[RunRow] = []

    for doc_id, doc in docs:
        prompt = _render_prompt(task, doc)
        target = _extract_target(task, doc)
        parsed_target = extract_final_answer_key(target) or ""

        raw_predictions: dict[BudgetLevel, list[GenerationResult]] = {}
        token_costs: dict[BudgetLevel, tuple[int, int]] = {}

        for budget_level in DEFAULT_BUDGET_ORDER:
            predictions, prompt_tokens, completion_tokens = _run_budget(adapter, prompt, budget_level)
            raw_predictions[budget_level] = predictions
            token_costs[budget_level] = (prompt_tokens, completion_tokens)

        utilities = {}
        decision_info = {}

        for budget_level in DEFAULT_BUDGET_ORDER:
            candidates = raw_predictions[budget_level]
            selection = select_answer_candidate(
                [candidate.text for candidate in candidates],
                candidate_completion_tokens=[candidate.completion_tokens for candidate in candidates],
            )
            selected = candidates[selection.selected_index] if candidates else GenerationResult(text="")
            parsed_prediction = selection.selected_answer_key
            prompt_tokens, completion_tokens = token_costs[budget_level]
            cost = float(prompt_tokens + completion_tokens)
            correct = bool(parsed_prediction) and parsed_prediction == parsed_target
            log_prob = float(selected.log_prob)
            utility = compute_utility(
                correct=correct,
                cost=cost,
                cost_weight=args.cost_weight,
            )
            utilities[budget_level] = utility
            decision_info[budget_level] = (
                selected,
                selection.selected_index,
                selection.selected_answer_key,
                selection.selection_method,
                selection.candidate_answer_keys,
                selection.candidate_vote_counts,
                log_prob,
                parsed_prediction,
                cost,
                prompt_tokens,
                completion_tokens,
                correct,
                utility,
            )

        oracle_budget = max(utilities.items(), key=lambda item: item[1])[0]

        for budget_level in DEFAULT_BUDGET_ORDER:
            (
                selected,
                selected_idx,
                selected_answer_key,
                selection_method,
                candidate_answer_keys,
                vote_counts,
                log_prob,
                parsed_prediction,
                cost,
                prompt_tokens,
                completion_tokens,
                correct,
                utility,
            ) = decision_info[budget_level]
            regret = compute_regret(
                selected_budget=budget_level,
                utilities=utilities,
            )
            rows.append(
                RunRow(
                    example_id=f"{task_name}:{doc_id}",
                    doc_id=int(doc_id),
                    environment=environment_name or f"SMOKE::{task_name}",
                    task=task_name,
                    budget=budget_level.value,
                    model=args.model,
                    prompt=prompt,
                    target=target,
                    raw_prediction=selected.text,
                    parsed_prediction=parsed_prediction,
                    parsed_target=parsed_target,
                    correct=correct,
                    cost=cost,
                    prompt_tokens=prompt_tokens,
                    completion_tokens=completion_tokens,
                    utility=utility,
                    regret=regret,
                    oracle_budget=oracle_budget.value,
                    selected_from_candidates=len(raw_predictions[budget_level]),
                    selected_candidate_index=selected_idx,
                    selected_answer_key=selected_answer_key,
                    log_prob=log_prob,
                    selection_method=selection_method,
                    candidate_answer_keys=candidate_answer_keys,
                    candidate_vote_counts=vote_counts,
                    metadata={
                        "seed": args.seed,
                        "cost_weight": args.cost_weight,
                        "execution_mode": args.execution_mode,
                        "paper_target_model": paper_target_model,
                        "prompt_preview": prompt[:120],
                        "run_note": args.run_note,
                        "candidate_texts": [output.text for output in raw_predictions[budget_level]],
                        "candidate_completion_tokens": [output.completion_tokens for output in raw_predictions[budget_level]],
                        "candidate_log_probs": [float(output.log_prob) for output in raw_predictions[budget_level]],
                    },
                )
            )

    with args.output_path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row.to_json_dict(), ensure_ascii=False) + "\n")

    budget_counts = Counter(row.budget for row in rows)
    budget_accuracy = {}
    budget_regret = {}
    for budget in DEFAULT_BUDGET_ORDER:
        selected = [row for row in rows if row.budget == budget.value]
        budget_accuracy[budget.value] = safe_mean(float(row.correct) for row in selected)
        budget_regret[budget.value] = safe_mean(row.regret for row in selected)

    summary = summarize_regret_run(
        regrets=[row.regret for row in rows],
        extra_metrics={
            "accuracy": safe_mean(float(row.correct) for row in rows),
            "avg_cost": safe_mean(row.cost for row in rows),
            "high_regret_rate": safe_mean(float(row.regret > 0.25) for row in rows),
        },
    )

    print("eco_thinker run complete")
    print(f"- execution mode: {args.execution_mode}")
    print(f"- environment: {environment_name or f'SMOKE::{task_name}'}")
    print(f"- task: {task_name}")
    print(f"- docs: {len(docs)}")
    print(f"- records: {len(rows)}")
    print(f"- output: {args.output_path}")
    print(f"- exact accuracy: {summary.metrics['accuracy']:.3f}")
    print(f"- avg regret: {summary.metrics['avg_regret']:.3f}")
    print(f"- high regret rate: {summary.metrics['high_regret_rate']:.3f}")
    print(f"- avg cost: {summary.metrics['avg_cost']:.1f}")
    for budget in DEFAULT_BUDGET_ORDER:
        key = budget.value
        print(
            f"- {key}: count={budget_counts[key]}, "
            f"acc={budget_accuracy[key]:.3f}, regret={budget_regret[key]:.3f}"
        )
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
