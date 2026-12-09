#!/usr/bin/env python3
"""Score resolved forecasts per author, for the person and for the agent.

Brier score = mean of (p - outcome)^2; 0 is perfect, 0.25 is a coin flip at 50%. Per-tag scores are
reported only for tags with at least --min-per-tag resolved forecasts (default 30), because fewer
gives noise, not insight.

Usage: calibration.py <store> [<store> ...] [--min-per-tag 30]
Prints JSON keyed by author.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from storelib import expand_stores, load_list  # noqa: E402


def brier(pairs: list[tuple[float, bool]]) -> float | None:
    if not pairs:
        return None
    return round(sum((p - (1.0 if o else 0.0)) ** 2 for p, o in pairs) / len(pairs), 4)


def score(forecasts: list[dict], min_per_tag: int = 30) -> dict:
    resolved = [f for f in forecasts if isinstance(f.get("outcome"), bool)]
    by_author: dict[str, list[dict]] = {}
    for f in resolved:
        by_author.setdefault(str(f.get("author") or "unknown"), []).append(f)

    report = {}
    for author, items in sorted(by_author.items()):
        person = [(float(f["p_person"]), f["outcome"]) for f in items if f.get("p_person") is not None]
        agent = [(float(f["p_agent"]), f["outcome"]) for f in items if f.get("p_agent") is not None]
        tags: dict[str, list[tuple[float, bool]]] = {}
        for f in items:
            if f.get("p_person") is None:
                continue
            for tag in f.get("tags") or []:
                tags.setdefault(tag, []).append((float(f["p_person"]), f["outcome"]))
        report[author] = {
            "resolved": len(items),
            "person_brier": brier(person),
            "agent_brier": brier(agent),
            "per_tag": {t: {"n": len(v), "brier": brier(v)} for t, v in sorted(tags.items())
                        if len(v) >= min_per_tag},
            "tags_below_minimum": sorted(t for t, v in tags.items() if len(v) < min_per_tag),
        }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Score resolved forecasts per author.")
    parser.add_argument("stores", nargs="+")
    parser.add_argument("--min-per-tag", type=int, default=30)
    args = parser.parse_args()
    forecasts = []
    for store in expand_stores(args.stores):
        forecasts += load_list(store, "calibration.yml", "forecasts")
    print(json.dumps(score(forecasts, args.min_per_tag), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
