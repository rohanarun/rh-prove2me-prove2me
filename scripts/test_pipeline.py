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
        cards_path = tmp / "cards.json"
        raw_path.write_text(json.dumps(sample_raw), encoding="utf-8")

        subprocess.run(
            [
                "python3",
                str(PRUNE),
                str(raw_path),
                str(pruned_path),
                "--target",
                "RH.main_thm",
                "--target",
                "RH.missing_thm",
            ],
            check=True,
        )
        pruned = json.loads(pruned_path.read_text(encoding="utf-8"))
        assert pruned["missing_targets"] == ["RH.missing_thm"]
        ids = [m["id"] for m in pruned["milestones"]]
        assert ids == ["BSD.base_def", "BSD.helper_thm", "RH.main_thm"], f"Unexpected ids: {ids}"

        by_id = {m["id"]: m for m in pruned["milestones"]}
        assert by_id["BSD.helper_thm"]["depends_on_value_pruned"] == []
        assert by_id["RH.main_thm"]["depends_on_value_pruned"] == []
        assert by_id["RH.main_thm"]["depends_on_type"] == ["BSD.helper_thm"]
        assert by_id["BSD.helper_thm"]["depends_on_type"] == ["BSD.base_def"]

        subprocess.run(
            [
                "python3",
                str(UPLOAD),
                str(pruned_path),
                str(batches_path),
                "--cards-json",
                str(cards_path),
            ],
            check=True,
        )
        batches_data = json.loads(batches_path.read_text(encoding="utf-8"))
        assert batches_data["batches"] == [
            ["BSD.base_def"],
            ["BSD.helper_thm"],
            ["RH.main_thm"],
        ], f"Unexpected batches: {batches_data['batches']}"

        cards_data = json.loads(cards_path.read_text(encoding="utf-8"))
        assert cards_data["card_count"] == 3
        cards_by_id = {c["card_id"]: c for c in cards_data["cards"]}
        assert cards_by_id["BSD.base_def"]["batch_index"] == 0
        assert cards_by_id["BSD.helper_thm"]["batch_index"] == 1
        assert cards_by_id["RH.main_thm"]["batch_index"] == 2
        assert cards_by_id["RH.main_thm"]["prerequisite_batches"] == {"BSD.helper_thm": 1}


        align_out = tmp / "aligned.json"
        subprocess.run(
            [
                "python3",
                str(ROOT / "scripts" / "align_proofs.py"),
                str(align_out),
                "--proof",
                "p1",
                str(pruned_path),
                "--proof",
                "p2",
                str(pruned_path),
            ],
            check=True,
        )
        aligned_data = json.loads(align_out.read_text(encoding="utf-8"))
        assert aligned_data["aligned_group_count"] == 3
        assert all(g["proof_count"] == 2 for g in aligned_data["aligned_groups"])

        track_c_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_c_gu31_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert track_c_batches["batch_count"] == 4
        c_root_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_c_root_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert c_root_batches["batch_count"] == 3
        c_div_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_c_gu31_divisibility_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert c_div_batches["batch_count"] == 3
        c_kl_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_c_klingen_eisenstein_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert c_kl_batches["batch_count"] == 3
        c_fam_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_c_gu31_families_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert c_fam_batches["batch_count"] == 3
        b_root_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_b_root_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert b_root_batches["batch_count"] == 3
        kato_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_b_kato_divisibility_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert kato_batches["batch_count"] == 3
        cyc_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_b_su_cyclotomic_div_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert cyc_batches["batch_count"] == 3
        galois_batches = json.loads(
            (ROOT / "manifests" / "bsd_l0_modularity_galois_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert galois_batches["batch_count"] == 3
        heegner_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_a_heegner_points_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert heegner_batches["batch_count"] == 3
        derived_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_a_derived_l_value_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert derived_batches["batch_count"] == 3
        gz_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_a_gz_height_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert gz_batches["batch_count"] == 3
        koly_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_a_kolyvagin_descent_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert koly_batches["batch_count"] == 3
        a_root_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_a_root_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert a_root_batches["batch_count"] == 3
        gu22_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_b_gu22_eisenstein_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert gu22_batches["batch_count"] == 3
        twovar_batches = json.loads(
            (ROOT / "manifests" / "bsd_track_b_su_twovar_div_batches.json").read_text(
                encoding="utf-8"
            )
        )
        assert twovar_batches["batch_count"] == 3


        cmp_out = tmp / "cmp_all.json"
        subprocess.run(
            [
                "python3",
                str(ROOT / "scripts" / "compare_proof_dags.py"),
                str(cmp_out),
                "--proof",
                "a",
                str(pruned_path),
                "--proof",
                "b",
                str(pruned_path),
            ],
            check=True,
        )
        cmp_data = json.loads(cmp_out.read_text(encoding="utf-8"))
        assert cmp_data["proof_count"] == 2
        assert cmp_data["pairwise_node_jaccard"]["a__vs__b"] == 1.0

    print(
        f"ALL TESTS PASSED: live Init export ({len(init_export['declarations'])} decls), "
        f"prune_to_milestones.py, and upload_to_prove2me.py verified."
    )


if __name__ == "__main__":
    main()
