"""Shared helpers for the review scripts: find stores and load their YAML files."""
from __future__ import annotations

import os
import sys
from pathlib import Path

try:
    import yaml  # PyYAML
except ImportError:  # pragma: no cover - exercised only where PyYAML is missing
    sys.stderr.write("PyYAML is not installed. Run: python3 -m pip install pyyaml\n"
                     "Or do this review step by reading the store files directly.\n")
    sys.exit(2)


def load_list(store: Path, filename: str, key: str) -> list[dict]:
    path = store / filename
    if not path.is_file():
        return []
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    items = data.get(key) or []
    return [item for item in items if isinstance(item, dict)]


def expand_stores(paths: list[str]) -> list[Path]:
    """Return the given stores plus any repo stores listed in their stores.yml, without duplicates."""
    seen: list[Path] = []

    def add(p: Path) -> None:
        p = p.expanduser().resolve()
        if p.is_dir() and p not in seen:
            seen.append(p)

    for raw in paths:
        store = Path(os.path.expanduser(raw))
        add(store)
        index = store / "stores.yml"
        if index.is_file():
            data = yaml.safe_load(index.read_text(encoding="utf-8")) or {}
            for entry in data.get("stores") or []:
                repo = entry.get("path") if isinstance(entry, dict) else None
                if repo:
                    add(Path(repo) / ".productsense")
    return seen
