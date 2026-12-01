#!/usr/bin/env python3
"""Emit topological upload batches for Prove2Me comparison cards."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict, deque
from pathlib import Path


def topological_batches(milestones: list[dict]) -> list[list[str]]:
    by_id = {m["id"]: m for m in milestones}
    in_deg: dict[str, int] = {}
    dependents: dict[str, list[str]] = defaultdict(list)

    for mid, node in by_id.items():
        prereqs = set(node.get("depends_on_type", [])) | set(node.get("depends_on_value_pruned", []))
        prereqs = {p for p in prereqs if p in by_id and p != mid}
        in_deg[mid] = len(prereqs)
        for p in prereqs:
            dependents[p].append(mid)

    ready = deque(sorted(mid for mid, deg in in_deg.items() if deg == 0))
    batches: list[list[str]] = []
    visited = 0

    while ready:
        batch = list(ready)
        ready.clear()
        batches.append(batch)
        next_ready: list[str] = []
        for mid in batch:
            visited += 1
            for child in dependents.get(mid, ()):
                in_deg[child] -= 1
                if in_deg[child] == 0:
                    next_ready.append(child)
        for mid in sorted(next_ready):
            ready.append(mid)

    if visited < len(by_id):
        remaining = sorted(set(by_id.keys()) - {m for b in batches for m in b})
        batches.append(remaining)

    return batches


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pruned_json", type=Path)
    parser.add_argument("batches_json", type=Path)
    args = parser.parse_args()

    data = json.loads(args.pruned_json.read_text(encoding="utf-8"))
    batches = topological_batches(data.get("milestones", []))
    payload = {
        "batch_count": len(batches),
        "batches": batches,
    }
    args.batches_json.parent.mkdir(parents=True, exist_ok=True)
    args.batches_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
