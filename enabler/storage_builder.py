"""Append-only JSONL storage, so a crashed or stopped run resumes where it left off.

<path>/config.json   the experiment config used (+ hash)
<path>/steps.jsonl   one line per step: prompts, raw replies, actions, rewards
<path>/games.jsonl   one line per finished game: scores and summary
"""
from __future__ import annotations

import hashlib
import json
import threading
from pathlib import Path
from typing import Any


def config_hash(cfg: dict[str, Any]) -> str:
    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:12]


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass  # a line cut off by a crash
    return out


class JsonlStorage:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.mkdir(parents=True, exist_ok=True)
        self.steps_file = self.path / "steps.jsonl"
        self.games_file = self.path / "games.jsonl"
        self._lock = threading.Lock()

    def _append(self, file: Path, record: dict[str, Any]) -> None:
        line = json.dumps(record, ensure_ascii=False, default=str)
        with self._lock, file.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")

    def write_config(self, cfg: dict[str, Any]) -> str:
        h = config_hash(cfg)
        (self.path / "config.json").write_text(
            json.dumps({"hash": h, "config": cfg}, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        return h

    def write_step(self, record: dict[str, Any]) -> None:
        self._append(self.steps_file, record)

    def write_game(self, record: dict[str, Any]) -> None:
        self._append(self.games_file, record)

    def completed_games(self) -> set[str]:
        return {g["game_id"] for g in self.load_games()}

    def load_games(self) -> list[dict[str, Any]]:
        return _read_jsonl(self.games_file)

    def load_steps(self) -> list[dict[str, Any]]:
        """Steps of finished games only (drops steps from interrupted attempts)."""
        finished = {g["run_uid"] for g in self.load_games()}
        return [s for s in _read_jsonl(self.steps_file) if s.get("run_uid") in finished]


def build_storage(cfg: dict[str, Any], base_dir: str | Path = ".") -> JsonlStorage:
    kind = cfg.get("type", "jsonl")
    if kind != "jsonl":
        raise ValueError(f"unknown storage type '{kind}'")
    path = Path(cfg["path"])
    return JsonlStorage(path if path.is_absolute() else Path(base_dir) / path)
