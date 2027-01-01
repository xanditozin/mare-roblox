"""Inspect static, self-contained GLB exports before Studio import. Python 3.10+."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from struct import Struct, unpack_from
from struct import error as StructError

STUDS_PER_METRE = 25 / 7
LIMIT = 20_000
MAX_BYTES = 128 * 1024 * 1024
MAX_ENTRIES = 1_000_000


class Invalid(ValueError):
    """Malformed input or a feature outside this small static-mesh reader."""


def check(ok, message):
    if not ok:
        raise Invalid(message)


def natural(n):
    check(type(n) is int and n >= 0, "Expected a non-negative integer")
    return n


def item(seq, index):
    check(isinstance(seq, list) and natural(index) < len(seq), "Index out of range")
    return seq[index]


def chunks(data):
    check(12 <= len(data) <= MAX_BYTES, "Expected a GLB up to 128 MiB")
    magic, version, length = unpack_from("<4sII", data)
    check(
        (magic, version, length) == (b"glTF", 2, len(data)),
        "Invalid GLB 2 header or length",
    )
    offset = 12
    pieces = []
    for expected in (b"JSON", b"BIN\0"):
        size, tag = unpack_from("<I4s", data, offset)
        offset += 8
        check(
            tag == expected and size % 4 == 0 and offset + size <= length,
            "Expected aligned JSON and BIN chunks",
        )
        pieces.append(memoryview(data)[offset : offset + size])
        offset += size
    check(offset == length, "Extra chunks are unsupported")
    doc = json.loads(bytes(pieces[0]).decode("utf8"))
    check(doc["asset"]["version"] == "2.0", "Expected glTF 2.0")
    check(
        not doc.get("extensionsRequired"),
        "Re-export without required extensions or compression",
    )
    check(
        len(doc["buffers"]) == 1 and "uri" not in doc["buffers"][0], "Embed one buffer"
    )
    size = natural(doc["buffers"][0]["byteLength"])
    check(0 <= len(pieces[1]) - size <= 3, "Unexpected BIN size")
    check(all("uri" not in im for im in doc.get("images", [])), "Embed textures")
    check(
        not doc.get("skins") and not doc.get("animations"),
        "Use a static mesh without skinning or animation",
    )
    return doc, pieces[1][:size]


def rows(doc, buf, index, kind, components, budget):
    a = item(doc["accessors"], index)
    check(
        "sparse" not in a and not a.get("normalized"),
        "Sparse or normalized streams unsupported",
    )
    check(
        a["type"] == kind and a["componentType"] in components,
        f"Unexpected {kind} encoding",
    )
    fmt = {5121: "B", 5123: "H", 5125: "I", 5126: "f"}[a["componentType"]]
    record = Struct("<" + fmt * {"VEC3": 3, "VEC2": 2, "SCALAR": 1}[kind])
    view = item(doc["bufferViews"], a["bufferView"])
    check(
        view["buffer"] == 0 and not view.get("extensions"),
        "Use an uncompressed embedded buffer",
    )
    start = natural(view.get("byteOffset", 0))
    size = natural(view["byteLength"])
    stride = natural(view.get("byteStride", record.size))
    skip = natural(a.get("byteOffset", 0))
    count = natural(a["count"])
    budget[0] -= count
    check(count > 0 and budget[0] >= 0, "Empty accessor or inspection limit exceeded")
    check(
        record.size <= stride <= 252
        and start + size <= len(buf)
        and skip + (count - 1) * stride + record.size <= size,
        "Accessor exceeds its buffer view",
    )
    for i in range(count):
        row = record.unpack_from(buf, start + skip + i * stride)
        check(all(math.isfinite(v) for v in row), "NaN or infinity in vertex data")
        yield row


def flat_area(a, b, c):
    x, y, z = (v - u for u, v in zip(a, b))
    p, q, r = (v - u for u, v in zip(a, c))
    return (y * r - z * q) ** 2 + (z * p - x * r) ** 2 + (x * q - y * p) ** 2 == 0


def inspect(data, limit=LIMIT, height=None, grounded=False):
    """Count actual triangle lists. Dimensions are mesh-local, before node transforms."""
    check(
        type(limit) is int and 1 <= limit <= LIMIT, "Triangle budget must be 1 to 20000"
    )
    check(
        height is None or (math.isfinite(height) and height > 0),
        "Expected positive height in studs",
    )
    doc, buf = chunks(data)
    errors, warnings, meshes = [], [], []
    budget = [MAX_ENTRIES]
    check(0 < len(doc["meshes"]) <= 4096, "Missing meshes or too many meshes")
    check(
        (height is None and not grounded) or len(doc["meshes"]) == 1,
        "Size and base checks require a single mesh",
    )
    for node in doc.get("nodes", []):
        if (
            "matrix" in node
            or node.get("scale", [1] * 3) != [1] * 3
            or node.get("rotation", [0, 0, 0, 1]) != [0, 0, 0, 1]
            or node.get("translation", [0] * 3) != [0] * 3
        ):
            message = "Node transforms present. Apply transforms for a local size and pivot check."
            if height is not None or grounded:
                raise Invalid(message)
            warnings.append(message)
            break
    for k, mesh in enumerate(doc["meshes"]):
        name = mesh.get("name") or f"mesh[{k}]"
        check(isinstance(name, str), "Bad mesh name")
        count = collapsed = 0
        low = [math.inf] * 3
        high = [-math.inf] * 3
        materials = set()
        check(mesh["primitives"], "Mesh has no primitives")
        for prim in mesh["primitives"]:
            check(
                prim.get("mode", 4) == 4
                and not prim.get("targets")
                and not prim.get("extensions"),
                "Export plain TRIANGLES without morph targets or compression",
            )
            attrs = prim["attributes"]
            points = list(rows(doc, buf, attrs["POSITION"], "VEC3", [5126], budget))
            for channel, kind in (("NORMAL", "VEC3"), ("TEXCOORD_0", "VEC2")):
                if channel not in attrs:
                    warnings.append(f"{name} lacks {channel}")
                    continue
                stream = rows(doc, buf, attrs[channel], kind, [5126], budget)
                total = 0
                bad_normals = 0
                for row in stream:
                    total += 1
                    if channel == "NORMAL" and abs(math.hypot(*row) - 1) > 0.01:
                        bad_normals += 1
                check(total == len(points), f"{channel} length mismatch")
                if bad_normals:
                    warnings.append(f"{name} has {bad_normals} non-unit normals")
            ids = range(len(points))
            if "indices" in prim:
                ids = [
                    r[0]
                    for r in rows(
                        doc, buf, prim["indices"], "SCALAR", [5121, 5123, 5125], budget
                    )
                ]
            check(
                len(ids) % 3 == 0 and max(ids) < len(points),
                "Incomplete or out-of-range triangle indices",
            )
            for j in ids:
                for ax, v in enumerate(points[j]):
                    low[ax] = min(low[ax], v)
                    high[ax] = max(high[ax], v)
            count += len(ids) // 3
            collapsed += sum(
                flat_area(*(points[j] for j in ids[i : i + 3]))
                for i in range(0, len(ids), 3)
            )
            if "material" in prim:
                item(doc.get("materials", []), prim["material"])
                materials.add(prim["material"])
        dimensions = [(b - a) * STUDS_PER_METRE for a, b in zip(low, high)]
        if count > limit:
            errors.append(
                f"{name} has {count} triangles, above {limit}. Simplify the silhouette at play distance."
            )
        if collapsed:
            errors.append(
                f"{name} has {collapsed} zero-area triangles. Clean the source mesh."
            )
        if min(dimensions) == 0:
            warnings.append(f"{name} has a zero extent. Check thickness.")
        if height is not None and abs(dimensions[1] - height) > max(
            0.001, height * 0.01
        ):
            errors.append(
                f"{name} height {dimensions[1]:.4f} studs differs from {height:g}. Check units and scale."
            )
        if grounded and abs(low[1] * STUDS_PER_METRE) > 0.001:
            errors.append(
                f"{name} base Y is {low[1] * STUDS_PER_METRE:.4f} studs. Place the foot at the local origin."
            )
        if len(materials) > 1:
            warnings.append(
                f"{name} uses {len(materials)} materials. Check importer splits."
            )
        meshes.append(
            {
                "name": name,
                "triangles": count,
                "materials": len(materials),
                "size_studs": [round(v, 5) for v in dimensions],
                "base_y_studs": round(low[1] * STUDS_PER_METRE, 5),
            }
        )
    return {
        "meshes": meshes,
        "errors": errors,
        "warnings": list(dict.fromkeys(warnings)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument(
        "--limit", type=int, default=LIMIT, help="Triangle budget per mesh"
    )
    parser.add_argument(
        "--height",
        type=float,
        help="Expected single-mesh height in studs (1%% tolerance, floor 0.001)",
    )
    parser.add_argument(
        "--grounded",
        action="store_true",
        help="Require local base Y at zero (0.001 stud tolerance)",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        with args.path.open("rb") as f:
            result = inspect(
                f.read(MAX_BYTES + 1), args.limit, args.height, args.grounded
            )
        code = int(bool(result["errors"]))
    except (
        OSError,
        ValueError,
        TypeError,
        IndexError,
        KeyError,
        AttributeError,
        StructError,
        RecursionError,
        OverflowError,
    ) as e:
        result = {
            "meshes": [],
            "errors": [f"Invalid or unsupported input ({e})"],
            "warnings": [],
        }
        code = 2
    if args.json:
        print(json.dumps(result, ensure_ascii=True))
    else:
        for m in result["meshes"]:
            print(
                f"{m['name']!a}  {m['triangles']} tris  {m['materials']} materials  XYZ {m['size_studs']} studs  base Y {m['base_y_studs']}"
            )
        for kind in ("warnings", "errors"):
            for line in result[kind]:
                print(kind.upper(), ascii(line), file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
