from __future__ import annotations

from eco_thinker.tasks import (
    DEFAULT_ENVIRONMENTS,
    PILOT_ENVIRONMENTS,
    get_stack_status,
    iter_custom_task_files,
    read_task_config,
    verify_custom_tasks,
)


def main() -> int:
    """Inspect registered pilot environments and custom task YAMLs."""

    print("Registered pilot environments")
    for name in PILOT_ENVIRONMENTS:
        spec = DEFAULT_ENVIRONMENTS[name]
        print(
            f"- {name}: task={spec.task_name}, model={spec.model}, "
            f"prompt={spec.prompt_template}, domain={spec.domain}"
        )

    print()
    print("Custom lm-eval task YAMLs")
    for path in iter_custom_task_files():
        config = read_task_config(path)
        print(f"- {config['task']}: {path.name}")

    print()
    stack = get_stack_status()
    if not stack["lm_eval_installed"]:
        print(
            "lm_eval is not installed in the active environment; "
            "skipping task-manager validation."
        )
        return 0

    validation = verify_custom_tasks()
    print("Task-manager validation")
    print(f"- ok: {validation['ok']}")
    if validation.get("missing"):
        print(f"- missing: {validation['missing']}")
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
