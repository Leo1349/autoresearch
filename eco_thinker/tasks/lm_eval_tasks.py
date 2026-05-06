from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[2]
THIRD_PARTY_LM_EVAL_DIR = PROJECT_ROOT / "third_party" / "lm-eval"
CUSTOM_TASK_DIR = PROJECT_ROOT / "eco_thinker" / "lm_eval_tasks"


def iter_custom_task_files() -> tuple[Path, ...]:
    """Return custom task YAML files in a stable order."""

    return tuple(sorted(CUSTOM_TASK_DIR.glob("*.yaml")))


def read_task_config(path: Path) -> dict[str, Any]:
    """Read one custom task YAML into a dictionary."""

    return yaml.safe_load(path.read_text(encoding="utf-8"))


def get_stack_status() -> dict[str, bool]:
    """Report whether required source checkouts and packages are present."""

    cuda_available = False
    if importlib.util.find_spec("torch") is not None:
        import torch

        cuda_available = bool(torch.cuda.is_available())

    return {
        "custom_task_dir_present": CUSTOM_TASK_DIR.exists(),
        "third_party_lm_eval_checkout_present": THIRD_PARTY_LM_EVAL_DIR.exists(),
        "lm_eval_installed": importlib.util.find_spec("lm_eval") is not None,
        "transformers_installed": importlib.util.find_spec("transformers") is not None,
        "datasets_installed": importlib.util.find_spec("datasets") is not None,
        "torch_installed": importlib.util.find_spec("torch") is not None,
        "cuda_available": cuda_available,
    }


def build_task_manager() -> Any:
    """Load lm-eval with our custom task directory attached."""

    try:
        from lm_eval.tasks import TaskManager
    except Exception as exc:  # pragma: no cover - depends on optional stack
        raise RuntimeError(
            "lm_eval is not importable in the active Python environment. "
            "Install editable lm-eval from third_party/lm-eval and make sure "
            "transformers, datasets, and torch are available."
        ) from exc
    return TaskManager(include_path=str(CUSTOM_TASK_DIR))


def verify_custom_tasks() -> dict[str, Any]:
    """Check whether the custom task YAMLs are loadable by lm-eval."""

    task_names = [read_task_config(path)["task"] for path in iter_custom_task_files()]
    try:
        task_manager = build_task_manager()
    except RuntimeError as exc:
        return {
            "ok": False,
            "tasks": task_names,
            "reason": str(exc),
        }

    missing = [name for name in task_names if name not in task_manager.all_tasks]
    return {
        "ok": not missing,
        "tasks": task_names,
        "missing": missing,
    }
