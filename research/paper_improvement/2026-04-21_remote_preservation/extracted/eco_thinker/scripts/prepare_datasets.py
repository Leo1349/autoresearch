from __future__ import annotations

import argparse
import json
import shutil
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml


DEFAULT_DATASETS = ("gsm8k", "bbh", "math500", "strategyqa", "commonsenseqa")
DEFAULT_BBH_SUBSETS = (
    "boolean_expressions",
    "object_counting",
    "logical_deduction_three_objects",
    "web_of_lies",
    "dyck_languages",
    "word_sorting",
)
DEFAULT_GSM8K_DATASET = {"path": "openai/gsm8k", "name": "main"}
DEFAULT_BBH_DATASET = {"path": "SaylorTwift/bbh"}
DEFAULT_MATH500_DATASET = {"path": "HuggingFaceH4/MATH-500", "name": "default"}
DEFAULT_STRATEGYQA_DATASET = {"path": "tasksource/strategy-qa", "name": None}
DEFAULT_COMMONSENSEQA_DATASET = {"path": "tau/commonsense_qa", "name": None}


@dataclass(frozen=True)
class PreparedSplit:
    name: str
    rows: int
    path: str


@dataclass(frozen=True)
class PreparedDataset:
    key: str
    hf_path: str
    hf_name: str | None
    source_splits: list[PreparedSplit]
    save_path: str
    metadata: dict[str, Any]


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download and cache planned datasets for pilot/remote GPU experiments."
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("eco_thinker") / "configs" / "dataset_prep.yaml",
        help="Optional YAML config file with default dataset settings.",
    )
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=None,
        help="Root directory for local Hugging Face cache and saved datasets.",
    )
    parser.add_argument(
        "--manifest-path",
        type=Path,
        default=None,
        help="Path to write the manifest JSON. Defaults to <cache-dir>/manifest.json.",
    )
    parser.add_argument(
        "--datasets",
        nargs="*",
        choices=sorted(DEFAULT_DATASETS),
        default=None,
        help="Datasets to prepare. Defaults to the config file or gsm8k bbh math500.",
    )
    parser.add_argument(
        "--bbh-subsets",
        nargs="*",
        default=None,
        help="BBH subset names to download and cache.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-download and overwrite existing prepared dataset directories.",
    )
    return parser.parse_args()


def _load_config(path: Path | None) -> dict[str, Any]:
    if not path or not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _ensure_dataset_tools() -> tuple[Any, Any]:
    try:
        from datasets import Dataset, DatasetDict, load_dataset
    except ImportError as exc:  # pragma: no cover - depends on environment
        raise RuntimeError(
            "datasets is required for preparation. Install it in the active environment."
        ) from exc
    return load_dataset, (Dataset, DatasetDict)


def _split_stats(dataset_obj: Any, save_path: Path) -> list[PreparedSplit]:
    if hasattr(dataset_obj, "keys"):
        return [
            PreparedSplit(name=str(split), rows=len(dataset_obj[split]), path=str(save_path / str(split)))
            for split in dataset_obj.keys()
        ]
    return [PreparedSplit(name="data", rows=len(dataset_obj), path=str(save_path))]


def _save_dataset(dataset_obj: Any, save_path: Path, force: bool) -> None:
    if save_path.exists():
        if not force:
            return
        if save_path.is_dir():
            shutil.rmtree(save_path)
        else:
            save_path.unlink()
    save_path.parent.mkdir(parents=True, exist_ok=True)
    dataset_obj.save_to_disk(str(save_path))


def _prepare_one(
    *,
    key: str,
    hf_path: str,
    hf_name: str | None,
    cache_dir: Path,
    force: bool,
    load_dataset_fn: Any,
    extra_kwargs: dict[str, Any] | None = None,
) -> PreparedDataset:
    kwargs = {"cache_dir": str(cache_dir / "hf_cache")}
    if extra_kwargs:
        kwargs.update(extra_kwargs)

    if hf_name is None:
        dataset_obj = load_dataset_fn(hf_path, **kwargs)
    else:
        dataset_obj = load_dataset_fn(hf_path, hf_name, **kwargs)

    save_path = cache_dir / "prepared" / key
    _save_dataset(dataset_obj, save_path, force=force)
    split_stats = _split_stats(dataset_obj, save_path)
    return PreparedDataset(
        key=key,
        hf_path=hf_path,
        hf_name=hf_name,
        source_splits=split_stats,
        save_path=str(save_path),
        metadata={
            "num_splits": len(split_stats),
            "total_rows": sum(split.rows for split in split_stats),
        },
    )


def _resolve_selection(args: argparse.Namespace, config: dict[str, Any]) -> tuple[list[str], list[str]]:
    datasets = list(args.datasets or config.get("datasets") or DEFAULT_DATASETS)
    bbh_subsets = list(args.bbh_subsets or config.get("bbh_subsets") or DEFAULT_BBH_SUBSETS)
    return datasets, bbh_subsets


def main() -> int:
    args = _parse_args()
    config = _load_config(args.config)
    datasets_to_prepare, bbh_subsets = _resolve_selection(args, config)
    cache_dir = args.cache_dir or Path(config.get("cache_dir") or Path("data") / "dataset_cache")
    if args.manifest_path is not None:
        manifest_path = args.manifest_path
    elif args.cache_dir is not None:
        manifest_path = cache_dir / "manifest.json"
    else:
        manifest_path = Path(config.get("manifest_path") or (cache_dir / "manifest.json"))
    timestamp = datetime.now(timezone.utc).isoformat()

    load_dataset_fn, _ = _ensure_dataset_tools()
    cache_dir.mkdir(parents=True, exist_ok=True)

    prepared: list[PreparedDataset] = []
    if "gsm8k" in datasets_to_prepare:
        prepared.append(
            _prepare_one(
                key="gsm8k",
                hf_path=DEFAULT_GSM8K_DATASET["path"],
                hf_name=DEFAULT_GSM8K_DATASET["name"],
                cache_dir=cache_dir,
                force=args.force,
                load_dataset_fn=load_dataset_fn,
            )
        )
    if "bbh" in datasets_to_prepare:
        for subset in bbh_subsets:
            prepared.append(
                _prepare_one(
                    key=f"bbh/{subset}",
                    hf_path=DEFAULT_BBH_DATASET["path"],
                    hf_name=subset,
                    cache_dir=cache_dir,
                    force=args.force,
                    load_dataset_fn=load_dataset_fn,
                )
            )
    if "math500" in datasets_to_prepare:
        prepared.append(
            _prepare_one(
                key="math500",
                hf_path=DEFAULT_MATH500_DATASET["path"],
                hf_name=DEFAULT_MATH500_DATASET["name"],
                cache_dir=cache_dir,
                force=args.force,
                load_dataset_fn=load_dataset_fn,
            )
        )
    if "strategyqa" in datasets_to_prepare:
        prepared.append(
            _prepare_one(
                key="strategyqa",
                hf_path=DEFAULT_STRATEGYQA_DATASET["path"],
                hf_name=DEFAULT_STRATEGYQA_DATASET["name"],
                cache_dir=cache_dir,
                force=args.force,
                load_dataset_fn=load_dataset_fn,
            )
        )
    if "commonsenseqa" in datasets_to_prepare:
        prepared.append(
            _prepare_one(
                key="commonsenseqa",
                hf_path=DEFAULT_COMMONSENSEQA_DATASET["path"],
                hf_name=DEFAULT_COMMONSENSEQA_DATASET["name"],
                cache_dir=cache_dir,
                force=args.force,
                load_dataset_fn=load_dataset_fn,
            )
        )

    manifest = {
        "created_at": timestamp,
        "config_path": str(args.config) if args.config else "",
        "cache_dir": str(cache_dir),
        "datasets": datasets_to_prepare,
        "bbh_subsets": bbh_subsets if "bbh" in datasets_to_prepare else [],
        "entries": [asdict(entry) for entry in prepared],
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print("dataset preparation complete")
    print(f"- cache_dir: {cache_dir}")
    print(f"- manifest: {manifest_path}")
    print(f"- prepared_entries: {len(prepared)}")
    for entry in prepared:
        print(
            f"- {entry.key}: splits={len(entry.source_splits)}, "
            f"rows={entry.metadata['total_rows']}, path={entry.save_path}"
        )
    return 0


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
