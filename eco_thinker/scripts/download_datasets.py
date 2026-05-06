from __future__ import annotations

import warnings

from eco_thinker.scripts.prepare_datasets import main


warnings.warn(
    "eco_thinker.scripts.download_datasets is deprecated; use "
    "eco_thinker.scripts.prepare_datasets instead.",
    DeprecationWarning,
    stacklevel=2,
)


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
