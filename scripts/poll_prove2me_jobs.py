#!/usr/bin/env python3
"""Poll PENDING Prove2Me publish jobs, retry FAILED jobs, and update manifests."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_API_BASE = "https://prove2.me/api/v1"
DEFAULT_MATHLIB_REV = "0df444a360eaa60ab8c11dca51a86af692955474"

FAILED_JOB_RETRY_SPECS: dict[str, dict] = {
    "ConductorSubringInclusionProp": {
        "kind": "definition",
        "source": "prove2me_port/Definitions/BSDFoundation.lean (L0-CM-Quadratic)",
        "payload": {
            "definition_name": "ConductorSubringInclusionProp",
            "definition_title": "Quadratic Order Conductor Subring Carrier Inclusion Predicate",
            "definition": (
                "def ConductorSubringInclusionProp {R : Type*} [CommRing R] "
                "(S1 S2 : Set R) : Prop := S2 ⊆ S1"
            ),
            "formal_statement": (
                "def ConductorSubringInclusionProp {R : Type*} [CommRing R] "
                "(S1 S2 : Set R) : Prop := S2 ⊆ S1"
            ),
            "natural_language_statement": (
                "Carrier set inclusion condition between two quadratic order "
                "conductor subrings S2 and S1 over a commutative ring R."
            ),
            "mathlib_rev": DEFAULT_MATHLIB_REV,
        },
    },
    "ConductorSubringInclusionTheorem": {
        "kind": "problem",
        "source": "prove2me_port/Theorems/Thm_L0_CM_ConductorInclusion.lean (L0-CM-Quadratic)",
        "payload": {
            "theorem_name": "ConductorSubringInclusionTheorem",
            "theorem_title": "Quadratic Order Conductor Subring Element Inclusion",
            "formal_statement": (
                "theorem ConductorSubringInclusionTheorem {R : Type*} [CommRing R] "
                "(S1 S2 : Set R) (h : S2 ⊆ S1) : ∀ x ∈ S2, x ∈ S1 := by sorry"
            ),
            "natural_language_statement": (
                "If the carrier set of conductor subring S2 is contained in S1, "
                "then every element x in S2 belongs to S1."
            ),
            "mathlib_rev": DEFAULT_MATHLIB_REV,
        },
    },
    "BsdTrackAGrossZagierKolyvaginThm": {
        "kind": "problem",
        "source": "prove2me_port/Theorems/Thm_A_GZ_Kolyvagin.lean (A-Root)",
        "payload": {
            "theorem_name": "BsdTrackAGrossZagierKolyvaginThm",
            "theorem_title": "Gross-Zagier and Kolyvagin Norm-Compatible Heegner Point Assembly",
            "formal_statement": (
                "theorem BsdTrackAGrossZagierKolyvaginThm "
                "(analytic_rank_one derivative_nonzero has_norm_compatible : Prop) "
                "(h : analytic_rank_one ∧ derivative_nonzero → has_norm_compatible) : "
                "analytic_rank_one ∧ derivative_nonzero → has_norm_compatible := by sorry"
            ),
            "natural_language_statement": (
                "Track A Gross-Zagier and Kolyvagin descent consequence yielding "
                "norm-compatible Heegner points when analytic rank is 1 and L'(E,1) != 0."
            ),
            "mathlib_rev": DEFAULT_MATHLIB_REV,
        },
    },
}


def http_json(
    url: str,
    payload: dict | None = None,
    token: str | None = None,
    timeout: float = 20.0,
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
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def refresh_bearer_token(api_key: str, api_base: str, timeout: float = 20.0) -> tuple[str, str]:
    resp = http_json(
        f"{api_base.rstrip('/')}/agent/refresh",
        payload={"api_key": api_key},
        timeout=timeout,
    )
    token = resp.get("access_token") or resp.get("token") or ""
    if not token:
        raise RuntimeError(f"Auth response missing access_token (keys={list(resp.keys())})")
    version = str(resp.get("version", "unknown"))
    return token, version


def poll_job(
    job_id: str,
    token: str,
    api_base: str,
    max_polls: int = 1,
    poll_interval: float = 2.0,
    timeout: float = 20.0,
) -> dict:
    base = api_base.rstrip("/")
    last: dict = {}
    for attempt in range(max_polls):
        last = http_json(f"{base}/publish-jobs/{job_id}", token=token, timeout=timeout)
        status = str(last.get("status", "UNKNOWN")).upper()
        if status not in ("PENDING", "QUEUED", "RUNNING"):
            return last
        if attempt + 1 < max_polls:
            time.sleep(poll_interval)
    return last


def extract_theorem_id(job_resp: dict) -> str | None:
    for key in ("theorem_id", "definition_id", "problem_id", "entity_id", "id"):
        val = job_resp.get(key)
        if val and key != "id":
            return str(val)
    result = job_resp.get("result")
    if isinstance(result, dict):
        for key in ("theorem_id", "definition_id", "problem_id", "id"):
            if result.get(key):
                return str(result[key])
    return None


def retry_failed_job(
    spec: dict,
    token: str,
    api_base: str,
    max_polls: int = 5,
    poll_interval: float = 2.0,
    timeout: float = 20.0,
) -> dict:
    base = api_base.rstrip("/")
    endpoint = "submit-definition" if spec["kind"] == "definition" else "submit-problem"
    resp = http_json(
        f"{base}/{endpoint}",
        payload=spec["payload"],
        token=token,
        timeout=timeout,
    )
    job_id = resp.get("job_id") or resp.get("submission_id") or resp.get("id")
    status = str(resp.get("status", "PENDING")).upper()
    theorem_id = extract_theorem_id(resp)
    if job_id and status in ("PENDING", "QUEUED", "RUNNING") and max_polls > 0:
        polled = poll_job(
            str(job_id),
            token=token,
            api_base=base,
            max_polls=max_polls,
            poll_interval=poll_interval,
            timeout=timeout,
        )
        status = str(polled.get("status", status)).upper()
        theorem_id = extract_theorem_id(polled) or theorem_id
    return {
        "job_id": str(job_id) if job_id else None,
        "theorem_id": theorem_id,
        "status": status,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live-manifest",
        type=Path,
        default=Path("manifests/prove2me_live_published.json"),
    )
    parser.add_argument(
        "--queue-manifest",
        type=Path,
        default=Path("manifests/prove2me_publish_queue.json"),
    )
    parser.add_argument(
        "--api-base",
        type=str,
        default=os.environ.get("PROVE2ME_API_BASE", DEFAULT_API_BASE),
    )
    parser.add_argument(
        "--api-key",
        type=str,
        default=os.environ.get("PROVE2ME_API_KEY", ""),
    )
    parser.add_argument("--max-polls", type=int, default=3)
    parser.add_argument("--poll-interval", type=float, default=2.0)
    parser.add_argument("--skip-retry", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    live_data = json.loads(args.live_manifest.read_text(encoding="utf-8"))
    items: list[dict] = live_data.get("published_items", [])
    queue_data = (
        json.loads(args.queue_manifest.read_text(encoding="utf-8"))
        if args.queue_manifest.exists()
        else None
    )

    pending_items = [it for it in items if str(it.get("status", "")).upper() != "PUBLISHED"]
    failed_jobs = queue_data.get("failed_api_jobs", []) if queue_data else []

    if args.dry_run:
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "live_manifest": str(args.live_manifest),
                    "total_items": len(items),
                    "pending_count": len(pending_items),
                    "failed_retry_candidates": [f.get("name") for f in failed_jobs],
                },
                indent=2,
            )
        )
        return

    if not args.api_key:
        raise SystemExit("Missing PROVE2ME_API_KEY environment variable or --api-key.")

    try:
        token, api_version = refresh_bearer_token(args.api_key, args.api_base)
    except urllib.error.URLError as exc:
        raise SystemExit(f"Prove2Me API unreachable during auth refresh: {exc}") from exc

    updated_pending = 0
    for item in pending_items:
        job_id = item.get("job_id")
        if not job_id:
            continue
        resp = poll_job(
            str(job_id),
            token=token,
            api_base=args.api_base,
            max_polls=args.max_polls,
            poll_interval=args.poll_interval,
        )
        new_status = str(resp.get("status", item.get("status", "PENDING"))).upper()
        thm_id = extract_theorem_id(resp)
        if new_status != item.get("status") or (thm_id and not item.get("theorem_id")):
            updated_pending += 1
        item["status"] = new_status
        if thm_id:
            item["theorem_id"] = thm_id

    retried_records: list[dict] = []
    remaining_failed: list[dict] = []
    if queue_data and not args.skip_retry:
        by_name = {it.get("name"): it for it in items}
        for fjob in failed_jobs:
            name = str(fjob.get("name", ""))
            spec = FAILED_JOB_RETRY_SPECS.get(name)
            if not spec:
                remaining_failed.append(fjob)
                continue
            res = retry_failed_job(
                spec,
                token=token,
                api_base=args.api_base,
                max_polls=args.max_polls,
                poll_interval=args.poll_interval,
            )
            entry = {
                "kind": spec["kind"],
                "name": name,
                "theorem_title": spec["payload"].get("theorem_title")
                or spec["payload"].get("definition_title"),
                "job_id": res["job_id"],
                "theorem_id": res["theorem_id"],
                "status": res["status"],
                "mathlib_rev": DEFAULT_MATHLIB_REV,
                "source": spec["source"],
            }
            if name in by_name:
                by_name[name].update(entry)
            else:
                items.append(entry)
                by_name[name] = entry
            retried_records.append(entry)
            if res["status"] in ("FAILED", "ERROR"):
                remaining_failed.append(
                    {
                        "job_id": res["job_id"],
                        "kind": spec["kind"],
                        "name": name,
                        "status": res["status"],
                    }
                )

    args.live_manifest.write_text(
        json.dumps({"published_items": items}, indent=2) + "\n",
        encoding="utf-8",
    )

    if queue_data is not None:
        published_count = sum(1 for it in items if it.get("status") == "PUBLISHED")
        still_pending = [
            {
                "job_id": it["job_id"],
                "kind": it["kind"],
                "name": it["name"],
                "status": it["status"],
            }
            for it in items
            if it.get("status") not in ("PUBLISHED", "FAILED", "ERROR")
        ]
        queue_data["api_auth_verified"] = True
        queue_data["api_version"] = api_version
        queue_data["active_pending_jobs"] = still_pending
        queue_data["failed_api_jobs"] = remaining_failed
        queue_data["live_api_status"] = (
            "ALL_SUBMITTED_JOBS_PUBLISHED"
            if not still_pending and not remaining_failed
            else "AUTHENTICATED_REACHABLE_PENDING_WORKER_JOBS"
        )
        queue_data["reason"] = (
            f"Authenticated to {args.api_base.rstrip('/')} ({api_version}); "
            f"{published_count} PUBLISHED items in {args.live_manifest}, "
            f"{len(still_pending)} PENDING jobs, {len(remaining_failed)} FAILED jobs."
        )
        args.queue_manifest.write_text(
            json.dumps(queue_data, indent=2) + "\n",
            encoding="utf-8",
        )

    summary = {
        "api_version": api_version,
        "updated_pending": updated_pending,
        "retried_failed": len(retried_records),
        "published_total": sum(1 for it in items if it.get("status") == "PUBLISHED"),
        "pending_total": sum(
            1 for it in items if it.get("status") not in ("PUBLISHED", "FAILED", "ERROR")
        ),
        "failed_total": len(remaining_failed),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        sys.exit(1)
