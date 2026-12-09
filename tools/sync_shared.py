#!/usr/bin/env python3
"""Copy shared reference files into each skill folder.

Each skill must be complete on its own (Agent Skills specification: references live inside the
skill's folder). Shared material is written once in shared/ and copied here before release.

Usage:
    python3 tools/sync_shared.py          # copy
    python3 tools/sync_shared.py --check  # exit 1 if any copy is missing or out of date (for CI)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "shared"

# skill -> files from shared/ it needs, as paths relative to shared/
MANIFEST: dict[str, list[str]] = {
    "sense": [
        "references/store.md", "references/privacy.md", "references/dam-lenses.md",
        "assets/tags.yml", "assets/store.schema.json",
    ],
    "read": [
        "references/store.md", "references/lenses.md", "references/dam-lenses.md",
        "references/evidence-ladder.md", "references/skeptic.md", "references/privacy.md",
        "assets/store.schema.json",
    ],
    "probe": [
        "references/store.md", "references/mom-test.md", "references/privacy.md",
        "references/evidence-ladder.md", "assets/store.schema.json",
    ],
    "review": [
        "references/store.md", "references/evidence-ladder.md", "references/privacy.md",
        "assets/tags.yml", "assets/store.schema.json",
    ],
    "export": [
        "references/store.md", "references/evidence-ladder.md", "references/privacy.md",
        "assets/store.schema.json",
    ],
    "setup": [
        "references/store.md", "references/privacy.md",
        "assets/tags.yml", "assets/store.schema.json",
    ],
}

HEADERS = {
    ".md": "<!-- Generated from shared/{src} by tools/sync_shared.py. Edit the source, not this copy. -->\n\n",
    ".yml": "# Generated from shared/{src} by tools/sync_shared.py. Edit the source, not this copy.\n",
}


def rendered(src: str) -> str:
    text = (SHARED / src).read_text(encoding="utf-8")
    header = HEADERS.get(Path(src).suffix, "")
    return header.format(src=src) + text


def plan() -> list[tuple[Path, str]]:
    out = []
    for skill, files in MANIFEST.items():
        for src in files:
            out.append((ROOT / "skills" / skill / src, rendered(src)))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report stale copies; change nothing")
    args = parser.parse_args()

    stale = []
    for dest, content in plan():
        current = dest.read_text(encoding="utf-8") if dest.exists() else None
        if current == content:
            continue
        if args.check:
            stale.append(dest.relative_to(ROOT))
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
            print(f"wrote {dest.relative_to(ROOT)}")

    if args.check and stale:
        print("Out of date (run tools/sync_shared.py):", file=sys.stderr)
        for path in stale:
            print(f"  {path}", file=sys.stderr)
        return 1
    if args.check:
        print("All shared copies are current.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
