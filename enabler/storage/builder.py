"""Create storage from the `storage` block of an experiment config."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from enabler.storage.jsonl import JsonlStorage


def build_storage(cfg: dict[str, Any], base_dir: str | Path = ".") -> JsonlStorage:
    kind = cfg.get("type", "jsonl")
    if kind != "jsonl":
        raise ValueError(f"unknown storage type '{kind}'")
    path = Path(cfg["path"])
    return JsonlStorage(path if path.is_absolute() else Path(base_dir) / path)
