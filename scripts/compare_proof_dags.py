#!/usr/bin/env python3
"""Compare multiple proof dependency DAGs simultaneously by graph structure and milestones."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict, deque
from pathlib import Path


def canonical_milestone_key(node_id: str) -> str:
    parts = [p for p in node_id.split(".") if p != "solution"]
    return parts[-1].lower() if parts else node_id.lower()


def _graph_metrics(data: dict) -> dict:
    milestones = data.get("milestones", [])
    nodes = {m["id"]: m for m in milestones}
    in_deg: dict[str, int] = {nid: 0 for nid in nodes}
    children: dict[str, list[str]] = defaultdict(list)
    edges: set[tuple[str, str]] = set()

    for nid, m in nodes.items():
        prereqs = {
            p
            for p in (set(m.get("depends_on_type", [])) | set(m.get("depends_on_value_pruned", [])))
            if p in nodes and p != nid
        }
        in_deg[nid] = len(prereqs)
        for p in prereqs:
            edges.add((p, nid))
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

    canonical_keys = sorted({canonical_milestone_key(nid) for nid in nodes})

    return {
        "targets": data.get("targets", []),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "root_count": len(roots),
        "roots": roots,
        "sinks": sinks,
        "max_depth": max(depth.values(), default=0),
        "node_depths": depth,
        "canonical_keys": canonical_keys,
        "_edges": sorted(edges),
    }


def compare_all_proofs(proofs: list[tuple[str, dict]]) -> dict:
    per_proof: dict[str, dict] = {}
    node_membership: dict[str, list[str]] = defaultdict(list)
    canon_membership: dict[str, list[str]] = defaultdict(list)

    for label, data in proofs:
        metrics = _graph_metrics(data)
        canon_list = metrics.pop("canonical_keys")
        edge_list = metrics.pop("_edges")
        metrics["canonical_key_count"] = len(canon_list)
        metrics["canonical_keys"] = canon_list
        metrics["edge_sample"] = [f"{u} -> {v}" for u, v in edge_list[:20]]
        per_proof[label] = metrics
        for nid in metrics["node_depths"]:
            node_membership[nid].append(label)
        for ck in canon_list:
            canon_membership[ck].append(label)

    shared_nodes = {
        nid: sorted(labels)
        for nid, labels in sorted(node_membership.items())
        if len(labels) > 1
    }
    shared_canonical_keys = {
        ck: sorted(labels)
        for ck, labels in sorted(canon_membership.items())
        if len(labels) > 1
    }

    labels_sorted = sorted(per_proof.keys())
    pairwise_jaccard: dict[str, float] = {}
    pairwise_canonical_jaccard: dict[str, float] = {}
    for i, a in enumerate(labels_sorted):
        set_a = set(per_proof[a]["node_depths"].keys())
        canon_a = set(per_proof[a]["canonical_keys"])
        for b in labels_sorted[i + 1 :]:
            set_b = set(per_proof[b]["node_depths"].keys())
            canon_b = set(per_proof[b]["canonical_keys"])
            union = set_a | set_b
            c_union = canon_a | canon_b
            pairwise_jaccard[f"{a}__vs__{b}"] = round(len(set_a & set_b) / len(union), 4) if union else 1.0
            pairwise_canonical_jaccard[f"{a}__vs__{b}"] = (
                round(len(canon_a & canon_b) / len(c_union), 4) if c_union else 1.0
            )

    return {
        "proof_count": len(proofs),
        "proofs": per_proof,
        "shared_node_count": len(shared_nodes),
        "shared_nodes": shared_nodes,
        "shared_canonical_key_count": len(shared_canonical_keys),
        "shared_canonical_keys": shared_canonical_keys,
        "pairwise_node_jaccard": pairwise_jaccard,
        "pairwise_canonical_jaccard": pairwise_canonical_jaccard,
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
