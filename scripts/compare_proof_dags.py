#!/usr/bin/env python3
"""Compare multiple proof dependency DAGs simultaneously by graph structure and milestones."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict, deque
from pathlib import Path


def _graph_metrics(data: dict) -> dict:
    milestones = data.get("milestones", [])
    nodes = {m["id"]: m for m in milestones}
    in_deg: dict[str, int] = {nid: 0 for nid in nodes}
    children: dict[str, list[str]] = defaultdict(list)
    edge_count = 0

    for nid, m in nodes.items():
        prereqs = {
            p
            for p in (set(m.get("depends_on_type", [])) | set(m.get("depends_on_value_pruned", [])))
            if p in nodes and p != nid
        }
        in_deg[nid] = len(prereqs)
        edge_count += len(prereqs)
        for p in prereqs:
            children[p].append(nid)

    depth: dict[str, int] = {nid: 0 for nid in nodes}
    q = deque(sorted(nid for nid, d in in_deg.items() if d == 0))
    rem_deg = dict(in_deg)
    while q:
        u = q.popleft()
        for v in children.get(u, ()):
            if depth[u] + 1 > depth[v]:
                depth[v] = depth[u] + 1
            rem_deg[v] -= 1
            if rem_deg[v] == 0:
                q.append(v)

    roots = sorted(nid for nid, deg in in_deg.items() if deg == 0)
    sinks = sorted(nid for nid, ch in children.items() if len(ch) == 0)
    if not sinks and nodes:
        sinks = sorted(nodes.keys())

    return {
        "targets": data.get("targets", []),
        "node_count": len(nodes),
        "edge_count": edge_count,
        "root_count": len(roots),
        "roots": roots,
        "sinks": sinks,
        "max_depth": max(depth.values(), default=0),
        "node_depths": depth,
    }


def compare_all_proofs(proofs: list[tuple[str, dict]]) -> dict:
    per_proof: dict[str, dict] = {}
    node_membership: dict[str, list[str]] = defaultdict(list)

    for label, data in proofs:
        metrics = _graph_metrics(data)
        per_proof[label] = metrics
        for nid in metrics["node_depths"]:
            node_membership[nid].append(label)

    shared_nodes = {
        nid: sorted(labels)
        for nid, labels in sorted(node_membership.items())
        if len(labels) > 1
    }

    labels_sorted = sorted(per_proof.keys())
    pairwise_jaccard: dict[str, float] = {}
    for i, a in enumerate(labels_sorted):
        set_a = set(per_proof[a]["node_depths"].keys())
        for b in labels_sorted[i + 1 :]:
            set_b = set(per_proof[b]["node_depths"].keys())
            union = set_a | set_b
            score = round(len(set_a & set_b) / len(union), 4) if union else 1.0
            pairwise_jaccard[f"{a}__vs__{b}"] = score

    return {
        "proof_count": len(proofs),
        "proofs": per_proof,
        "shared_node_count": len(shared_nodes),
        "shared_nodes": shared_nodes,
        "pairwise_node_jaccard": pairwise_jaccard,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_json", type=Path)
    parser.add_argument(
        "--proof",
        action="append",
        nargs=2,
        metavar=("LABEL", "PRUNED_JSON"),
        required=True,
    )
    args = parser.parse_args()

    loaded = [(label, json.loads(Path(p).read_text(encoding="utf-8"))) for label, p in args.proof]
    report = compare_all_proofs(loaded)
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
