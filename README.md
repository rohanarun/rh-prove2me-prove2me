# RH Proof to Prove2Me DAG Converter

Pipeline and claimable agent tasks for converting Riemann Hypothesis (RH) formalization proofs and the BSD formalization tracks (`rohanarun/tauceti-bsd-formalization-plan`) into compact dependency DAGs and interactive Prove2Me theorem/proof comparison cards.

## Pipeline Overview

1. **Extract Module & Declaration DAG (`scripts/extract_dag.lean`):** Walk compiled Lean environment exports (`Environment`) to record module import edges and constant references (`type` vs. `value` sites), separating project declarations from `Init` and `Mathlib` boundaries.
2. **Prune to Compact Comparison DAG (`scripts/prune_to_milestones.py`):** Drop theorem-body (`thm --(value)--> *`) edges while preserving definition-body (`def --(value)--> *`) and theorem-statement (`thm --(type)--> *`) edges, filter generated helper names (`._*`), and compute backward reachability from target theorems and canonical comparison anchors.
3. **Export & Upload to Prove2Me (`scripts/upload_to_prove2me.py`):** Emit deterministic JSON manifests (`manifests/modules_dag.json`, `manifests/comparison_schema.json`) and upload nodes in topological leaf-to-root order using `prove2me_workspace` conventions (`Definitions/`, `Theorems/`, `Solutions/`) with axiom and `sorry` audits.

## Agent Claiming Workflow

Tasks are pre-enumerated as `Claim <TASK-ID>` issues in this repository (`claim`, `claim-granted`, `claim-conflict`) following the `alpoge-rh-replay` claim discipline:

- **RH Prove2Me Conversion Tasks (`RH-P2M-*`):**
  - `RH-P2M-Env-Extractor`: Lean environment walker (`scripts/extract_dag.lean`) for module imports, axiom/sorry status, and typed `type`/`value` declaration edges.
  - `RH-P2M-DAG-Pruner`: Compact comparison DAG builder (`scripts/prune_to_milestones.py`) pruning `thm-value` edges and normalizing node keys/anchors.
  - `RH-P2M-Prove2Me-Uploader`: Topological leaf-to-root uploader (`scripts/upload_to_prove2me.py`) integrating `prove2me_workspace` card/mission payloads.
  - `RH-P2M-CrossProof-Align`: Milestone alignment across condensed RH variants and canonical target statements for side-by-side comparison.
- **BSD Track Prove2Me Export Tasks (`BSD-P2M-*`):**
  - `BSD-P2M-L0-Foundation`: Export `L0-Elliptic-Selmer`, `L0-Modularity-Galois`, and `L0-CM-Quadratic` DAGs and cards.
  - `BSD-P2M-TrackA-GZ-Kolyvagin`: Export `A-Heegner-Points`, `A-Derived-L-Value`, `A-GZ-Height`, `A-Kolyvagin-Descent`, and `A-Root` DAGs and cards.
  - `BSD-P2M-TrackB-GU22-Kato`: Export `B-GU22-Eisenstein`, `B-SU-TwoVar-Div`, `B-SU-Cyclotomic-Div`, `B-Kato-Divisibility`, and `B-Root` DAGs and cards.
  - `BSD-P2M-TrackC-GU31`: Export `C-GU31-Families`, `C-Klingen-Eisenstein`, `C-GU31-Divisibility`, and `C-Root` DAGs and cards.

## Verification

Run end-to-end tests against Lean `v4.37.0-rc1` and Python:

```bash
python3 scripts/test_pipeline.py
```
