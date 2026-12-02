import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_prune_and_upload_batches():
    raw = {
        "moduleCount": 2,
        "directImports": ["Init", "Mod.Core"],
        "declarations": [
            {
                "name": "Mod.Core.base_def",
                "kind": "definition",
                "typeConstants": ["Init.Nat"],
                "valueConstants": ["Init.Nat.zero"],
            },
            {
                "name": "Mod.Core.helper_thm",
                "kind": "theorem",
                "typeConstants": ["Mod.Core.base_def"],
                "valueConstants": ["Mathlib.Tactic.ring"],
            },
            {
                "name": "Mod.Core.main_thm",
                "kind": "theorem",
                "typeConstants": ["Mod.Core.helper_thm"],
                "valueConstants": ["Mod.Core.base_def"],
            },
            {
                "name": "Mod.Core.main_thm._proof_1",
                "kind": "theorem",
                "typeConstants": ["Mod.Core.base_def"],
                "valueConstants": [],
            },
        ],
    }

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        raw_path = tmp_path / "raw.json"
        pruned_path = tmp_path / "pruned.json"
        batches_path = tmp_path / "batches.json"
        raw_path.write_text(json.dumps(raw), encoding="utf-8")

        subprocess.run(
            [
                "python3",
                str(ROOT / "scripts/prune_to_milestones.py"),
                str(raw_path),
                str(pruned_path),
                "--target",
                "Mod.Core.main_thm",
            ],
            check=True,
        )
        pruned = json.loads(pruned_path.read_text(encoding="utf-8"))
        ids = [m["id"] for m in pruned["milestones"]]
        assert ids == [
            "Mod.Core.base_def",
            "Mod.Core.helper_thm",
            "Mod.Core.main_thm",
        ], f"unexpected ids: {ids}"

        by_id = {m["id"]: m for m in pruned["milestones"]}
        assert by_id["Mod.Core.main_thm"]["depends_on_type"] == ["Mod.Core.helper_thm"]
        assert by_id["Mod.Core.main_thm"]["depends_on_value_pruned"] == []

        subprocess.run(
            [
                "python3",
                str(ROOT / "scripts/upload_to_prove2me.py"),
                str(pruned_path),
                str(batches_path),
            ],
            check=True,
        )
        batches = json.loads(batches_path.read_text(encoding="utf-8"))["batches"]
        assert batches == [
            ["Mod.Core.base_def"],
            ["Mod.Core.helper_thm"],
            ["Mod.Core.main_thm"],
        ], f"unexpected batches: {batches}"


if __name__ == "__main__":
    test_prune_and_upload_batches()
    print("ALL_TESTS_PASSED")
