from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Rebuild the paper-grade holdout source-target artifact from raw JSONL files "
            "and run sequential calibration with utility, log_prob, and prompt_complexity proxies."
        )
    )
    parser.add_argument(
        "--source-input",
        action="append",
        default=[],
        help="Source raw JSONL mapping in the form ENV=PATH. Repeat as needed.",
    )
    parser.add_argument(
        "--target-input",
        action="append",
        default=[],
        help="Target raw JSONL mapping in the form ENV=PATH. Repeat as needed.",
    )
    parser.add_argument(
        "--source-environments",
        default="",
        help="Optional comma-separated source environment list. Defaults to the provided source-input envs.",
    )
    parser.add_argument(
        "--target-environments",
        default="",
        help="Optional comma-separated target environment list. Defaults to the provided target-input envs.",
    )
    parser.add_argument(
        "--s2-input",
        action="append",
        default=[],
        help="Raw JSONL for S2. Repeat the flag for multiple files if needed.",
    )
    parser.add_argument(
        "--t4-input",
        action="append",
        default=[],
        help="Raw JSONL for T4. Repeat the flag for multiple files if needed.",
    )
    parser.add_argument(
        "--t6-input",
        action="append",
        default=[],
        help="Raw JSONL for T6. Repeat the flag for multiple files if needed.",
    )
    parser.add_argument(
        "--t7-input",
        action="append",
        default=[],
        help="Raw JSONL for T7. Repeat the flag for multiple files if needed.",
    )
    parser.add_argument(
        "--t8-input",
        action="append",
        default=[],
        help="Raw JSONL for T8. Repeat the flag for multiple files if needed.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Root directory for labels, router outputs, and proxy summaries.",
    )
    parser.add_argument(
        "--calibration-sizes",
        default="2,4,8,16,24,32",
        help="Comma-separated calibration sizes.",
    )
    parser.add_argument(
        "--seed-count",
        type=int,
        default=50,
        help="Number of seeds used for calibration sweeps.",
    )
    parser.add_argument(
        "--mode",
        choices=("sequential", "tiny", "sprt"),
        default="sequential",
        help="Calibration mode passed to run_structure_aware_calibration.",
    )
    parser.add_argument(
        "--min-k",
        type=int,
        default=2,
        help="Minimum calibration size for sequential mode.",
    )
    parser.add_argument(
        "--step",
        type=int,
        default=2,
        help="Step size for sequential mode.",
    )
    parser.add_argument(
        "--margin-threshold",
        type=float,
        default=0.01,
        help="Sequential stopping margin threshold.",
    )
    parser.add_argument(
        "--confidence-threshold",
        type=float,
        default=1.96,
        help="Sequential stopping confidence threshold.",
    )
    parser.add_argument(
        "--allowed-execution-modes",
        default="pilot",
        help="Execution modes kept by run_source_target_router.",
    )
    parser.add_argument(
        "--title-prefix",
        default="Log-Prob Holdout Refresh",
        help="Prefix used in generated report titles.",
    )
    return parser.parse_args()


def _run(command: list[str], *, cwd: Path) -> None:
    print("$ " + " ".join(command))
    result = subprocess.run(command, cwd=cwd, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"Command failed ({result.returncode}): {' '.join(command)}")


def _seed_list(seed_count: int) -> str:
    return ",".join(str(seed) for seed in range(seed_count))


def _env_slug(environment: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", environment.strip().lower()).strip("_")


def _parse_env_list(raw: str) -> list[str]:
    return [item.strip() for item in raw.split(",") if item.strip()]


def _parse_env_path(raw: str) -> tuple[str, str]:
    environment, sep, path = raw.partition("=")
    if not sep:
        raise ValueError(f"Expected ENV=PATH mapping, got: {raw}")
    environment = environment.strip()
    path = path.strip()
    if not environment or not path:
        raise ValueError(f"Expected non-empty ENV=PATH mapping, got: {raw}")
    return environment, path


def _collect_env_inputs(args: argparse.Namespace) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    source_inputs: dict[str, list[str]] = {}
    target_inputs: dict[str, list[str]] = {}

    def add_input(bucket: dict[str, list[str]], environment: str, paths: list[str]) -> None:
        valid_paths = [path for path in paths if path]
        if not valid_paths:
            return
        bucket.setdefault(environment, []).extend(valid_paths)

    for raw in args.source_input:
        environment, path = _parse_env_path(raw)
        add_input(source_inputs, environment, [path])
    for raw in args.target_input:
        environment, path = _parse_env_path(raw)
        add_input(target_inputs, environment, [path])

    add_input(source_inputs, "S2", args.s2_input)
    add_input(target_inputs, "T4", args.t4_input)
    add_input(target_inputs, "T6", args.t6_input)
    add_input(target_inputs, "T7", args.t7_input)
    add_input(target_inputs, "T8", args.t8_input)
    return source_inputs, target_inputs


def _resolve_environment_order(
    *,
    requested: str,
    available_inputs: dict[str, list[str]],
    role: str,
) -> list[str]:
    environments = _parse_env_list(requested) if requested else list(available_inputs.keys())
    if not environments:
        raise ValueError(f"No {role} environments were provided.")
    missing = [environment for environment in environments if environment not in available_inputs]
    if missing:
        raise ValueError(
            f"Missing raw inputs for {role} environments: {', '.join(missing)}"
        )
    return environments


def _build_labels(
    *,
    repo_root: Path,
    raw_inputs: list[str],
    output_path: Path,
) -> None:
    _run(
        [
            sys.executable,
            "-m",
            "eco_thinker.scripts.build_labels",
            *raw_inputs,
            "--output",
            str(output_path),
            "--group-keys",
            "example_id,environment,_source_file",
        ],
        cwd=repo_root,
    )


def _run_proxy_calibration(
    *,
    repo_root: Path,
    source_target_predictions: Path,
    output_dir: Path,
    proxy_name: str,
    calibration_sizes: str,
    seeds: str,
    mode: str,
    min_k: int,
    step: int,
    margin_threshold: float,
    confidence_threshold: float,
    title: str,
) -> None:
    command = [
        sys.executable,
        "-m",
        "eco_thinker.scripts.run_structure_aware_calibration",
        str(source_target_predictions),
        "--output-dir",
        str(output_dir),
        "--calibration-sizes",
        calibration_sizes,
        "--seeds",
        seeds,
        "--mode",
        mode,
        "--proxy-name",
        proxy_name,
        "--title",
        title,
    ]
    if mode == "sequential":
        command.extend(
            [
                "--min-k",
                str(min_k),
                "--step",
                str(step),
                "--margin-threshold",
                str(margin_threshold),
                "--confidence-threshold",
                str(confidence_threshold),
            ]
        )
    _run(command, cwd=repo_root)


def _load_summary(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _extract_k_metrics(summary: dict[str, Any], k: str) -> dict[str, float]:
    calibration_result = summary.get("calibration_results", {}).get(k, {})
    mean_over_seeds = calibration_result.get("mean_over_seeds", {})
    return {
        "mean_utility": float(mean_over_seeds.get("mean_utility", 0.0)),
        "mean_regret": float(mean_over_seeds.get("mean_regret", 0.0)),
        "utility_gain_vs_best_unified": float(
            calibration_result.get("utility_gain_vs_best_unified", 0.0)
        ),
        "regret_reduction_vs_best_unified": float(
            calibration_result.get("regret_reduction_vs_best_unified", 0.0)
        ),
        "utility_recovery_fraction": float(
            calibration_result.get("utility_recovery_fraction", 0.0)
        ),
        "regret_recovery_fraction": float(
            calibration_result.get("regret_recovery_fraction", 0.0)
        ),
    }


def _write_comparison(
    *,
    output_dir: Path,
    calibration_sizes: list[str],
    proxy_summaries: dict[str, dict[str, Any]],
) -> None:
    comparison: dict[str, Any] = {"proxies": {}, "best_unified_policy": None}
    for proxy_name, summary in proxy_summaries.items():
        comparison["proxies"][proxy_name] = {
            "input": summary.get("input"),
            "mode": summary.get("mode"),
            "proxy_name": summary.get("proxy_name"),
            "best_unified_policy": summary.get("best_unified_policy"),
            "target_wise_oracle_split": summary.get("target_wise_oracle_split"),
            "by_k": {
                k: _extract_k_metrics(summary, k)
                for k in calibration_sizes
                if k in summary.get("calibration_results", {})
            },
        }
        if comparison["best_unified_policy"] is None:
            comparison["best_unified_policy"] = summary.get("best_unified_policy")

    json_path = output_dir / "proxy_comparison_summary.json"
    json_path.write_text(
        json.dumps(comparison, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Holdout Proxy Comparison",
        "",
        "| Proxy | k | Mean Utility | Mean Regret | Utility Gain vs Unified | Regret Reduction vs Unified | Utility Recovery | Regret Recovery |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for proxy_name in ("utility", "log_prob", "prompt_complexity"):
        proxy_payload = comparison["proxies"].get(proxy_name, {})
        for k in calibration_sizes:
            metrics = proxy_payload.get("by_k", {}).get(k)
            if metrics is None:
                continue
            lines.append(
                f"| {proxy_name} | {k} | "
                f"{metrics['mean_utility']:.3f} | "
                f"{metrics['mean_regret']:.3f} | "
                f"{metrics['utility_gain_vs_best_unified']:.3f} | "
                f"{metrics['regret_reduction_vs_best_unified']:.3f} | "
                f"{metrics['utility_recovery_fraction']:.3f} | "
                f"{metrics['regret_recovery_fraction']:.3f} |"
            )

    markdown_path = output_dir / "proxy_comparison_report.md"
    markdown_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = _parse_args()
    repo_root = Path.cwd().resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    labels_dir = output_dir / "labels"
    labels_dir.mkdir(parents=True, exist_ok=True)

    source_inputs, target_inputs = _collect_env_inputs(args)
    source_environments = _resolve_environment_order(
        requested=args.source_environments,
        available_inputs=source_inputs,
        role="source",
    )
    target_environments = _resolve_environment_order(
        requested=args.target_environments,
        available_inputs=target_inputs,
        role="target",
    )

    label_paths: dict[str, Path] = {}
    for environment in [*source_environments, *target_environments]:
        if environment in label_paths:
            continue
        label_paths[environment] = labels_dir / f"{_env_slug(environment)}.labels.jsonl"

    for environment in source_environments:
        _build_labels(
            repo_root=repo_root,
            raw_inputs=source_inputs[environment],
            output_path=label_paths[environment],
        )
    for environment in target_environments:
        _build_labels(
            repo_root=repo_root,
            raw_inputs=target_inputs[environment],
            output_path=label_paths[environment],
        )

    router_dir = output_dir / "source_target_holdout"
    router_inputs = [str(label_paths[environment]) for environment in [*source_environments, *target_environments]]
    _run(
        [
            sys.executable,
            "-m",
            "eco_thinker.scripts.run_source_target_router",
            *router_inputs,
            "--source-environments",
            ",".join(source_environments),
            "--target-environments",
            ",".join(target_environments),
            "--allowed-execution-modes",
            args.allowed_execution_modes,
            "--output-dir",
            str(router_dir),
        ],
        cwd=repo_root,
    )

    source_target_predictions = router_dir / "source_target_predictions.jsonl"
    seeds = _seed_list(args.seed_count)
    calibration_size_list = [item.strip() for item in args.calibration_sizes.split(",") if item.strip()]
    proxy_summaries: dict[str, dict[str, Any]] = {}
    for proxy_name in ("utility", "log_prob", "prompt_complexity"):
        proxy_output_dir = output_dir / f"proxy_{proxy_name}"
        _run_proxy_calibration(
            repo_root=repo_root,
            source_target_predictions=source_target_predictions,
            output_dir=proxy_output_dir,
            proxy_name=proxy_name,
            calibration_sizes=args.calibration_sizes,
            seeds=seeds,
            mode=args.mode,
            min_k=args.min_k,
            step=args.step,
            margin_threshold=args.margin_threshold,
            confidence_threshold=args.confidence_threshold,
            title=f"{args.title_prefix} ({proxy_name})",
        )
        proxy_summaries[proxy_name] = _load_summary(
            proxy_output_dir / "structure_aware_calibration_summary.json"
        )

    _write_comparison(
        output_dir=output_dir,
        calibration_sizes=calibration_size_list,
        proxy_summaries=proxy_summaries,
    )
    print(f"wrote log-prob holdout refresh outputs to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
