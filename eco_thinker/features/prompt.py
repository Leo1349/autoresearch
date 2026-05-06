from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class PromptFeatures:
    """Cheap prompt-side features used by the first router stub."""

    example_id: str
    environment: str
    task: str
    model: str
    question_group_key: str
    prompt_tokens: int
    prompt_chars: int
    prompt_words: int
    prompt_lines: int
    digit_ratio: float
    whitespace_ratio: float
    contains_return_only: float
    contains_reason_briefly: float
    contains_exact_structure: float
    contains_step_literal: float
    contains_percent: float
    contains_dollar: float
    digit_char_count: float
    number_count: float
    max_number: float
    sum_numbers: float
    operator_count: float

    def to_numeric_dict(self) -> dict[str, float]:
        return {
            "prompt_tokens": float(self.prompt_tokens),
            "prompt_chars": float(self.prompt_chars),
            "prompt_words": float(self.prompt_words),
            "prompt_lines": float(self.prompt_lines),
            "digit_ratio": float(self.digit_ratio),
            "whitespace_ratio": float(self.whitespace_ratio),
            "contains_return_only": float(self.contains_return_only),
            "contains_reason_briefly": float(self.contains_reason_briefly),
            "contains_exact_structure": float(self.contains_exact_structure),
            "contains_step_literal": float(self.contains_step_literal),
            "contains_percent": float(self.contains_percent),
            "contains_dollar": float(self.contains_dollar),
            "digit_char_count": float(self.digit_char_count),
            "number_count": float(self.number_count),
            "max_number": float(self.max_number),
            "sum_numbers": float(self.sum_numbers),
            "operator_count": float(self.operator_count),
        }


_QUESTION_BLOCK_PATTERN = re.compile(
    r"question:\s*(.+?)(?:\n(?:answer|final answer|let's|return only|reasoning)|$)",
    flags=re.IGNORECASE | re.DOTALL,
)
_NUMBER_PATTERN = re.compile(r"[-+]?(?:\d+(?:\.\d+)?|\.\d+)")


def _extract_question_group_key(prompt: str) -> str:
    match = _QUESTION_BLOCK_PATTERN.search(prompt)
    if match:
        text = match.group(1)
    else:
        text = prompt
    return " ".join(text.split()).lower()


def build_prompt_features(
    *,
    example_id: str,
    environment: str,
    task: str,
    model: str,
    prompt: str,
    prompt_tokens: int,
) -> PromptFeatures:
    text = prompt or ""
    lower_text = text.lower()
    prompt_chars = len(text)
    prompt_words = len(text.split())
    prompt_lines = len([line for line in text.splitlines() if line.strip()])
    digit_count = sum(ch.isdigit() for ch in text)
    whitespace_count = sum(ch.isspace() for ch in text)
    numbers = [float(match.group(0)) for match in _NUMBER_PATTERN.finditer(text)]
    operator_count = sum(text.count(symbol) for symbol in ("+", "-", "*", "/", "=", "%"))

    digit_ratio = (digit_count / prompt_chars) if prompt_chars else 0.0
    whitespace_ratio = (whitespace_count / prompt_chars) if prompt_chars else 0.0

    return PromptFeatures(
        example_id=example_id,
        environment=environment,
        task=task,
        model=model,
        question_group_key=_extract_question_group_key(text),
        prompt_tokens=int(prompt_tokens),
        prompt_chars=prompt_chars,
        prompt_words=prompt_words,
        prompt_lines=prompt_lines,
        digit_ratio=digit_ratio,
        whitespace_ratio=whitespace_ratio,
        contains_return_only=float("return only" in lower_text),
        contains_reason_briefly=float("reason briefly" in lower_text or "let's reason briefly" in lower_text),
        contains_exact_structure=float("step 1" in lower_text or "step-by-step" in lower_text or "follow this structure" in lower_text),
        contains_step_literal=float("step" in lower_text),
        contains_percent=float("%" in text or "percent" in lower_text),
        contains_dollar=float("$" in text or "dollar" in lower_text),
        digit_char_count=float(digit_count),
        number_count=float(len(numbers)),
        max_number=max(numbers) if numbers else 0.0,
        sum_numbers=sum(numbers) if numbers else 0.0,
        operator_count=float(operator_count),
    )
