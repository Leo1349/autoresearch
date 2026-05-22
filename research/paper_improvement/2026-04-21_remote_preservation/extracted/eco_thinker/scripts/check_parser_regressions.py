from __future__ import annotations

import argparse
import json
from pathlib import Path

from eco_thinker.parsers import extract_final_answer_key, extract_final_numeric


CASES = [
    {
        "name": "short_cot_step_values_should_not_override_final_answer",
        "text": (
            "Step 1: Blue fiber needed = 2 bolts.\n"
            "Step 2: White fiber needed = 2 / 2 = 1 bolt.\n"
            "Step 3: Total bolts = 2 + 1 = 3 bolts.\n\n"
            "The answer is 3."
        ),
        "expected_numeric": "3",
        "expected_answer_key": "3",
    },
    {
        "name": "structured_cot_step_index_should_not_parse_as_answer",
        "text": (
            "Step 1. List the known values.\n"
            "Step 2. Compute the result.\n"
            "Step 3. The final answer is 3."
        ),
        "expected_numeric": "3",
        "expected_answer_key": "3",
    },
    {
        "name": "correct_answer_marker_should_override_earlier_number",
        "text": (
            "270000\n"
            "The correct answer is 90000.\n\n"
            "Explanation:\n"
            "- The initial cost was $80,000.\n"
        ),
        "expected_numeric": "90000",
        "expected_answer_key": "90000",
    },
    {
        "name": "boxed_answer_should_be_normalized",
        "text": r"\boxed{260}",
        "expected_numeric": "260",
        "expected_answer_key": "260",
    },
    {
        "name": "math_wrapped_final_answer_should_be_normalized",
        "text": "Final answer: $325$",
        "expected_numeric": "325",
        "expected_answer_key": "325",
    },
]


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Regression checks for numeric answer parsing.")
    parser.add_argument(
        "--report-path",
        type=Path,
        default=None,
        help="Optional JSON report output path.",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()

    results: list[dict[str, str | bool]] = []
    failures = 0
    for case in CASES:
        actual_numeric = extract_final_numeric(case["text"])
        actual_answer_key = extract_final_answer_key(case["text"])
        passed = (
            actual_numeric == case["expected_numeric"]
            and actual_answer_key == case["expected_answer_key"]
        )
        failures += 0 if passed else 1
        results.append(
            {
                "name": case["name"],
                "passed": passed,
                "expected_numeric": case["expected_numeric"],
                "actual_numeric": actual_numeric or "",
                "expected_answer_key": case["expected_answer_key"],
                "actual_answer_key": actual_answer_key or "",
            }
        )

    if args.report_path is not None:
        args.report_path.parent.mkdir(parents=True, exist_ok=True)
        args.report_path.write_text(
            json.dumps(
                {
                    "case_count": len(CASES),
                    "failures": failures,
                    "results": results,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    for result in results:
        status = "PASS" if result["passed"] else "FAIL"
        print(
            f"[{status}] {result['name']} :: "
            f"numeric={result['actual_numeric']} answer_key={result['actual_answer_key']}"
        )

    print(f"parser regression complete: {len(CASES) - failures}/{len(CASES)} passed")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
