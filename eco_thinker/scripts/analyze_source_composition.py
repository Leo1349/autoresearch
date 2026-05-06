from __future__ import annotations

import argparse
import glob
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Compare source-composition protocols from source_target_summary.json files "
            "and quantify how source composition changes best unified policy behavior."
        )
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="source_target_summary.json files, directories, or glob patterns.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Directory for markdown and JSON outputs.",
    )
    return parser.parse_args()


def _expand_inputs(raw_inputs: list[str]) -> list[Path]:
    results: list[Path] = []
    seen: set[Path] = set()
    for raw in raw_inputs:
        matches = glob.glob(raw, recursive=True) if any(ch in raw for ch in "*?[]") else [raw]
        for match in matches:
            path = Path(match)
            if path.is_dir():
                candidates = sorted(path.rglob("source_target_summary.json"))
            elif path.exists():
                candidates = [path]
            else:
                candidates = []
            for candidate in candidates:
                resolved = candidate.resolve()
                if resolved not in seen:
                    seen.add(resolved)
                    results.append(resolved)
    return results


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _policy_sort_key(item: tuple[str, dict[str, Any]]) -> tuple[float, float, float, str]:
    policy, metrics = item
    return (
        -float(metrics.get("mean_utility", 0.0)),
        float(metrics.get("mean_regret", 0.0)),
        float(metrics.get("mean_cost", 0.0)),
        policy,
    )


def _best_policy(metrics_by_policy: dict[str, dict[str, Any]]) -> tuple[str, dict[str, Any]]:
    return sorted(metrics_by_policy.items(), key=_policy_sort_key)[0]


def _signature(values: list[str]) -> str:
    return "+".join(values)


def _source_label(source_envs: list[str]) -> str:
    if source_envs == ["S1"]:
        return "S1-only"
    if source_envs == ["S2"]:
        return "S2-only"
    if source_envs == ["S1", "S2"]:
        return "S1+S2"
    return _signature(source_envs)


def main() -> int:
    args = _parse_args()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    settings: list[dict[str, Any]] = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for path in _expand_inputs(args.inputs):
        payload = _load_json(path)
        source_envs = list(payload.get("source_environments") or [])
        target_envs = list(payload.get("target_environments") or [])
        overall = payload.get("overall") or {}
        if not source_envs or not target_envs or not overall:
            continue

        best_policy, best_metrics = _best_policy(overall)
        fixed_only = {
            policy: metrics
            for policy, metrics in overall.items()
            if policy in {"always_b0", "always_b1", "always_b2"}
        }
        best_fixed_policy, best_fixed_metrics = _best_policy(fixed_only)

        per_environment = payload.get("per_environment") or {}
        per_target_best: dict[str, dict[str, Any]] = {}
        for environment, policy_metrics in per_environment.items():
            env_best_policy, env_best_metrics = _best_policy(policy_metrics)
            current_policy_metrics = policy_metrics.get(best_policy, {})
            per_target_best[environment] = {
                "oracle_policy": env_best_policy,
                "oracle_utility": float(env_best_metrics.get("mean_utility", 0.0)),
                "oracle_regret": float(env_best_metrics.get("mean_regret", 0.0)),
                "selected_policy": best_policy,
                "selected_utility": float(current_policy_metrics.get("mean_utility", 0.0)),
                "selected_regret": float(current_policy_metrics.get("mean_regret", 0.0)),
            }

        record = {
            "setting_name": path.parent.name,
            "summary_path": str(path),
            "source_environments": source_envs,
            "source_label": _source_label(source_envs),
            "target_environments": target_envs,
            "target_signature": _signature(target_envs),
            "best_unified_policy": best_policy,
            "best_unified_metrics": {
                "mean_utility": float(best_metrics.get("mean_utility", 0.0)),
                "mean_regret": float(best_metrics.get("mean_regret", 0.0)),
                "mean_accuracy": float(best_metrics.get("mean_accuracy", 0.0)),
                "mean_cost": float(best_metrics.get("mean_cost", 0.0)),
                "oracle_match_rate": float(best_metrics.get("oracle_match_rate", 0.0)),
                "fallback_rate": float(best_metrics.get("fallback_rate", 0.0)),
            },
            "best_fixed_policy": best_fixed_policy,
            "best_fixed_metrics": {
                "mean_utility": float(best_fixed_metrics.get("mean_utility", 0.0)),
                "mean_regret": float(best_fixed_metrics.get("mean_regret", 0.0)),
            },
            "gain_vs_best_fixed": float(best_metrics.get("mean_utility", 0.0))
            - float(best_fixed_metrics.get("mean_utility", 0.0)),
            "regret_reduction_vs_best_fixed": float(best_fixed_metrics.get("mean_regret", 0.0))
            - float(best_metrics.get("mean_regret", 0.0)),
            "per_target_best": per_target_best,
        }
        settings.append(record)
        grouped[record["target_signature"]].append(record)

    settings.sort(key=lambda item: (item["target_signature"], item["source_label"], item["setting_name"]))

    grouped_output: dict[str, Any] = {}
    for target_signature, group in grouped.items():
        group.sort(key=lambda item: (item["source_label"], item["setting_name"]))
        reference = next((item for item in group if item["source_label"] == "S2-only"), None)
        for item in group:
            if reference is not None:
                item["delta_vs_s2only"] = {
                    "utility": item["best_unified_metrics"]["mean_utility"]
                    - reference["best_unified_metrics"]["mean_utility"],
                    "regret": item["best_unified_metrics"]["mean_regret"]
                    - reference["best_unified_metrics"]["mean_regret"],
                }
            else:
                item["delta_vs_s2only"] = None
        grouped_output[target_signature] = group

    payload = {
        "settings": settings,
        "grouped_by_target_signature": grouped_output,
    }
    (output_dir / "source_composition_summary.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Source Composition Report",
        "",
        "## Overall Settings",
        "",
        "| Targets | Source | Best Unified Policy | Utility | Regret | Best Fixed | Gain vs Fixed | Regret Reduction vs Fixed |",
        "| --- | --- | --- | ---: | ---: | --- | ---: | ---: |",
    ]
    for item in settings:
        metrics = item["best_unified_metrics"]
        lines.append(
            f"| {item['target_signature']} | {item['source_label']} | {item['best_unified_policy']} | "
            f"{metrics['mean_utility']:.3f} | {metrics['mean_regret']:.3f} | {item['best_fixed_policy']} | "
            f"{item['gain_vs_best_fixed']:.3f} | {item['regret_reduction_vs_best_fixed']:.3f} |"
        )

    for target_signature, group in grouped_output.items():
        lines.extend(
            [
                "",
                f"## Target Set: `{target_signature}`",
                "",
                "| Source | Best Unified Policy | Utility | Regret | Delta vs S2-only Utility | Delta vs S2-only Regret |",
                "| --- | --- | ---: | ---: | ---: | ---: |",
            ]
        )
        for item in group:
            delta = item["delta_vs_s2only"] or {"utility": 0.0, "regret": 0.0}
            metrics = item["best_unified_metrics"]
            lines.append(
                f"| {item['source_label']} | {item['best_unified_policy']} | "
                f"{metrics['mean_utility']:.3f} | {metrics['mean_regret']:.3f} | "
                f"{delta['utility']:.3f} | {delta['regret']:.3f} |"
            )
        target_names = group[0]["target_environments"]
        lines.extend(
            [
                "",
                "| Target | Source | Selected Policy | Selected Utility | Oracle Policy | Oracle Utility | Utility Gap to Env Oracle |",
                "| --- | --- | --- | ---: | --- | ---: | ---: |",
            ]
        )
        for target_name in target_names:
            for item in group:
                per_target = item["per_target_best"].get(target_name)
                if per_target is None:
                    continue
                lines.append(
                    f"| {target_name} | {item['source_label']} | {per_target['selected_policy']} | "
                    f"{per_target['selected_utility']:.3f} | {per_target['oracle_policy']} | "
                    f"{per_target['oracle_utility']:.3f} | "
                    f"{(per_target['oracle_utility'] - per_target['selected_utility']):.3f} |"
                )

    (output_dir / "source_composition_report.md").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("source composition analysis complete")
    print(f"- output_dir: {output_dir}")
    for item in settings:
        metrics = item["best_unified_metrics"]
        print(
            f"- {item['target_signature']} / {item['source_label']}: "
            f"{item['best_unified_policy']} util={metrics['mean_utility']:.3f} "
            f"regret={metrics['mean_regret']:.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
