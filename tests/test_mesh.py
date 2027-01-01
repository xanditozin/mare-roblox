"""Use tiny real buffers so metadata can't conceal the wrong geometry."""

import json
import math
import struct
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "skills" / "mare-mesh" / "scripts" / "inspect_glb.py"
sys.path.insert(0, str(TOOL.parent))
import inspect_glb as glb


def triangle(delta=0, ids=(0, 1, 2), edit=None):
    vertices = [(0, delta, 0), (1, 0.84 + delta, 0), (0, delta, 1)]
    data = b"".join(struct.pack("<3fI", *point, 0) for point in vertices) + bytes(ids)
    doc = {
        "asset": {"version": "2.0"},
        "buffers": [{"byteLength": len(data)}],
        "bufferViews": [
            {"buffer": 0, "byteLength": 48, "byteStride": 16},
            {"buffer": 0, "byteOffset": 48, "byteLength": len(ids)},
        ],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
        "nodes": [{"mesh": 0}],
        "accessors": [
            {
                "bufferView": 0,
                "componentType": 5126,
                "type": "VEC3",
                "count": 3,
                "min": [0, 0, 0],
                "max": [1, 1000, 1],
            },
            {
                "bufferView": 1,
                "componentType": 5121,
                "type": "SCALAR",
                "count": len(ids),
            },
        ],
    }
    if edit:
        edit(doc)
    txt = json.dumps(doc).encode()
    txt += b" " * (-len(txt) % 4)
    data += b"\0" * (-len(data) % 4)
    return (
        struct.pack(
            "<4sIII4s", b"glTF", 2, 28 + len(txt) + len(data), len(txt), b"JSON"
        )
        + txt
        + struct.pack("<I4s", len(data), b"BIN\0")
        + data
    )


class Geometry(unittest.TestCase):
    def test_mesh_local_scale_from_bytes(self):
        report = glb.inspect(triangle(), height=3, grounded=True)
        self.assertFalse(report["errors"])
        self.assertEqual(report["meshes"][0]["size_studs"][1], 3)
        self.assertEqual(len(report["warnings"]), 2)

    def test_grounding_is_opt_in(self):
        floating = triangle(delta=0.28)
        self.assertFalse(glb.inspect(floating, height=3)["errors"])
        self.assertTrue(glb.inspect(floating, height=3, grounded=True)["errors"])
        self.assertTrue(glb.inspect(triangle(delta=-0.28), grounded=True)["errors"])

    def test_budget_across_primitives(self):
        def repeat(d):
            d["meshes"][0]["primitives"] *= 2

        result = glb.inspect(triangle(edit=repeat), limit=1)
        self.assertEqual(result["meshes"][0]["triangles"], 2)
        self.assertTrue(result["errors"])

    def test_nonindexed(self):
        raw = triangle(edit=lambda d: d["meshes"][0]["primitives"][0].pop("indices"))
        self.assertEqual(glb.inspect(raw)["meshes"][0]["triangles"], 1)

    def test_bad_geometry(self):
        self.assertTrue(glb.inspect(triangle(ids=(0, 1, 1)))["errors"])
        self.assertTrue(glb.inspect(triangle(), height=1)["errors"])
        for file in (
            triangle(ids=(0, 1, 4)),
            triangle(ids=(0, 1)),
            triangle(delta=math.inf),
            triangle(delta=math.nan),
            triangle()[:-1],
            b"broken",
        ):
            with self.assertRaises(glb.Invalid):
                glb.inspect(file)

    def test_unsupported(self):
        for edit in (
            lambda d: d["accessors"][0].update(count=10**10),
            lambda d: d["bufferViews"][0].update(byteLength=15),
            lambda d: d["buffers"][0].update(uri="missing.bin"),
            lambda d: d.update(images=[{"uri": "missing.png"}]),
            lambda d: d["meshes"][0]["primitives"][0].update(mode=1),
            lambda d: d.update(animations=[{}]),
        ):
            with self.assertRaises(glb.Invalid):
                glb.inspect(triangle(edit=edit))

    def test_local_only(self):
        raw = triangle(edit=lambda d: d["nodes"][0].update(scale=[2, 2, 2]))
        self.assertGreater(len(glb.inspect(raw)["warnings"]), 2)
        with self.assertRaises(glb.Invalid):
            glb.inspect(raw, height=3)
        with self.assertRaises(glb.Invalid):
            glb.inspect(raw, grounded=True)

    def test_released_models(self):
        for stem, total in [("DeckLamp", 4308), ("DeckLampLow", 2280)]:
            r = glb.inspect(
                (ROOT / "art" / f"{stem}.glb").read_bytes(), height=3, grounded=True
            )
            self.assertEqual(r["warnings"] + r["errors"], [])
            self.assertEqual(len(r["meshes"]), 1)
            self.assertEqual(r["meshes"][0]["materials"], 1)
            self.assertEqual(r["meshes"][0]["triangles"], total)

    def test_cli_exit_codes(self):
        for file, cap, exit_code in (
            ("DeckLamp", 5000, 0),
            ("DeckLamp", 4000, 1),
            ("DeckLampLow", 4000, 0),
            ("absent", 4000, 2),
        ):
            result = subprocess.run(
                [
                    sys.executable,
                    str(TOOL),
                    str(ROOT / "art" / f"{file}.glb"),
                    "--limit",
                    str(cap),
                    "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, exit_code)
            self.assertEqual(bool(json.loads(result.stdout)["errors"]), bool(exit_code))
