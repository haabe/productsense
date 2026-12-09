#!/usr/bin/env python3
"""Convert a productsense.brief/v1 file to Mycelium's intake format (mycelium.intake/v1, draft).

The intake format is owned by Mycelium and refuses unknown keys, so this is a whitelist: only the
fields the intake accepts are copied, under the names it uses. Productsense's own reasoning (outside
view, why now, open questions, sub-tags, statuses) is not sent; it stays reachable through
external_ref.source_file. No evidence levels are sent: Mycelium assigns its own.

Based on Mycelium's design of 2026-12-09. Update INTAKE_FIELDS when Mycelium publishes its schema.

Usage: to_mycelium_intake.py <brief.json> <out.json>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

INTAKE_SCHEMA = "mycelium.intake/v1"

# top-level key -> allowed sub-keys for list items or objects (None = copy as is)
INTAKE_FIELDS: dict[str, list[str] | None] = {
    "external_ref": ["id", "source_file"],
    "source_tool": ["name", "version"],
    "created": None,
    "drafts": ["change_and_for_whom", "last_time_it_happened", "most_likely_wrong"],
    "scope_suggestion": None,
    "stories": ["when", "who_role", "what_happened", "how_learned", "is_the_builder"],
    "assumptions": ["id", "belief", "signal", "type", "importance"],
    "finished_probes": ["id", "targets", "method", "participants", "observed", "started", "completed"],
    "planned_probes": ["id", "targets", "prediction", "kill_criterion", "by"],
}


def pick(value, keys: list[str] | None):
    if keys is None:
        return value
    if isinstance(value, list):
        return [{k: item[k] for k in keys if k in item and item[k] is not None} for item in value]
    if isinstance(value, dict):
        return {k: value[k] for k in keys if k in value and value[k] is not None}
    return value


def convert(brief: dict) -> dict:
    if brief.get("schema") != "productsense.brief/v1":
        raise ValueError(f"not a productsense.brief/v1 file: {brief.get('schema')!r}")
    intake: dict = {"schema": INTAKE_SCHEMA}
    for key, sub in INTAKE_FIELDS.items():
        if brief.get(key) not in (None, [], {}):
            intake[key] = pick(brief[key], sub)
    return intake


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    brief = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    intake = convert(brief)
    Path(sys.argv[2]).write_text(json.dumps(intake, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dropped = sorted(set(brief) - set(intake) - {"schema"})
    print(f"wrote {sys.argv[2]}; not sent (reachable through source_file): {', '.join(dropped) or 'nothing'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
