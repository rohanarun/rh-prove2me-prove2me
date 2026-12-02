import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import prune_to_milestones as pruner
import upload_to_prove2me as uploader


def test_pruner_drops_thm_value_and_keeps_def_value_and_thm_type():
    raw = {
        "declarations": [
            {
                "name": "Project.BaseDef",
                "kind": "definition",
                "typeConstants": ["Init.Nat"],
                "valueConstants": ["Project.HelperDef"],
            },
            {
                "name": "Project.HelperDef",
                "kind": "definition",
                "typeConstants": ["Init.Nat"],
                "valueConstants": [],
            },
            {
                "name": "Project.MainThm",
                "kind": "theorem",
                "typeConstants": ["Project.BaseDef"],
                "valueConstants": ["Project.SecretLemma"],
            },
            {
                "name": "Project.SecretLemma",
                "kind": "theorem",
                "typeConstants": ["Init.Prop"],
                "valueConstants": [],
            },
            {
                "name": "Project.MainThm._proof_1",
                "kind": "theorem",
                "typeConstants": [],
                "valueConstants": [],
            },
        ]
    }
    pruned = pruner.prune_dag(raw, ["Project.MainThm"], ["Init.", "Lean.", "Mathlib."])
    ids = [m["id"] for m in pruned["milestones"]]
    assert ids == ["Project.BaseDef", "Project.HelperDef", "Project.MainThm"], ids
    by_id = {m["id"]: m for m in pruned["milestones"]}
    assert by_id["Project.MainThm"]["depends_on_type"] == ["Project.BaseDef"]
    assert by_id["Project.MainThm"]["depends_on_value_pruned"] == []
    assert by_id["Project.BaseDef"]["depends_on_value_pruned"] == ["Project.HelperDef"]


def test_topological_batches_order_leaves_before_dependents():
    milestones = [
        {"id": "Top", "depends_on_type": ["Mid"], "depends_on_value_pruned": []},
        {"id": "Mid", "depends_on_type": ["Leaf"], "depends_on_value_pruned": []},
        {"id": "Leaf", "depends_on_type": [], "depends_on_value_pruned": []},
    ]
    batches = uploader.topological_batches(milestones)
    assert batches == [["Leaf"], ["Mid"], ["Top"]], batches


if __name__ == "__main__":
    test_pruner_drops_thm_value_and_keeps_def_value_and_thm_type()
    test_topological_batches_order_leaves_before_dependents()
    print("ALL TESTS PASSED")
