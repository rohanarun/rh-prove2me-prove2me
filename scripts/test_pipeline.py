#!/usr/bin/env python3
"""End-to-end verification of DAG extraction, pruning, and topological batching."""

import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTRACT = ROOT / "scripts" / "extract_dag.lean"
PRUNE = ROOT / "scripts" / "prune_to_milestones.py"
UPLOAD = ROOT / "scripts" / "upload_to_prove2me.py"


def main() -> None:
    # 1. Live Lean environment export on Init
    lean_run = subprocess.run(
        ["lean", "--run", str(EXTRACT), "Init"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert lean_run.returncode == 0, f"lean --run failed: {lean_run.stderr}"
    init_export = json.loads(lean_run.stdout)
    assert init_export["moduleCount"] > 0
    assert len(init_export["declarations"]) > 1000

    # 2. Pruning & topological batching on a proof graph with thm-value, def-value, and ._proof noise
    sample_raw = {
        "moduleCount": 2,
        "directImports": ["Init"],
        "declarations": [
            {
                "name": "Init.Prelude.something",
                "kind": "theorem",
                "typeConstants": [],
                "valueConstants": [],
            },
            {
                "name": "BSD.base_def",
                "kind": "definition",
                "typeConstants": [],
                "valueConstants": ["Init.Prelude.something"],
            },
            {
                "name": "BSD.helper_thm",
                "kind": "theorem",
                "typeConstants": ["BSD.base_def"],
                "valueConstants": ["BSD.secret_unused_proof_helper"],
            },
            {
                "name": "BSD.secret_unused_proof_helper",
                "kind": "theorem",
                "typeConstants": [],
                "valueConstants": [],
            },
            {
                "name": "BSD.helper_thm._proof_1",
                "kind": "theorem",
                "typeConstants": [],
                "valueConstants": [],
            },
            {
                "name": "RH.main_thm",
                "kind": "theorem",
                "typeConstants": ["BSD.helper_thm"],
                "valueConstants": ["BSD.base_def"],
            },
        ],
    }

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        raw_path = tmp / "raw.json"
        pruned_path = tmp / "pruned.json"
        batches_path = tmp / "batches.json"
        raw_path.write_text(json.dumps(sample_raw), encoding="utf-8")

        subprocess.run(
            [
                "python3",
                str(PRUNE),
                str(raw_path),
                str(pruned_path),
                "--target",
                "RH.main_thm",
            ],
            check=True,
        )
        pruned = json.loads(pruned_path.read_text(encoding="utf-8"))
        ids = [m["id"] for m in pruned["milestones"]]
        assert ids == ["BSD.base_def", "BSD.helper_thm", "RH.main_thm"], f"Unexpected ids: {ids}"

        by_id = {m["id"]: m for m in pruned["milestones"]}
        assert by_id["BSD.helper_thm"]["depends_on_value_pruned"] == []
        assert by_id["RH.main_thm"]["depends_on_value_pruned"] == []
        assert by_id["RH.main_thm"]["depends_on_type"] == ["BSD.helper_thm"]
        assert by_id["BSD.helper_thm"]["depends_on_type"] == ["BSD.base_def"]

        subprocess.run(
            ["python3", str(UPLOAD), str(pruned_path), str(batches_path)],
            check=True,
        )
        batches_data = json.loads(batches_path.read_text(encoding="utf-8"))
        assert batches_data["batches"] == [
            ["BSD.base_def"],
            ["BSD.helper_thm"],
            ["RH.main_thm"],
        ], f"Unexpected batches: {batches_data['batches']}"

    print(
        f"ALL TESTS PASSED: live Init export ({len(init_export['declarations'])} decls), "
        f"prune_to_milestones.py, and upload_to_prove2me.py verified."
    )


if __name__ == "__main__":
    main()
