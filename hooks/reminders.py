#!/usr/bin/env python3
"""SessionStart reminder for Productsense.

Prints one line of context when something in a Productsense store is due: a tripwire or probe date
that has passed, or verdict files waiting in an inbox. Prints nothing, and exits 0, when there is no
store or nothing is due, so it is safe to leave enabled everywhere.

Standard library only. Dates are read with a regular expression over `due:` lines rather than a YAML
parser, so the hook never fails on a missing dependency.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

DUE_RE = re.compile(r"^\s*due:\s*['\"]?(\d{4}-\d{2}-\d{2})", re.MULTILINE)
ID_RE = re.compile(r"^\s*-\s*id:\s*['\"]?([tp]-\d{4,})", re.MULTILINE)
STATUS_DONE = re.compile(r"^\s*(status:\s*(dropped|exported)|completed:\s*['\"]?\d{4})", re.MULTILINE)


def find_repo_root(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / ".git").exists():
            return folder
    return None


def candidate_stores(cwd: Path, personal: str | None) -> list[Path]:
    stores = []
    repo = find_repo_root(cwd)
    if repo and (repo / ".productsense").is_dir():
        stores.append(repo / ".productsense")
    if personal:
        p = Path(os.path.expanduser(personal))
        if p.is_dir() and p not in stores:
            stores.append(p)
    return stores


def split_records(text: str) -> list[str]:
    """Split a YAML list file into record chunks starting at '- id:' lines."""
    starts = [m.start() for m in ID_RE.finditer(text)]
    return [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]


def due_items(store: Path, today: dt.date) -> list[str]:
    due = []
    for name in ("tingles.yml", "probes.yml"):
        f = store / name
        if not f.is_file():
            continue
        for chunk in split_records(f.read_text(encoding="utf-8", errors="replace")):
            if STATUS_DONE.search(chunk):
                continue
            m_id, m_due = ID_RE.search(chunk), DUE_RE.search(chunk)
            if m_id and m_due:
                try:
                    if dt.date.fromisoformat(m_due.group(1)) <= today:
                        due.append(m_id.group(1))
                except ValueError:
                    continue
    return due


def inbox_count(store: Path) -> int:
    inbox = store / "inbox"
    if not inbox.is_dir():
        return 0
    return sum(1 for f in inbox.iterdir() if f.suffix in (".json", ".yml", ".yaml"))


def build_message(cwd: Path, personal: str | None, today: dt.date) -> str | None:
    parts = []
    for store in candidate_stores(cwd, personal):
        due = sorted(set(due_items(store, today)))
        waiting = inbox_count(store)
        bits = []
        if due:
            shown = ", ".join(due[:5]) + (f" and {len(due) - 5} more" if len(due) > 5 else "")
            bits.append(f"due: {shown}")
        if waiting:
            bits.append(f"{waiting} outcome file(s) in the inbox")
        if bits:
            parts.append(f"{store}: " + "; ".join(bits))
    if not parts:
        return None
    return "Productsense: " + " | ".join(parts) + ". Suggest /productsense:review when convenient."


def main() -> int:
    try:
        payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    except (json.JSONDecodeError, ValueError):
        payload = {}
    cwd = Path(payload.get("cwd") or os.getcwd())
    personal = os.environ.get("CLAUDE_PLUGIN_OPTION_STORE_PATH") or "~/.productsense"
    try:
        message = build_message(cwd, personal, dt.date.today())
    except OSError:
        return 0
    if message:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                                 "additionalContext": message}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
