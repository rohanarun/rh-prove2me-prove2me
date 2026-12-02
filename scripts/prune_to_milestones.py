#!/usr/bin/env python3
"""Prune a raw Lean declaration export into a compact comparison DAG."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict, deque
from pathlib import Path


def is_generated_name(name: str) -> bool:
    return "._" in name or name.startswith("_")


def prune_dag(raw: dict, targets: list[str], exclude_prefixes: list[str]) -> dict:
    decls = {d["name"]: d for d in raw.get("declarations", [])}

    def is_external(name: str) -> bool:
        return any(name.startswith(pfx) for pfx in exclude_prefixes)

    # Keep thm -> type edges and def -> value edges; drop thm -> value edges.
    adj: dict[str, set[str]] = defaultdict(set)
    kept_nodes: dict[str, dict] = {}

    for name, node in decls.items():
        if is_generated_name(name) or is_external(name):
            continue
        kind = node.get("kind", "definition")
        kept_nodes[name] = {
            "id": name,
            "kind": kind,
            "depends_on_type": [],
            "depends_on_value_pruned": [],
        }
        type_deps = [
            c for c in node.get("typeConstants", [])
            if not is_generated_name(c) and not is_external(c) and c in decls
        ]
        val_deps = []
        if kind != "theorem":
            val_deps = [
                c for c in node.get("valueConstants", [])
                if not is_generated_name(c) and not is_external(c) and c in decls
            ]
        kept_nodes[name]["depends_on_type"] = sorted(set(type_deps))
        kept_nodes[name]["depends_on_value_pruned"] = sorted(set(val_deps))
        adj[name].update(type_deps)
        adj[name].update(val_deps)

    # Backward reachability from requested targets (or all kept nodes if none specified).
    requested = [t for t in targets if t]
    missing_targets = [t for t in requested if t not in kept_nodes]
    seeds = [t for t in requested if t in kept_nodes] if requested else list(kept_nodes.keys())
    reachable: set[str] = set(seeds)
    queue: deque[str] = deque(seeds)
    while queue:
        cur = queue.popleft()
        for nxt in adj.get(cur, ()):
            if nxt in kept_nodes and nxt not in reachable:
                reachable.add(nxt)
                queue.append(nxt)

    milestones = [
        {
            **kept_nodes[nid],
            "depends_on_type": [d for d in kept_nodes[nid]["depends_on_type"] if d in reachable],
            "depends_on_value_pruned": [
                d for d in kept_nodes[nid]["depends_on_value_pruned"] if d in reachable
            ],
        }
        for nid in sorted(reachable)
    ]
    return {
        "targets": requested,
        "missing_targets": missing_targets,
        "milestone_count": len(milestones),
        "milestones": milestones,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    parser.add_argument("output_json", type=Path)
    parser.add_argument("--target", action="append", default=[])
    parser.add_argument(
        "--exclude-prefix",
        action="append",
        default=["Init.", "Lean.", "Mathlib."],
    )
    args = parser.parse_args()

    raw = json.loads(args.input_json.read_text(encoding="utf-8"))
    out = prune_dag(raw, args.target, args.exclude_prefix)
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
