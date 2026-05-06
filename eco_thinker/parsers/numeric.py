from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation


_BOXED_PATTERN = re.compile(r"\\boxed\{([^}]*)\}")
_FINAL_PATTERNS = (
    re.compile(
        r"(?:the\s+)?(?:correct\s+)?(?:final\s+)?answer\s*(?::|is)\s*([-+$0-9.,]+)",
        flags=re.IGNORECASE,
    ),
)
_GENERIC_FINAL_PATTERNS = (
    re.compile(
        r"(?:the\s+)?(?:correct\s+)?(?:final\s+)?answer\s*(?::|is)\s*(.+)",
        flags=re.IGNORECASE,
    ),
)
_FALLBACK_NUMBER_PATTERN = re.compile(r"(-?[$0-9.,]{2,})|(-?[0-9]+)")
_STANDALONE_NUMBER_PATTERN = re.compile(r"^\s*[-+$]?[0-9][0-9,]*(?:\.[0-9]+)?\s*$")
_STEP_PREFIX_PATTERN = re.compile(r"^\s*(?:step\s+\d+[\s:.)-]*|\d+[.)]\s+)", flags=re.IGNORECASE)
_FINAL_CUE_PATTERN = re.compile(
    r"\b(?:finally|therefore|thus|hence|altogether|overall|sum(?:\s+up)?|in total|profit|result)\b",
    flags=re.IGNORECASE,
)
_ANSWER_PREFIX_PATTERN = re.compile(
    r"^(?:the\s+)?(?:correct\s+)?(?:final\s+)?answer\s*(?::|is)\s*",
    flags=re.IGNORECASE,
)
_MATHISH_PATTERN = re.compile(r"[\\{}_^()\[\]]")


def extract_boxed_answer(text: str) -> str | None:
    """Extract the innermost boxed answer if present."""

    matches = _BOXED_PATTERN.findall(text)
    if not matches:
        return None
    return matches[-1].strip()


def _strip_math_wrappers(text: str) -> str:
    cleaned = text.strip().strip("`")
    while cleaned.startswith("$") and cleaned.endswith("$") and len(cleaned) >= 2:
        cleaned = cleaned[1:-1].strip()
    cleaned = cleaned.replace("\\left", "").replace("\\right", "")
    return cleaned.strip()


def normalize_numeric_text(text: str) -> str:
    """Normalize a numeric answer into a parser-friendly string."""

    cleaned = _strip_math_wrappers(text)
    cleaned = cleaned.replace(",", "").replace("$", "")
    if cleaned.endswith("."):
        cleaned = cleaned[:-1]
    return cleaned.strip()


def canonicalize_numeric_text(text: str) -> str:
    """Normalize equivalent numeric strings such as 3, 3.0, and 003."""

    cleaned = normalize_numeric_text(text)
    if not cleaned:
        return ""

    try:
        value = Decimal(cleaned)
    except InvalidOperation:
        return cleaned

    normalized = format(value.normalize(), "f")
    if "." in normalized:
        normalized = normalized.rstrip("0").rstrip(".")
    if normalized in {"", "-0"}:
        return "0"
    return normalized


def _extract_standalone_numeric_from_line(line: str) -> str | None:
    cleaned = normalize_numeric_text(line)
    if not cleaned:
        return None
    if _STANDALONE_NUMBER_PATTERN.match(cleaned):
        return canonicalize_numeric_text(cleaned)
    return None


def normalize_answer_text(text: str) -> str:
    """Normalize a non-numeric answer key for vote-based candidate selection."""

    cleaned = _strip_math_wrappers(text)
    cleaned = _ANSWER_PREFIX_PATTERN.sub("", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    if cleaned.endswith("."):
        cleaned = cleaned[:-1].rstrip()

    numeric = _extract_standalone_numeric_from_line(cleaned)
    if numeric:
        return numeric

    if _MATHISH_PATTERN.search(cleaned) or "," in cleaned or "/" in cleaned:
        return re.sub(r"\s+", "", cleaned).lower()
    return cleaned.lower()


def _nonempty_lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def _extract_explicit_final_numeric(text: str) -> str | None:
    matches: list[re.Match[str]] = []
    for pattern in _FINAL_PATTERNS:
        matches.extend(pattern.finditer(text))
    if not matches:
        return None
    return canonicalize_numeric_text(matches[-1].group(1))


def _extract_explicit_answer_span(text: str) -> str | None:
    boxed = extract_boxed_answer(text)
    if boxed:
        return boxed.strip()

    matches: list[re.Match[str]] = []
    for pattern in _GENERIC_FINAL_PATTERNS:
        matches.extend(pattern.finditer(text))
    if not matches:
        return None
    return matches[-1].group(1).strip()


def _is_step_like_line(line: str) -> bool:
    return bool(_STEP_PREFIX_PATTERN.match(line))


def _extract_numeric_from_line(line: str, *, allow_fallback: bool = True) -> str | None:
    explicit = _extract_explicit_final_numeric(line)
    if explicit:
        return explicit

    standalone = _extract_standalone_numeric_from_line(line)
    if standalone:
        return standalone

    if not allow_fallback or _is_step_like_line(line):
        return None

    matches = list(_FALLBACK_NUMBER_PATTERN.finditer(line))
    if not matches:
        return None
    return canonicalize_numeric_text(matches[-1].group(0))


def extract_final_numeric(text: str) -> str | None:
    """Best-effort numeric extraction for GSM8K and similar tasks."""

    explicit_span = _extract_explicit_answer_span(text)
    if explicit_span:
        numeric = _extract_standalone_numeric_from_line(explicit_span)
        if numeric:
            return numeric

    numeric = _extract_explicit_final_numeric(text)
    if numeric:
        return numeric

    lines = _nonempty_lines(text)
    if not lines:
        return _extract_numeric_from_line(text, allow_fallback=True)

    for line in reversed(lines[-5:]):
        numeric = _extract_standalone_numeric_from_line(line)
        if numeric:
            return numeric

    for line in reversed(lines[-3:]):
        numeric = _extract_numeric_from_line(line, allow_fallback=False)
        if numeric:
            return numeric
        if _FINAL_CUE_PATTERN.search(line):
            numeric = _extract_numeric_from_line(line, allow_fallback=True)
            if numeric:
                return numeric

    if len(lines) == 1 and not _is_step_like_line(lines[0]):
        numeric = _extract_numeric_from_line(lines[0], allow_fallback=True)
        if numeric:
            return numeric

    numeric = _extract_standalone_numeric_from_line(lines[0])
    if numeric:
        return numeric

    return None


def extract_final_answer_key(text: str) -> str | None:
    """
    Produce a compact answer key suitable for candidate voting.

    Explicit boxed/final-answer spans are normalized first. Numeric fallbacks
    are only used when no cleaner answer span exists.
    """

    explicit_span = _extract_explicit_answer_span(text)
    if explicit_span:
        return normalize_answer_text(explicit_span)

    lines = _nonempty_lines(text)
    if not lines:
        return None

    if len(lines) == 1 and not _is_step_like_line(lines[0]):
        return normalize_answer_text(lines[0])

    numeric = extract_final_numeric(text)
    if numeric:
        return numeric

    for line in reversed(lines[-3:]):
        if len(line) <= 96 and not _is_step_like_line(line):
            return normalize_answer_text(line)

    first_line = lines[0]
    if len(first_line) <= 96 and not _is_step_like_line(first_line):
        return normalize_answer_text(first_line)

    return None
