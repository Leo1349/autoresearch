from __future__ import annotations

from eco_thinker.tasks import get_stack_status


def main() -> int:
    """Print the current experiment stack status and missing pieces."""

    status = get_stack_status()
    print("eco_thinker stack status")
    for key, value in status.items():
        print(f"- {key}: {value}")

    base_ready = all(
        status[key]
        for key in (
            "custom_task_dir_present",
            "third_party_lm_eval_checkout_present",
            "lm_eval_installed",
            "transformers_installed",
            "datasets_installed",
            "torch_installed",
        )
    )
    full_local_ready = base_ready and status["cuda_available"]

    if not base_ready:
        print()
        print("Missing pieces detected.")
        print("Required next steps:")
        print("- install a GPU-compatible torch into the active environment")
        print("- install transformers, datasets, and accelerate")
        print("- install lm-eval editable from third_party/lm-eval")
        return 1

    print()
    print("Smoke-test stack is present.")
    if not full_local_ready:
        print("Warning: local full experiments are not ready.")
        print("Reason: CUDA is unavailable in the active torch environment.")
        print("Use this machine for smoke tests, task validation, and remote job launch only.")
        return 0

    print("Local full experiments are ready at the dependency level.")
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
