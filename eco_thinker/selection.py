from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from eco_thinker.parsers import extract_final_answer_key


@dataclass(frozen=True)
class CandidateSelection:
    selected_index: int
    selected_text: str
    selected_answer_key: str
    selection_method: str
    candidate_answer_keys: list[str]
    candidate_vote_counts: dict[str, int]


def select_answer_candidate(
    candidate_texts: Sequence[str],
    *,
    candidate_completion_tokens: Sequence[int] | None = None,
) -> CandidateSelection:
    texts = [str(text) for text in candidate_texts]
    if not texts:
        return CandidateSelection(
            selected_index=0,
            selected_text="",
            selected_answer_key="",
            selection_method="empty",
            candidate_answer_keys=[],
            candidate_vote_counts={},
        )

    completion_tokens = list(candidate_completion_tokens or [])
    token_values = [
        int(completion_tokens[idx]) if idx < len(completion_tokens) and completion_tokens[idx] is not None else 0
        for idx in range(len(texts))
    ]
    candidate_answer_keys = [extract_final_answer_key(text) or "" for text in texts]

    if len(texts) == 1:
        answer_key = candidate_answer_keys[0]
        vote_counts = {answer_key: 1} if answer_key else {}
        return CandidateSelection(
            selected_index=0,
            selected_text=texts[0],
            selected_answer_key=answer_key,
            selection_method="single",
            candidate_answer_keys=candidate_answer_keys,
            candidate_vote_counts=vote_counts,
        )

    grouped: dict[str, list[int]] = {}
    for idx, answer_key in enumerate(candidate_answer_keys):
        if answer_key:
            grouped.setdefault(answer_key, []).append(idx)

    if not grouped:
        return CandidateSelection(
            selected_index=0,
            selected_text=texts[0],
            selected_answer_key="",
            selection_method="fallback_first",
            candidate_answer_keys=candidate_answer_keys,
            candidate_vote_counts={},
        )

    vote_counts = {answer_key: len(indices) for answer_key, indices in grouped.items()}
    winning_key, winning_indices = min(
        grouped.items(),
        key=lambda item: (
            -len(item[1]),
            min(token_values[idx] for idx in item[1]),
            min(len(texts[idx].strip()) for idx in item[1]),
            min(item[1]),
        ),
    )
    selected_idx = min(
        winning_indices,
        key=lambda idx: (
            token_values[idx],
            len(texts[idx].strip()),
            idx,
        ),
    )
    selection_method = "majority_vote" if vote_counts[winning_key] > 1 else "vote_tiebreak"
    return CandidateSelection(
        selected_index=selected_idx,
        selected_text=texts[selected_idx],
        selected_answer_key=winning_key,
        selection_method=selection_method,
        candidate_answer_keys=candidate_answer_keys,
        candidate_vote_counts=vote_counts,
    )
