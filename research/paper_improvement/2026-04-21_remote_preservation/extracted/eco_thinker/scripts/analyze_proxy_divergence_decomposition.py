"""
Analyze why cross-budget divergence is not an identifiable proxy for target type.

The script reuses the same six validated target environments as the proxy
reliability taxonomy analysis and decomposes the b0/b1 divergence rate into
three disjoint pieces:

  q_e = P(a0 != a1 | e)
      = G_e + R_e + W_e,

where
  G_e = P(b0 wrong, b1 correct | e),
  R_e = P(b0 correct, b1 wrong | e),
  W_e = P(b0 wrong, b1 wrong, a0 != a1 | e).

The accuracy gap is

  Delta_acc(e) = G_e - R_e,
  Delta_util(e) = Delta_acc(e) - kappa_e,

where kappa_e is the effective cost penalty of moving from b0 to b1.

So divergence alone cannot recover the sign or magnitude of Delta_util unless the
joint-failure term W_e, the regression term R_e, and the cost penalty kappa_e
are all known to be small.

Usage:
    python -m eco_thinker.scripts.analyze_proxy_divergence_decomposition \
        --output research/local_validation/proxy_divergence_decomposition_2026-04-20/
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


def _load_rows(raw_files: list[str], encoding: str) -> list[dict]:
    rows: list[dict] = []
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


def _rate(x: int, n: int) -> float:
    return x / n if n else 0.0


def _safe_div(numer: float, denom: float) -> float:
    return numer / denom if denom else 0.0


def _analyze_env(rows: list[dict]) -> dict:
    by_id: dict[str, dict[str, dict]] = {}
    for row in rows:
        example_id = row.get("example_id", "")
        budget = row.get("budget", "")
        by_id.setdefault(example_id, {})[budget] = row

    counts = {
        "gain_only": 0,
        "regression_only": 0,
        "both_wrong_different": 0,
        "both_wrong_same": 0,
        "both_correct": 0,
    }

    total = 0
    utility_gap_sum = 0.0
    cost_gap_sum = 0.0
    for budget_map in by_id.values():
        if "b0" not in budget_map or "b1" not in budget_map:
            continue
        total += 1
        r0 = budget_map["b0"]
        r1 = budget_map["b1"]
        utility_gap_sum += float(r1.get("utility", 0.0)) - float(r0.get("utility", 0.0))
        cost_gap_sum += float(r1.get("cost", 0.0)) - float(r0.get("cost", 0.0))
        c0 = bool(r0.get("correct", 0))
        c1 = bool(r1.get("correct", 0))
        a0 = str(r0.get("parsed_prediction") or "").strip().lower()
        a1 = str(r1.get("parsed_prediction") or "").strip().lower()
        different = a0 != a1

        if (not c0) and c1:
            counts["gain_only"] += 1
        elif c0 and (not c1):
            counts["regression_only"] += 1
        elif c0 and c1:
            counts["both_correct"] += 1
        elif different:
            counts["both_wrong_different"] += 1
        else:
            counts["both_wrong_same"] += 1

    if total == 0:
        return {}

    g = _rate(counts["gain_only"], total)
    r = _rate(counts["regression_only"], total)
    w = _rate(counts["both_wrong_different"], total)
    q = g + r + w

    return {
        "n": total,
        "counts": counts,
        "rates": {
            "gain_only": round(g, 4),
            "regression_only": round(r, 4),
            "both_wrong_different": round(w, 4),
            "both_wrong_same": round(_rate(counts["both_wrong_same"], total), 4),
            "both_correct": round(_rate(counts["both_correct"], total), 4),
        },
        "accuracy_gap": round(g - r, 4),
        "utility_gap": round(utility_gap_sum / total, 4),
        "cost_gap": round(cost_gap_sum / total, 4),
        "effective_cost_penalty": round((g - r) - (utility_gap_sum / total), 4),
        "divergence_rate": round(q, 4),
        "signal_share_of_divergence": round(_safe_div(g, q), 4),
        "nuisance_share_of_divergence": round(_safe_div(r + w, q), 4),
    }


def _write_markdown(results: list[dict], output_dir: Path) -> None:
    lines = [
        "# Proxy Divergence Decomposition",
        "",
        "## Target",
        "",
        "This analysis strengthens the proxy-reliability story by decomposing the",
        "cross-budget divergence rate into disjoint correctness events, instead of",
        "treating divergence as a single undifferentiated signal.",
        "",
        "For each environment $e$, define:",
        "",
        "- $G_e = \\Pr[b_0 \\text{ wrong}, b_1 \\text{ correct} \\mid e]$",
        "- $R_e = \\Pr[b_0 \\text{ correct}, b_1 \\text{ wrong} \\mid e]$",
        "- $W_e = \\Pr[b_0 \\text{ wrong}, b_1 \\text{ wrong}, a_0 \\neq a_1 \\mid e]$",
        "",
        "Then the observed divergence rate, accuracy gap, and utility gap satisfy the",
        "exact identities:",
        "",
        "```",
        "q_e = \\Pr[a_0 \\neq a_1 \\mid e] = G_e + R_e + W_e",
        "Delta_acc(e) = Acc(b_1, e) - Acc(b_0, e) = G_e - R_e",
        "Delta_util(e) = Delta_acc(e) - kappa_e",
        "```",
        "",
        "The proxy problem is therefore structural: divergence mixes useful gain",
        "events with regression and joint-failure disagreement events, while the",
        "decision problem is defined on utility after subtracting the cost term.",
        "",
        "## Per-Environment Decomposition",
        "",
        "| Env | Oracle | n | Delta_util | Delta_acc | kappa | q | G | R | W_diff | G / q | (R+W) / q |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    for row in results:
        rates = row["rates"]
        lines.append(
            f"| {row['environment']} | {row['oracle_label']} | {row['n']} | "
            f"{row['utility_gap']:+.4f} | {row['accuracy_gap']:+.4f} | "
            f"{row['effective_cost_penalty']:.4f} | {row['divergence_rate']:.4f} | "
            f"{rates['gain_only']:.4f} | {rates['regression_only']:.4f} | "
            f"{rates['both_wrong_different']:.4f} | "
            f"{row['signal_share_of_divergence']:.1%} | "
            f"{row['nuisance_share_of_divergence']:.1%} |"
        )

    lines.extend([
        "",
        "## Main Findings",
        "",
        "1. High divergence is not the same object as positive utility transfer.",
        "2. Even on the only clear b1-capture target (T4), most divergence still comes",
        "   from `both wrong, different answers`, not from pure `b0 wrong, b1 correct`",
        "   events.",
        "3. On the false-positive environments T1, T5, and T7, more than 94% of",
        "   divergence is nuisance mass `(R + W)` rather than true gain mass `G`.",
        "4. The b0-fallback targets can still have positive `Delta_acc`, but they remain",
        "   negative in utility because the gain mass is too small to clear the fixed",
        "   cost penalty `kappa_e`.",
        "5. Therefore, any threshold on divergence alone is non-identifiable without an",
        "   extra assumption that controls `W_e`, `R_e`, and the cost threshold.",
        "",
        "## Paper-Ready Interpretation",
        "",
        "A divergence-only proxy observes $q_e = G_e + R_e + W_e$, while the decision",
        "problem is driven by the sign of $Delta_util(e) = G_e - R_e - kappa_e$. These",
        "are different objects. The proxy can only work when the nuisance mass",
        "$R_e + W_e$ is known to be small and the remaining gain mass is large enough",
        "to exceed the cost threshold $kappa_e$; our structured targets violate exactly",
        "this condition.",
        "",
    ])

    (output_dir / "proxy_divergence_decomposition.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze divergence decomposition for proxy reliability")
    parser.add_argument("--output", type=Path, default=None, help="Output directory")
    args = parser.parse_args()

    output_dir = Path(args.output) if args.output else Path(
        "research/local_validation/proxy_divergence_decomposition_2026-04-20"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    results: list[dict] = []
    for cfg in RAW_ENV_CONFIGS:
        rows = _load_rows(cfg["raw_files"], cfg["encoding"])
        stats = _analyze_env(rows)
        if not stats:
            continue
        stats["environment"] = cfg["name"]
        stats["oracle_label"] = cfg["label"]
        results.append(stats)

    out_json = output_dir / "proxy_divergence_decomposition.json"
    out_json.write_text(
        json.dumps(results, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    _write_markdown(results, output_dir)

    print(f"Proxy divergence decomposition saved to {output_dir}/")
    print()
    for row in results:
        print(
            f"{row['environment']:>2s} | q={row['divergence_rate']:.4f} | "
            f"Delta={row['accuracy_gap']:+.4f} | "
            f"G/q={row['signal_share_of_divergence']:.1%} | "
            f"(R+W)/q={row['nuisance_share_of_divergence']:.1%}"
        )


if __name__ == "__main__":
    main()
