#!/usr/bin/env python3
"""Align pruned proof DAGs across proof variants or formalization tracks."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def canonical_key(node_id: str) -> str:
    parts = [p for p in node_id.split(".") if p != "solution"]
    return parts[-1].lower() if parts else node_id.lower()


def build_alignment(proofs: list[tuple[str, dict]]) -> dict:
    by_canonical: dict[str, list[dict]] = {}
    summary: list[dict] = []

    for label, data in proofs:
        milestones = data.get("milestones", [])
        summary.append({
            "proof_label": label,
            "targets": data.get("targets", []),
            "missing_targets": data.get("missing_targets", []),
            "milestone_count": len(milestones),
        })
        for m in milestones:
            mid = m["id"]
            ckey = canonical_key(mid)
            prereq_count = len(set(m.get("depends_on_type", [])) | set(m.get("depends_on_value_pruned", [])))
            by_canonical.setdefault(ckey, []).append({
                "proof_label": label,
                "node_id": mid,
                "kind": m.get("kind", "theorem"),
                "prereq_count": prereq_count,
            })

    aligned_groups = []
    for ckey in sorted(by_canonical.keys()):
        entries = sorted(by_canonical[ckey], key=lambda e: (e["proof_label"], e["node_id"]))
        aligned_groups.append({
            "canonical_key": ckey,
            "proof_count": len({e["proof_label"] for e in entries}),
            "nodes": entries,
        })

    return {
        "proofs": summary,
        "aligned_group_count": len(aligned_groups),
        "aligned_groups": aligned_groups,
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

    loaded: list[tuple[str, dict]] = []
    for label, p_str in args.proof:
        p_path = Path(p_str)
        loaded.append((label, json.loads(p_path.read_text(encoding="utf-8"))))

    result = build_alignment(loaded)
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
