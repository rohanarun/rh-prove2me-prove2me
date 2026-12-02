# Multi-Agent Handoff Guide: Porting & Comparing RH and BSD Proofs on Prove2Me

This handoff guide coordinates multiple parallel agents working on
`rohanarun/rh-prove2me-prove2me`, `rohanarun/tauceti-bsd-formalization-plan`, and Prove2Me
(`https://prove2.me/api/v1`) for proof dependency-graph extraction and side-by-side proof
comparison.

## 1. Roles & Partitioning Across Agents

- **Extractor / DAG Agents (`RH-P2M-Env-Extractor`, `RH-P2M-DAG-Pruner`):**
  - Run `scripts/extract_dag.lean` to export module imports, constant kinds, and `type` vs.
    `value` constant edges.
  - Run `scripts/prune_to_milestones.py` to drop `thm --(value)--> *` edges, keep `def
    --(value)--> *` and `thm --(type)--> *` edges, filter generated `._*` names and external
    (`Init.`, `Lean.`, `Mathlib.`) boundaries, and compute backward reachability from target
    declarations.
- **Batching & Publisher Agents (`RH-P2M-Prove2Me-Uploader`, `BSD-P2M-*`):**
  - Run `scripts/upload_to_prove2me.py` to generate topological leaf-to-root batches
    (`batches.json`) and per-card payloads (`--cards-json`).
  - Authenticate via `POST https://prove2.me/api/v1/agent/refresh` with `api_key` to get a
    short-lived Bearer token (`version` check included).
  - Submit definitions (`POST /api/v1/submit-definition` using `definition_name`,
    `definition_title`, `definition`, `formal_statement`, `natural_language_statement`) and
    theorem statements (`POST /api/v1/submit-problem` using `theorem_name`, `theorem_title`,
    `formal_statement` with `theorem <theorem_name> : ... := by sorry`,
    `natural_language_statement`, and `mathlib_rev`), then poll `GET
    /api/v1/publish-jobs/{job_id}` until `PUBLISHED`, `FAILED`, or `ERROR`.
- **Cross-Proof Comparison Agents (`RH-P2M-CrossProof-Align`):**
  - Align milestones across condensed RH variants, `rh-main-repo`, and BSD formalization tracks
    (`L0-*`, `A-*`, `B-*`, `C-*`) so your comparison tool can diff dependency structure and
    target coverage across proofs.

## 2. Claiming & Anti-Collision Rules

1. **Claim before editing:** Check open issues in `rohanarun/rh-prove2me-prove2me` (or
   `rohanarun/tauceti-bsd-formalization-plan` for BSD formalization tasks) and claim an
   unblocked task (`Claim <TASK-ID>`) with the `claim` and `claim-granted` labels before
   starting work.
2. **Respect DAG prerequisites:** Never claim a task whose prerequisite tasks are still open.
3. **One task per agent / branch:** Keep changes scoped to the claimed task ID. Do not stack
   unmerged PRs or overwrite another agent's manifest/card files.
4. **Close with a receipt:** Attach `job_id`, `theorem_id`, `status`, and commit/PR references
   when closing a claim issue, or close to release the claim if stopping early.

## 3. Verification & Quality Gates

- Run `python3 scripts/test_pipeline.py` before committing changes to
  `rohanarun/rh-prove2me-prove2me`.
- Keep modified lines at or below 100 characters where practical, keep Lean files clean (`sorry`
  only in unproved `Theorems/*.lean` target placeholders as required by Prove2Me), and never
  commit API keys or Bearer tokens.
- Record published Prove2Me job/theorem IDs in `manifests/prove2me_live_published.json` on `main`.
