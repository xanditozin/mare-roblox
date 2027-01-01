---
name: mare-mesh
description: "Build or inspect static Roblox props in Blender, check GLB geometry and scale, and prepare a Studio import. Includes a local Python preflight for uncompressed GLBs."
---

# From footprint to first import

Record the support surface, intended dimensions in studs, forward direction, pivot, nearest and typical viewing distances, and whether anything moves. Clarify only a missing dimension that materially changes the result. For an existing kit, measure a shipped neighbour. Preserve the original file.

## Shape before finish

- Read two views or draw a front and side profile. Identify the largest mass, an opening and the bit a player touches. Check a solid silhouette at the actual play distance. If a handle disappears, widen its negative space before adding bevels.
- Block out the footprint and pivot against an avatar. A gate pivots at the hinge, a lamp at the foot. For moving parts, rotate through the entire travel and inspect clearances. Separate the cheap collision proxy from the render mesh.
- Spend geometry on contours and moving interfaces. Compare one bevel segment against two at play scale. Check outward normals, volume, closed boundaries, zero-area faces, duplicates and edge continuity on the working mesh. Keep deformation loops if the asset will bend.
- For unique bakes, unwrap with padding and inspect a checker. For flat shared colors, document intentionally stacked palette islands and keep them away from tile boundaries. Use sRGB for color, data space for roughness, metallic and normal maps. Bake unsupported shader effects. Inspect the result under flat and grazing light.
- Apply intended rotation and scale on an export copy. Export selected objects only, with named materials, embedded images and glTF Y up. Use a separate file for unrelated animation. Keep editable source and note all external licenses.

## Inspect the actual file

Resolve `scripts/inspect_glb.py` relative to this skill. With Python 3.10+ run `python scripts/inspect_glb.py model.glb --limit 5000 --height 3 --grounded --json` from this directory, replacing the example targets. Use --grounded only for a foot pivot. Omit both height and ground checks for assemblies. Report exit 0 with warnings, 1 for a measured failure, or 2 for an unsupported file or argument. Read [the measurement notes](references/measure.md) before diagnosing transforms, compression, or import mismatches.

Reopen the exported file in a clean viewer. In an authorized scratch place, compare the bounding box against a known Part, check the pivot, collision and orientation, and look at oblique and distant views. Leave any asset upload to the requested publishing workflow. A local file check cannot establish Studio appearance. Return measurements with units, counts per mesh, the main visual compromise and untested checks.
