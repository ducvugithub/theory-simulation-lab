"""Create a situation from the `situation` block of an experiment config."""
from __future__ import annotations

from typing import Any

from enabler.registry import Registry
from enabler.situations.base import SituationBase


def build_situation(registry: Registry, cfg: dict[str, Any], agent_ids: list[str]) -> SituationBase:
    return registry.get(cfg["type"])(agent_ids, **cfg.get("params", {}))
