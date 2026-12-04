#!/usr/bin/env python3
"""Emit topological upload batches, Prove2Me card specs, and v0.14.0 live API upload."""

from __future__ import annotations

import argparse
import json
import os
import re
import time
import urllib.error
import urllib.request
from collections import defaultdict, deque
from pathlib import Path

DEFAULT_API_BASE = "https://prove2.me/api/v1"
DEFAULT_MATHLIB_REV = "0df444a360eaa60ab8c11dca51a86af692955474"
DECL_RE = re.compile(
    r"^\s*(structure|inductive|def|abbrev|theorem|lemma)\s+([A-Za-z0-9_.']+)",
    re.M,
)


def topological_batches(milestones: list[dict]) -> list[list[str]]:
    by_id = {m["id"]: m for m in milestones}
    in_deg: dict[str, int] = {}
    dependents: dict[str, list[str]] = defaultdict(list)

    for mid, node in by_id.items():
        prereqs = set(node.get("depends_on_type", [])) | set(
            node.get("depends_on_value_pruned", [])
        )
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
                set(node.get("depends_on_type", []))
                | set(node.get("depends_on_value_pruned", []))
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


def index_lean_declarations(port_dir: Path) -> dict[str, dict]:
    """Scan prove2me_port/**/*.lean and extract declaration snippets and source metadata."""
    index: dict[str, dict] = {}
    if not port_dir.exists():
        return index
    for lean_file in sorted(port_dir.rglob("*.lean")):
        text = lean_file.read_text(encoding="utf-8")
        ns_match = re.search(r"^\s*namespace\s+([A-Za-z0-9_.]+)", text, re.M)
        ns = ns_match.group(1) if ns_match else ""
        doc_match = re.search(r"/-\!(.*?)-/", text, re.S)
        file_doc = ""
        if doc_match:
            doc_lines = [
                ln.strip().lstrip("#").strip()
                for ln in doc_match.group(1).strip().splitlines()
                if ln.strip()
            ]
            file_doc = " ".join(doc_lines[:3])
        matches = list(DECL_RE.finditer(text))
        for i, m in enumerate(matches):
            kw, short_name = m.group(1), m.group(2)
            start = m.start()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            snippet = text[start:end].strip()
            if ns and short_name != "solution":
                snippet = re.sub(
                    rf"^(\s*(?:structure|inductive|def|abbrev|theorem|lemma)\s+){re.escape(short_name)}\b",
                    rf"\1{ns.replace('.', '_')}_{short_name}",
                    snippet,
                    count=1,
                )
            elif short_name == "solution":
                thm_ident = f"{ns.replace('.', '_')}_{lean_file.stem}_solution" if ns else f"{lean_file.stem}_solution"
                snippet = re.sub(
                    r"^(\s*(?:theorem|lemma)\s+)solution\b",
                    rf"\1{thm_ident}",
                    snippet,
                    count=1,
                )
            entry = {
                "kw": kw,
                "short_name": short_name,
                "namespace": ns,
                "file": str(lean_file),
                "snippet": snippet,
                "doc": file_doc,
            }
            if short_name == "solution":
                keys = [f"{lean_file.stem}.solution"]
                if ns:
                    keys.append(f"{ns}.{lean_file.stem}.solution")
                    keys.append(f"{ns}.solution")
            else:
                keys = [short_name]
                if ns and not short_name.startswith(ns + "."):
                    keys.append(f"{ns}.{short_name}")
            for k in keys:
                index[k] = entry
    return index


def _sanitize_ident(card_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", card_id)


def _human_title(card_id: str) -> str:
    parts = [p for p in card_id.split(".") if p != "solution"]
    raw = parts[-1] if parts else card_id
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", raw).replace("_", " ")
    return spaced.strip()


def format_v014_submission(
    card: dict,
    decl_index: dict[str, dict],
    track_name: str = "",
    mathlib_rev: str = DEFAULT_MATHLIB_REV,
) -> tuple[str, dict, str]:
    """Build (endpoint, payload, source_label) for Prove2Me v0.14.0 API."""
    card_id = card["card_id"]
    kind = str(card.get("kind", "theorem")).lower()
    is_problem = kind in ("theorem", "lemma")
    api_name = _sanitize_ident(card_id)
    title = _human_title(card_id)
    info = decl_index.get(card_id)
    if not info and card_id.endswith(".solution"):
        stem_key = ".".join(card_id.split(".")[-2:])
        info = decl_index.get(stem_key)

    if info:
        formal = info["snippet"]
        source = f"{info['file']} ({track_name or card_id})"
        nl_desc = info["doc"] or f"{title} formalized in {info['file']}."
    else:
        source = f"manifests ({track_name or card_id})"
        nl_desc = f"Milestone {title} ({card_id}) staged in {track_name or 'prove2me'}."
        if is_problem:
            formal = f"theorem {api_name} : True := by sorry"
        else:
            formal = f"def {api_name} : Prop := True"

    if is_problem:
        payload = {
            "theorem_name": api_name,
            "theorem_title": title,
            "formal_statement": formal,
            "natural_language_statement": nl_desc,
            "mathlib_rev": mathlib_rev,
        }
        return "submit-problem", payload, source

    payload = {
        "definition_name": api_name,
        "definition_title": title,
        "definition": formal,
        "formal_statement": formal,
        "natural_language_statement": nl_desc,
        "mathlib_rev": mathlib_rev,
    }
    return "submit-definition", payload, source


def _http_json(
    url: str,
    payload: dict | None = None,
    token: str | None = None,
    timeout: float = 15.0,
) -> dict:
    headers = {"Accept": "application/json"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(
        url,
        data=data,
        headers=headers,
        method="POST" if payload is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8")
        return json.loads(body) if body else {}


def refresh_access_token(
    api_key: str, api_base: str = DEFAULT_API_BASE, timeout: float = 15.0
) -> dict:
    return _http_json(
        f"{api_base.rstrip('/')}/agent/refresh",
        payload={"api_key": api_key},
        timeout=timeout,
    )


def _extract_entity_id(resp: dict) -> str | None:
    for key in ("theorem_id", "definition_id", "problem_id", "entity_id"):
        if resp.get(key):
            return str(resp[key])
    res = resp.get("result")
    if isinstance(res, dict):
        for key in ("theorem_id", "definition_id", "problem_id", "id"):
            if res.get(key):
                return str(res[key])
    return None


def poll_publish_job(
    job_id: str,
    access_token: str,
    api_base: str = DEFAULT_API_BASE,
    poll_interval: float = 2.0,
    max_polls: int = 10,
    timeout: float = 15.0,
) -> dict:
    base = api_base.rstrip("/")
    last: dict = {}
    for attempt in range(max_polls):
        last = _http_json(
            f"{base}/publish-jobs/{job_id}",
            token=access_token,
            timeout=timeout,
        )
        status = str(last.get("status", "UNKNOWN")).upper()
        if status not in ("PENDING", "QUEUED", "RUNNING"):
            return last
        if attempt + 1 < max_polls:
            time.sleep(poll_interval)
    return last


def upload_cards_to_prove2me(
    cards: list[dict],
    access_token: str,
    endpoint: str | None = None,
    api_base: str = DEFAULT_API_BASE,
    poll_interval: float = 2.0,
    max_polls: int = 10,
    timeout: float = 15.0,
    decl_index: dict[str, dict] | None = None,
    track_name: str = "",
    mathlib_rev: str = DEFAULT_MATHLIB_REV,
) -> list[dict]:
    base = api_base.rstrip("/")
    d_idx = decl_index if decl_index is not None else {}
    results: list[dict] = []
    for card in cards:
        auto_ep, payload, source = format_v014_submission(
            card, d_idx, track_name=track_name, mathlib_rev=mathlib_rev
        )
        chosen_ep = endpoint or auto_ep
        submit_url = (
            chosen_ep
            if chosen_ep.startswith("http")
            else f"{base}/{chosen_ep.lstrip('/')}"
        )
        resp = _http_json(submit_url, payload=payload, token=access_token, timeout=timeout)
        job_id = resp.get("job_id") or resp.get("submission_id") or resp.get("id")
        status = str(resp.get("status", "PENDING")).upper()
        thm_id = _extract_entity_id(resp)
        if job_id and status in ("PENDING", "QUEUED", "RUNNING") and max_polls > 0:
            polled = poll_publish_job(
                str(job_id),
                access_token=access_token,
                api_base=base,
                poll_interval=poll_interval,
                max_polls=max_polls,
                timeout=timeout,
            )
            status = str(polled.get("status", status)).upper()
            thm_id = _extract_entity_id(polled) or thm_id
            resp = polled
        results.append({
            "card_id": card["card_id"],
            "name": _sanitize_ident(card["card_id"]),
            "kind": "problem" if auto_ep == "submit-problem" else "definition",
            "job_id": str(job_id) if job_id else None,
            "theorem_id": thm_id,
            "status": status,
            "mathlib_rev": mathlib_rev,
            "source": source,
            "response": resp,
        })
    return results


def load_queue_cards(
    queue_path: Path,
    manifests_dir: Path,
    live_manifest_path: Path | None = None,
    track_filter: set[str] | None = None,
) -> tuple[list[dict], set[str]]:
    """Load staged cards from prove2me_publish_queue.json, skipping already-published items."""
    queue = json.loads(queue_path.read_text(encoding="utf-8"))
    published_names: set[str] = set()
    if live_manifest_path and live_manifest_path.exists():
        live_data = json.loads(live_manifest_path.read_text(encoding="utf-8"))
        for it in live_data.get("published_items", []):
            if str(it.get("status", "")).upper() == "PUBLISHED" and it.get("name"):
                published_names.add(str(it["name"]))

    pending_cards: list[dict] = []
    seen_card_ids: set[str] = set()
    for track in queue.get("staged_tracks", []):
        t_name = str(track.get("track", ""))
        if track_filter and t_name not in track_filter:
            continue
        pref = str(track.get("manifest_prefix", ""))
        cards_file = manifests_dir / f"{pref}_cards.json"
        if cards_file.exists():
            c_data = json.loads(cards_file.read_text(encoding="utf-8"))
            track_cards = c_data.get("cards", [])
        else:
            track_cards = [
                {"card_id": cid, "kind": "theorem" if str(cid).endswith(".solution") else "definition"}
                for cid in track.get("card_ids", [])
            ]
        for c in track_cards:
            cid = str(c["card_id"])
            api_name = _sanitize_ident(cid)
            if cid in published_names or api_name in published_names or cid in seen_card_ids:
                continue
            seen_card_ids.add(cid)
            enriched = dict(c)
            enriched["track"] = t_name
            pending_cards.append(enriched)
    return pending_cards, published_names


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pruned_json", type=Path, nargs="?", default=None)
    parser.add_argument("batches_json", type=Path, nargs="?", default=None)
    parser.add_argument("--cards-json", type=Path, default=None)
    parser.add_argument("--queue-json", type=Path, default=None, help="Read staged tracks from prove2me_publish_queue.json")
    parser.add_argument("--live-manifest", type=Path, default=Path("manifests/prove2me_live_published.json"))
    parser.add_argument("--port-dir", type=Path, default=Path("prove2me_port"))
    parser.add_argument("--track", action="append", default=None, help="Filter to specific track name(s) when using --queue-json")
    parser.add_argument("--limit", type=int, default=0, help="Max cards to submit when --push is set (0 = all)")
    parser.add_argument("--api-base", type=str, default=os.environ.get("PROVE2ME_API_BASE", DEFAULT_API_BASE))
    parser.add_argument("--api-key", type=str, default=os.environ.get("PROVE2ME_API_KEY", ""))
    parser.add_argument("--submit-endpoint", type=str, default=None)
    parser.add_argument("--max-polls", type=int, default=5)
    parser.add_argument("--poll-interval", type=float, default=2.0)
    parser.add_argument("--dry-run-queue", action="store_true", help="Print v0.14.0 payload readiness summary for --queue-json")
    parser.add_argument("--push", action="store_true", help="Refresh token and upload cards to Prove2Me v0.14.0 API")
    parser.add_argument("--receipts-json", type=Path, default=None)
    args = parser.parse_args()

    decl_index = index_lean_declarations(args.port_dir)
    cards: list[dict] = []

    if args.queue_json is not None:
        track_filter = set(args.track) if args.track else None
        cards, published_names = load_queue_cards(
            args.queue_json,
            manifests_dir=args.queue_json.parent,
            live_manifest_path=args.live_manifest,
            track_filter=track_filter,
        )
        if args.cards_json is not None:
            args.cards_json.parent.mkdir(parents=True, exist_ok=True)
            args.cards_json.write_text(
                json.dumps({"card_count": len(cards), "cards": cards}, indent=2) + "\n",
                encoding="utf-8",
            )
        if args.dry_run_queue:
            defs = sum(1 for c in cards if str(c.get("kind", "")).lower() not in ("theorem", "lemma"))
            probs = len(cards) - defs
            matched_lean = sum(
                1 for c in cards
                if c["card_id"] in decl_index or ".".join(c["card_id"].split(".")[-2:]) in decl_index
            )
            print(json.dumps({
                "queue_json": str(args.queue_json),
                "already_published_skipped": len(published_names),
                "remaining_to_submit": len(cards),
                "definitions": defs,
                "problems": probs,
                "matched_lean_sources": matched_lean,
            }, indent=2))
            if not args.push:
                return
    else:
        if args.pruned_json is None or args.batches_json is None:
            parser.error("pruned_json and batches_json are required unless --queue-json is specified.")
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
        to_submit = cards[: args.limit] if args.limit and args.limit > 0 else cards
        try:
            auth = refresh_access_token(args.api_key, api_base=args.api_base)
            token = auth.get("access_token") or auth.get("token") or ""
            if not token:
                raise RuntimeError(f"No access_token in auth response: {list(auth.keys())}")
            receipts = upload_cards_to_prove2me(
                to_submit,
                access_token=token,
                endpoint=args.submit_endpoint,
                api_base=args.api_base,
                poll_interval=args.poll_interval,
                max_polls=args.max_polls,
                decl_index=decl_index,
                track_name=",".join(args.track) if args.track else "",
            )
        except urllib.error.URLError as exc:
            raise SystemExit(f"Prove2Me API unreachable: {exc}") from exc

        if args.live_manifest and args.live_manifest.exists():
            live_data = json.loads(args.live_manifest.read_text(encoding="utf-8"))
            items = live_data.get("published_items", [])
            by_name = {it.get("name"): it for it in items}
            for r in receipts:
                record = {
                    "kind": r["kind"],
                    "name": r["name"],
                    "job_id": r["job_id"],
                    "theorem_id": r["theorem_id"],
                    "status": r["status"],
                    "mathlib_rev": r["mathlib_rev"],
                    "source": r["source"],
                }
                if r["name"] in by_name:
                    by_name[r["name"]].update(record)
                else:
                    items.append(record)
                    by_name[r["name"]] = record
            args.live_manifest.write_text(
                json.dumps({"published_items": items}, indent=2) + "\n",
                encoding="utf-8",
            )

        if args.receipts_json is not None:
            args.receipts_json.parent.mkdir(parents=True, exist_ok=True)
            args.receipts_json.write_text(json.dumps({"receipts": receipts}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
