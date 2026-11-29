"""Where results go: append-only JSONL, resumable."""
from enabler.storage.builder import build_storage
from enabler.storage.jsonl import JsonlStorage, config_hash

__all__ = ["JsonlStorage", "build_storage", "config_hash"]
