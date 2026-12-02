#!/usr/bin/env python3
"""Emit topological upload batches, Prove2Me card specs, and optional live API upload."""

from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from collections import defaultdict, deque
from pathlib import Path

DEFAULT_API_BASE = "https://prove2.me/api/v1"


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


def build_card_payloads(milestones: list[dict], batches: list[list[str]]) -> list[dict]:
    by_id = {m["id"]: m for m in milestones}
    batch_index = {
        mid: idx
        for idx, batch in enumerate(batches)
        for mid in batch
    }
    cards: list[dict] = []
    for idx, batch in enumerate(batches):
        for mid in batch:
            node = by_id.get(mid, {"id": mid, "kind": "theorem"})
            prereqs = sorted(
                set(node.get("depends_on_type", [])) | set(node.get("depends_on_value_pruned", []))
            )
            cards.append({
                "card_id": mid,
                "kind": node.get("kind", "theorem"),
                "batch_index": idx,
                "batch_count": len(batches),
                "prerequisites": prereqs,
                "prerequisite_batches": {p: batch_index.get(p) for p in prereqs},
            })
    return cards


def _http_json(url: str, payload: dict | None = None, token: str | None = None, timeout: float = 15.0) -> dict:
    headers = {"Accept": "application/json"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if payload is not None else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8")
        return json.loads(body) if body else {}


def refresh_access_token(api_key: str, api_base: str = DEFAULT_API_BASE, timeout: float = 15.0) -> dict:
    return _http_json(f"{api_base.rstrip('/')}/agent/refresh", payload={"api_key": api_key}, timeout=timeout)


def upload_cards_to_prove2me(
    cards: list[dict],
    access_token: str,
    endpoint: str,
    api_base: str = DEFAULT_API_BASE,
    poll_interval: float = 2.0,
    max_polls: int = 10,
    timeout: float = 15.0,
) -> list[dict]:
    base = api_base.rstrip("/")
    submit_url = endpoint if endpoint.startswith("http") else f"{base}/{endpoint.lstrip('/')}"
    results: list[dict] = []
    for card in cards:
        resp = _http_json(submit_url, payload=card, token=access_token, timeout=timeout)
        sub_id = resp.get("submission_id") or resp.get("id")
        status = resp.get("status", "SUBMITTED")
        polls = 0
        while sub_id and status in ("PENDING", "QUEUED", "RUNNING") and polls < max_polls:
            time.sleep(poll_interval)
            polls += 1
            polled = _http_json(f"{base}/verify?submission_id={sub_id}", token=access_token, timeout=timeout)
            status = polled.get("status", status)
            resp = polled
        results.append({"card_id": card["card_id"], "status": status, "response": resp})
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pruned_json", type=Path)
    parser.add_argument("batches_json", type=Path)
    parser.add_argument("--cards-json", type=Path, default=None)
    parser.add_argument("--api-base", type=str, default=os.environ.get("PROVE2ME_API_BASE", DEFAULT_API_BASE))
    parser.add_argument("--api-key", type=str, default=os.environ.get("PROVE2ME_API_KEY", ""))
    parser.add_argument("--submit-endpoint", type=str, default="submit-problem")
    parser.add_argument("--push", action="store_true", help="Refresh token and upload cards to Prove2Me API")
    parser.add_argument("--receipts-json", type=Path, default=None)
    args = parser.parse_args()

    data = json.loads(args.pruned_json.read_text(encoding="utf-8"))
    milestones = data.get("milestones", [])
    batches = topological_batches(milestones)
    payload = {
        "batch_count": len(batches),
        "batches": batches,
    }
    args.batches_json.parent.mkdir(parents=True, exist_ok=True)
    args.batches_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    cards = build_card_payloads(milestones, batches)
    if args.cards_json is not None:
        args.cards_json.parent.mkdir(parents=True, exist_ok=True)
        args.cards_json.write_text(
            json.dumps({"card_count": len(cards), "cards": cards}, indent=2) + "\n",
            encoding="utf-8",
        )

    if args.push:
        if not args.api_key:
            raise SystemExit("Missing --api-key or PROVE2ME_API_KEY when --push is set.")
        try:
            auth = refresh_access_token(args.api_key, api_base=args.api_base)
            token = auth.get("access_token") or auth.get("token") or ""
            if not token:
                raise RuntimeError(f"No access_token in auth response: {list(auth.keys())}")
            receipts = upload_cards_to_prove2me(cards, access_token=token, endpoint=args.submit_endpoint, api_base=args.api_base)
        except urllib.error.URLError as exc:
            raise SystemExit(f"Prove2Me API unreachable: {exc}") from exc
        if args.receipts_json is not None:
            args.receipts_json.parent.mkdir(parents=True, exist_ok=True)
            args.receipts_json.write_text(json.dumps({"receipts": receipts}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
