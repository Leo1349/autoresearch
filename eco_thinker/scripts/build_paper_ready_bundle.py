from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


DEFAULT_POOL_SPECS = (
    "pool2=always_b0,always_b1",
    "pool3=always_b0,always_b1,delta_threshold_b0_b1",
    "smallpool=always_b0,always_b1,delta_threshold_b0_b1,delta_support_guard_b0_b1,source_composition_two_stage_b0_b1",
)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Run the standard paper-ready analysis bundle on one "
            "source_target_predictions.jsonl file."
        )
    )
    parser.add_argument("input", type=Path, help="Path to source_target_predictions.jsonl")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--calibration-sizes",
        default="4,8,16,32",
        help="Comma-separated calibration sizes for target calibration sweeps.",
    )
    parser.add_argument(
        "--seeds",
        default="0,1,2,3,4,5,6,7,8,9",
        help="Comma-separated seeds for target calibration sweeps.",
    )
    parser.add_argument(
        "--pool-spec",
        action="append",
        default=[],
        help=(
            "Named calibration pool in the form name=policy_a,policy_b. "
            "Can be repeated. Defaults to pool2/pool3/smallpool."
        ),
    )
    parser.add_argument(
        "--selection-pool",
        default="pool2",
        help="Which named pool should receive selection-behavior analysis.",
    )
    parser.add_argument(
        "--title-prefix",
        default="Paper-Ready Bundle",
        help="Prefix used in generated report titles.",
    )
    return parser.parse_args()


def _parse_pool_specs(raw_specs: list[str]) -> dict[str, str]:
    specs = raw_specs or list(DEFAULT_POOL_SPECS)
    results: dict[str, str] = {}
    for raw in specs:
        if "=" not in raw:
            raise ValueError(f"Invalid pool spec: {raw!r}")
        name, policies = raw.split("=", 1)
        clean_name = name.strip()
        clean_policies = ",".join(item.strip() for item in policies.split(",") if item.strip())
        if not clean_name or not clean_policies:
            raise ValueError(f"Invalid pool spec: {raw!r}")
        results[clean_name] = clean_policies
    return results


def _run(command: list[str]) -> None:
    subprocess.run(command, check=True)


def main() -> int:
    args = _parse_args()
    input_path = args.input.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    pool_specs = _parse_pool_specs(args.pool_spec)
    if args.selection_pool not in pool_specs:
        raise ValueError(f"selection pool {args.selection_pool!r} not found in pool specs")

    python = sys.executable

    mixture_dir = output_dir / "mixture_penalty"
    _run(
        [
            python,
            "-m",
            "eco_thinker.scripts.analyze_mixture_penalty",
            str(input_path),
            "--output-dir",
            str(mixture_dir),
            "--title",
            f"{args.title_prefix} Mixture Penalty Report",
        ]
    )

    for pool_name, policies in pool_specs.items():
        pool_dir = output_dir / pool_name
        _run(
            [
                python,
                "-m",
                "eco_thinker.scripts.analyze_target_calibration",
                str(input_path),
                "--output-dir",
                str(pool_dir),
                "--title",
                f"{args.title_prefix} {pool_name} Calibration Report",
                "--policies",
                policies,
                "--calibration-sizes",
                args.calibration_sizes,
                "--seeds",
                args.seeds,
            ]
        )
        if pool_name == args.selection_pool:
            _run(
                [
                    python,
                    "-m",
                    "eco_thinker.scripts.analyze_calibration_selection_behavior",
                    str(input_path),
                    "--output-dir",
                    str(pool_dir / "selection_behavior"),
                    "--title",
                    f"{args.title_prefix} {pool_name} Selection Behavior",
                    "--policies",
                    policies,
                    "--calibration-sizes",
                    args.calibration_sizes,
                    "--seeds",
                    args.seeds,
                ]
            )

    summary_lines = [
        "# Paper-Ready Bundle",
        "",
        f"- Input: `{input_path}`",
        f"- Mixture penalty: `{mixture_dir}`",
        f"- Pools: `{', '.join(sorted(pool_specs))}`",
        f"- Selection pool: `{args.selection_pool}`",
        f"- Calibration sizes: `{args.calibration_sizes}`",
        f"- Seeds: `{args.seeds}`",
        "",
    ]
    for pool_name in sorted(pool_specs):
        summary_lines.append(f"- `{pool_name}`: `{output_dir / pool_name}`")

    (output_dir / "bundle_summary.md").write_text(
        "\n".join(summary_lines) + "\n",
        encoding="utf-8",
    )

    print("paper-ready bundle complete")
    print(f"- input: {input_path}")
    print(f"- output_dir: {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
