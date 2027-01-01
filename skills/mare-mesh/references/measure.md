# GLB checks and import scale

Use a self-contained binary glTF 2.0 with exactly a JSON and a BIN chunk. The reader uses the Python standard library. It never loads a URL, opens a sidecar texture or edits a file. Run it only on manageable exports from a trusted workflow.

## Run

From this skill's directory, run `python scripts/inspect_glb.py PATH --json`. Add `--limit 5000` for a stricter project cap. Use `--height 3` to check a single mesh against three studs. Height tolerance is 1% or 0.001 stud, whichever is greater. For a floor pivot, add `--grounded` to require local minimum Y within 0.001 stud of zero. Without this option, the base is informational. Ground contact area, stability and world placement still need a visual check. Use Python 3.10 or later.

| Exit | Meaning | Next check |
| --- | --- | --- |
| 0 | Measured gates passed | Read warnings and inspect the asset visually |
| 1 | Budget, height, base or zero-area triangle failed | Fix the source, export again and repeat |
| 2 | File, feature, argument or internal inspection limit unsupported | Read the error, export a plain static copy or use a full validator |

The reader counts triangle lists across primitives of each mesh definition. A repeated node does not multiply the count. It checks index bounds and stream lengths, reads positions from referenced vertices, and reports XYZ dimensions plus bottom Y relative to the mesh origin. It flags absent normals or UV0, non-unit normals, zero extent and multiple assigned materials. Bounds are mesh-local. With non-identity node transforms the tool warns and refuses height and base assertions. It does not perform a world-space assembly measurement.

## Scale

The [Studio importer update](https://devforum.roblox.com/t/more-control-over-importer-custom-scale-factor-and-updated-unit-conversions/4644371) gives 25 studs per 7 metres. For metre-authored geometry, select Meter with Scale Factor 1. An 84 cm object should measure 3 studs. If a reimport differs, inspect source unit, node transforms and the importer's scale before resizing the source. Check a matching 3-stud Part. For art deliberately authored in studs, choose the matching importer settings and skip metre-based height assertions.

## Limits

- The [general mesh specification](https://create.roblox.com/docs/art/modeling/specifications) lists 20,000 triangles per individual mesh. This tool uses that ceiling by default. It does not assess avatar category requirements. A project may need a much smaller budget.
- Supports float32 VEC3 positions and normals, float32 VEC2 UV0, optional unsigned indices, interleaving and offsets. Use a plain static export without sparse data, skins, morphs, animation, external images, required extensions or compressed primitives.
- Guardrails are 128 MiB per file, 4,096 mesh definitions and one million total records across inspected streams. These are local reader limits.
- File conformance, watertightness, winding, UV overlap, texture fidelity, sockets, collision, runtime cost and importer acceptance need separate checks. Use [Khronos glTF Validator](https://github.com/KhronosGroup/glTF-Validator), source mesh inspection and a Studio comparison.
