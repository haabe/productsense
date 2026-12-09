#!/usr/bin/env python3
"""Validate a brief.json before it leaves Productsense.

Checks, in order:
1. It matches assets/brief.schema.json (full JSON Schema check when the jsonschema package is
   installed; otherwise a structural check of required fields).
2. The boundary rule's data parts: at least one story with is_the_builder false; every
   high-importance assumption is tested or marked untested.
3. No obvious personal data: email addresses or phone numbers anywhere in the text.

Usage: validate_brief.py <brief.json>
Exit 0 when valid; 1 with one problem per line otherwise.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SCHEMA = Path(__file__).resolve().parent.parent / "assets" / "brief.schema.json"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(?<!\d)(?:\+\d{1,3}[ -]?)?(?:\d[ -]?){8,12}\d(?!\d)")
REQUIRED = ["schema", "external_ref", "source_tool", "created", "drafts", "stories", "assumptions"]


def schema_problems(brief: dict) -> list[str]:
    try:
        import jsonschema
    except ImportError:
        problems = [f"missing required field: {k}" for k in REQUIRED if k not in brief]
        if brief.get("schema") != "productsense.brief/v1":
            problems.append("schema must be productsense.brief/v1")
        return problems
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    return [f"{'/'.join(map(str, e.absolute_path)) or '(top)'}: {e.message}"
            for e in sorted(validator.iter_errors(brief), key=lambda e: list(e.absolute_path))]


def boundary_problems(brief: dict) -> list[str]:
    problems = []
    stories = brief.get("stories") or []
    if not any(s.get("is_the_builder") is False for s in stories):
        problems.append("boundary rule: no story from someone other than the builder")
    for a in brief.get("assumptions") or []:
        if a.get("importance") == "high" and a.get("status") in ("open", None) and not a.get("untested"):
            problems.append(f"boundary rule: {a.get('id')} is high importance, untested, and not marked untested")
    return problems


def personal_data_problems(brief: dict) -> list[str]:
    text = json.dumps(brief, ensure_ascii=False)
    # the source_file path is local by design; leave it out of the scan
    ref = brief.get("external_ref") or {}
    if ref.get("source_file"):
        text = text.replace(json.dumps(ref["source_file"], ensure_ascii=False)[1:-1], "")
    problems = []
    if EMAIL.search(text):
        problems.append("personal data: an email address appears in the brief")
    if PHONE.search(text):
        problems.append("personal data: what looks like a phone number appears in the brief")
    return problems


def validate(brief: dict) -> list[str]:
    return schema_problems(brief) + boundary_problems(brief) + personal_data_problems(brief)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    brief = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    problems = validate(brief)
    for p in problems:
        print(p)
    if not problems:
        print("brief.json is valid")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
