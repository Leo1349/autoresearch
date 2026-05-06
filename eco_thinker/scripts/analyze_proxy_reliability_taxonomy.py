"""
Proxy Reliability Taxonomy Analysis

Categorizes each target environment into a 2x2 matrix:
  - Axis 1: b0-fallback vs b1-capture (oracle budget type)
  - Axis 2: b0-b1 agreement vs b0-b1 disagreement (cross-budget divergence signal)

Explains WHY cross-budget divergence proxy succeeds for some environments and fails for others:
  - Case A: b1-capture + high divergence  → proxy works (b0 errors, b1 correct)
  - Case B: b0-fallback + low divergence  → proxy works (both budgets agree on correct answer)
  - Case C: b0-fallback + high divergence → FAIL (both budgets give wrong, different answers)
  - Case D: b1-capture + low divergence   → FAIL (b0 happens to agree with b1)

Usage:
    python -m eco_thinker.scripts.analyze_proxy_reliability_taxonomy \
        --output research/local_validation/proxy_reliability_2026-04-20/
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


RAW_ENV_CONFIGS = [
    {
        "name": "T4",
        "label": "b1-capture",
        "raw_files": [
            "research/remote_runs/2026-03-25_pilot_t4_qwen25_3b_instruct_vote_l256hf/remote_pilot_t4_qwen25_3b_instruct_vote_l256hf.jsonl",
        ],
        "encoding": "utf-8",
    },
    {
        "name": "T6",
        "label": "b0-fallback",
        "raw_files": [
            "research/remote_runs/2026-03-26_pilot_t6_mistral_7b_instruct_v03_vote_l256/remote_pilot_t6_mistral_7b_instruct_v03_vote_l256.jsonl",
        ],
        "encoding": "utf-8",
    },
    {
        "name": "T7",
        "label": "b0-fallback",
        "raw_files": [
            "research/remote_runs/2026-03-26_pilot_t7_mistral_7b_instruct_v03_vote_l128/remote_pilot_t7_mistral_7b_instruct_v03_vote_l128.jsonl",
            "research/remote_runs/2026-03-30_pilot_t7_mistral_7b_instruct_v03_vote_l256appendix/remote_pilot_t7_mistral_7b_instruct_v03_vote_off128_l256appendix.jsonl",
        ],
        "encoding": "utf-8",
    },
    {
        "name": "T1",
        "label": "b0-fallback",
        "raw_files": [
            "research/remote_runs/2026-03-30_pilot_t1_qwen25_7b_instruct_vote_l256appendix/remote_pilot_t1_qwen25_7b_instruct_vote_off128_l256appendix.jsonl",
        ],
        "encoding": "utf-8",
    },
    {
        "name": "T2",
        "label": "b0-fallback",
        "raw_files": [
            "research/remote_runs/2026-03-30_pilot_t2_qwen25_7b_instruct_vote_l256appendix/remote_pilot_t2_qwen25_7b_instruct_vote_off128_l256appendix.jsonl",
        ],
        "encoding": "utf-8",
    },
    {
        "name": "T5",
        "label": "b0-fallback",
        "raw_files": [
            "research/remote_runs/2026-03-25_pilot_t5_qwen25_7b_instruct_vote_l128/remote_pilot_t5_qwen25_7b_instruct_vote_l128.jsonl",
        ],
        "encoding": "utf-8",
    },
]

DIVERGENCE_THRESHOLD = 0.5  # above this → "high divergence"


def _load_rows(raw_files: list[str], encoding: str) -> list[dict]:
    rows = []
    for path in raw_files:
        p = Path(path)
        if not p.exists():
            continue
        with p.open(encoding=encoding, errors="replace") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    return rows


def _analyze_env(rows: list[dict]) -> dict:
    by_id: dict[str, dict[str, dict]] = {}
    for r in rows:
        eid = r.get("example_id", "")
        bud = r.get("budget", "")
        if eid not in by_id:
            by_id[eid] = {}
        by_id[eid][bud] = r

    b0_correct_count = 0
    b1_correct_count = 0
    b0_b1_disagree = 0
    total_paired = 0

    for eid, bmap in by_id.items():
        if "b0" not in bmap or "b1" not in bmap:
            continue
        total_paired += 1
        r0 = bmap["b0"]
        r1 = bmap["b1"]

        b0_correct_count += int(bool(r0.get("correct", 0)))
        b1_correct_count += int(bool(r1.get("correct", 0)))

        pp0 = str(r0.get("parsed_prediction") or "").strip().lower()
        pp1 = str(r1.get("parsed_prediction") or "").strip().lower()
        b0_b1_disagree += 0 if pp0 == pp1 else 1

    if total_paired == 0:
        return {}

    b0_acc = b0_correct_count / total_paired
    b1_acc = b1_correct_count / total_paired
    diverge_rate = b0_b1_disagree / total_paired

    return {
        "n": total_paired,
        "b0_accuracy": round(b0_acc, 4),
        "b1_accuracy": round(b1_acc, 4),
        "b1_minus_b0_accuracy": round(b1_acc - b0_acc, 4),
        "b0_b1_divergence_rate": round(diverge_rate, 4),
    }


def _classify(env_stats: dict, label: str) -> str:
    """Return the 2x2 quadrant label."""
    high_div = env_stats["b0_b1_divergence_rate"] >= DIVERGENCE_THRESHOLD
    is_b1_capture = label == "b1-capture"
    if is_b1_capture and high_div:
        return "A: b1-capture + high-divergence (proxy works)"
    if not is_b1_capture and not high_div:
        return "B: b0-fallback + low-divergence (proxy works)"
    if not is_b1_capture and high_div:
        return "C: b0-fallback + high-divergence (proxy FAILS)"
    return "D: b1-capture + low-divergence (proxy FAILS)"


def _proxy_prediction(env_stats: dict) -> str:
    """What the divergence proxy would predict."""
    return "b1-capture" if env_stats["b0_b1_divergence_rate"] >= DIVERGENCE_THRESHOLD else "b0-fallback"


def main() -> None:
    parser = argparse.ArgumentParser(description="Proxy reliability taxonomy analysis")
    parser.add_argument("--output", type=Path, default=None, help="Output directory")
    args = parser.parse_args()

    output_dir = Path(args.output) if args.output else Path("research/local_validation/proxy_reliability_2026-04-20")
    output_dir.mkdir(parents=True, exist_ok=True)

    results = []
    for cfg in RAW_ENV_CONFIGS:
        rows = _load_rows(cfg["raw_files"], cfg["encoding"])
        stats = _analyze_env(rows)
        if not stats:
            continue
        quadrant = _classify(stats, cfg["label"])
        proxy_pred = _proxy_prediction(stats)
        proxy_correct = proxy_pred == cfg["label"]
        stats.update({
            "environment": cfg["name"],
            "oracle_label": cfg["label"],
            "divergence_proxy_prediction": proxy_pred,
            "divergence_proxy_correct": proxy_correct,
            "quadrant": quadrant,
        })
        results.append(stats)

    # Save JSON
    out_json = output_dir / "proxy_reliability_taxonomy.json"
    out_json.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Build Markdown report
    lines = [
        "# Proxy Reliability Taxonomy: Cross-Budget Divergence Analysis",
        "",
        "## Overview",
        "",
        "Environments are placed in a 2×2 matrix based on:",
        "- **Row**: oracle type (b1-capture vs b0-fallback)",
        "- **Col**: b0-b1 divergence rate (high ≥ 0.50 vs low < 0.50)",
        "",
        "The cross-budget divergence proxy WORKS in quadrants A and B, FAILS in C and D.",
        "",
        "## Per-Environment Results",
        "",
        "| Env | Oracle | b0 acc | b1 acc | b1-b0 Δacc | Diverge rate | Proxy pred | Proxy OK? | Quadrant |",
        "| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |",
    ]
    for r in results:
        ok = "YES" if r["divergence_proxy_correct"] else "NO"
        lines.append(
            f"| {r['environment']} | {r['oracle_label']} | {r['b0_accuracy']:.3f} | {r['b1_accuracy']:.3f} | "
            f"{r['b1_minus_b0_accuracy']:+.3f} | {r['b0_b1_divergence_rate']:.3f} | "
            f"{r['divergence_proxy_prediction']} | **{ok}** | {r['quadrant'][:2]} |"
        )

    lines.extend([
        "",
        "## Quadrant Definitions",
        "",
        "| Quadrant | Oracle | Divergence | Proxy result | Explanation |",
        "| --- | --- | --- | --- | --- |",
        "| A | b1-capture | high | **Works** | b0 fails (wrong answers), b1 succeeds → they produce different answers |",
        "| B | b0-fallback | low | **Works** | both b0 and b1 can answer the task → they produce the same answer |",
        "| C | b0-fallback | high | **Fails** | both b0 and b1 struggle, each producing different wrong answers |",
        "| D | b1-capture | low | **Fails** | rare: b0 and b1 agree despite b1 being genuinely better overall |",
        "",
        "## Why Proxy Fails: Theoretical Explanation",
        "",
        "The fundamental limitation of cross-budget divergence as a label-free proxy:",
        "",
        "```",
        "High b0-b1 divergence has TWO causes:",
        "  (a) b0 is wrong, b1 is right       → TRUE b1-capture signal",
        "  (b) b0 and b1 are BOTH wrong        → FALSE positive",
        "",
        "Without answer quality labels, we cannot distinguish (a) from (b).",
        "```",
        "",
        "**Evidence from this analysis:**",
    ])

    for r in results:
        if r["quadrant"].startswith("C"):
            b0a = r["b0_accuracy"]
            b1a = r["b1_accuracy"]
            div = r["b0_b1_divergence_rate"]
            lines.append(
                f"- {r['environment']} is quadrant C: divergence={div:.3f}, "
                f"but b0_acc={b0a:.3f} and b1_acc={b1a:.3f} → both budgets struggling"
            )

    lines.extend([
        "",
        "## Sufficient Condition for Proxy Reliability",
        "",
        "The divergence proxy is reliable when the following condition holds:",
        "",
        "```",
        "Condition (Proxy Reliability):",
        "  IF the parser can reliably extract the final answer at ALL budget levels",
        "  AND b0-b1 divergence is predominantly caused by b0 parser / capability failures",
        "  THEN cross-budget divergence rate ≈ P(b0 fails | example)",
        "       which correlates with b1-capture environments.",
        "```",
        "",
        "In practice, this condition is violated when:",
        "1. The parser captures full reasoning chains instead of final answers (structured CoT tasks)",
        "2. Both b0 and b1 struggle with the task (hard math, complex reasoning)",
        "",
    ])

    out_md = output_dir / "proxy_reliability_taxonomy.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Proxy reliability analysis saved to {output_dir}/")
    print()
    print("Quick summary:")
    for r in results:
        ok = "OK" if r["divergence_proxy_correct"] else "FAIL"
        print(f"  {r['environment']:5s} | {r['oracle_label']:12s} | div={r['b0_b1_divergence_rate']:.3f} | {ok} | {r['quadrant'][:2]}")


if __name__ == "__main__":
    main()
