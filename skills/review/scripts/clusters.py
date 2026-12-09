#!/usr/bin/env python3
"""Group tingles that share a domain or role tag, across stores.

Deterministic, so pattern-finding never depends on the agent's memory. A cluster is a set of open
tingles (not dropped) linked by a shared domain or role tag. "Independent" counts distinct authors
and distinct sources inside a cluster.

Usage: clusters.py <store> [<store> ...] [--min 2]
Prints JSON: {"clusters": [{"tags": [...], "tingles": [...], "authors": n, "sources": n, "suggest_read": bool}]}
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from storelib import expand_stores, load_list  # noqa: E402


def tag_keys(tingle: dict) -> set[str]:
    tags = tingle.get("tags") or {}
    keys = {f"domain:{d}" for d in tags.get("domains") or []}
    keys |= {f"role:{r}" for r in tags.get("roles") or []}
    return keys


def build_clusters(tingles: list[dict], minimum: int = 2) -> list[dict]:
    open_tingles = [t for t in tingles if t.get("status") != "dropped" and t.get("id")]
    # union-find over tingles linked by any shared tag
    parent = {t["id"]: t["id"] for t in open_tingles}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    by_tag: dict[str, list[str]] = {}
    for t in open_tingles:
        for key in tag_keys(t):
            by_tag.setdefault(key, []).append(t["id"])
    for ids in by_tag.values():
        for other in ids[1:]:
            parent[find(other)] = find(ids[0])

    groups: dict[str, list[dict]] = {}
    for t in open_tingles:
        groups.setdefault(find(t["id"]), []).append(t)

    clusters = []
    for members in groups.values():
        if len(members) < minimum:
            continue
        shared = set.intersection(*(tag_keys(m) for m in members)) if members else set()
        all_tags = sorted(set().union(*(tag_keys(m) for m in members)))
        authors = len({m.get("author") for m in members})
        sources = len({m.get("source") for m in members})
        clusters.append({
            "tingles": sorted(m["id"] for m in members),
            "shared_tags": sorted(shared),
            "tags": all_tags,
            "authors": authors,
            "sources": sources,
            "suggest_read": len(members) >= 3 and (authors >= 2 or sources >= 2),
        })
    return sorted(clusters, key=lambda c: (-len(c["tingles"]), c["tingles"]))


def main() -> int:
    parser = argparse.ArgumentParser(description="Cluster tingles by shared tags.")
    parser.add_argument("stores", nargs="+")
    parser.add_argument("--min", type=int, default=2, help="smallest cluster to report")
    args = parser.parse_args()
    tingles = []
    for store in expand_stores(args.stores):
        tingles += load_list(store, "tingles.yml", "tingles")
    print(json.dumps({"clusters": build_clusters(tingles, args.min)}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
