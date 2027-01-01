"""Build the Maré deck lamp. Run in a fresh, background Blender process."""

import math
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector

if not bpy.app.background:
    raise RuntimeError(
        "Use blender --background --factory-startup --python art/lantern.py"
    )

OUT = Path(__file__).resolve().parent
RENDER = "--render-lamp" in sys.argv
LOW = "--low" in sys.argv
NAME = "DeckLampLow" if LOW else "DeckLamp"
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.film_transparent = True

# Flat enamel, shared by every piece. Four by two swatches on the export.
inks = ["173448", "E74321", "FF672B", "FFBA42", "FFF2C4", "357483", "9B2717", "081E2D"]
INK, RED, CORAL, HONEY, CREAM, TIDE, RUST, BLACK = range(8)


def rgb(code):
    return tuple(int(code[i : i + 2], 16) / 255 for i in (0, 2, 4))


verts, faces, colors = [], [], []


def face(indices, color):
    faces.append(indices)
    colors.append(color)


def sections(rings, color, bands=None):
    """Sweep closed profiles. Each successive ring has the same vertex count."""
    start = len(verts)
    n = len(rings[0])
    for ring in rings:
        verts.extend(ring)
    face(list(range(start, start + n))[::-1], color)
    for j in range(len(rings) - 1):
        for i in range(n):
            a = start + j * n + i
            b = start + j * n + (i + 1) % n
            face([a, b, b + n, a + n], bands.get(j, color) if bands else color)
    end = start + (len(rings) - 1) * n
    face(list(range(end, end + n)), color)


def turn(profile, color, n=24, bands=None, offset=(0, 0, 0), axis="Z"):
    if LOW:
        n = max(5, n // 2)
    rotation = (
        Matrix.Rotation(math.pi / 2, 3, "Y") if axis == "X" else Matrix.Identity(3)
    )

    def point(r, h, i):
        a = (i + 0.5) * math.tau / n
        return rotation @ Vector((r * math.cos(a), r * math.sin(a), h)) + Vector(offset)

    sections([[point(r, h, i) for i in range(n)] for r, h in profile], color, bands)


def tube(points, r, color, n=8, normal=(0, 1, 0)):
    if LOW:
        n = 6
    path = [Vector(p) for p in points]
    u = Vector(normal).normalized()
    rings = []
    for i, p in enumerate(path):
        tangent = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        v = tangent.cross(u).normalized()
        rings.append(
            [
                p
                + r * (math.cos(j * math.tau / n) * u + math.sin(j * math.tau / n) * v)
                for j in range(n)
            ]
        )
    sections(rings, color)


# Rubber foot, rolled rim and fuel reservoir. Dimensions here are in design units.
turn(
    [(0.213, 0), (0.229, 0.01), (0.229, 0.038), (0.218, 0.05)],
    INK,
    bands={0: BLACK, 2: TIDE},
)
turn(
    [
        (0.216, 0.037),
        (0.235, 0.048),
        (0.235, 0.067),
        (0.219, 0.078),
        (0.195, 0.147),
        (0.18, 0.16),
    ],
    RED,
    bands={0: RUST, 2: CORAL, 4: CORAL},
)
turn(
    [(0.181, 0.154), (0.202, 0.163), (0.202, 0.18), (0.19, 0.188)], INK, bands={2: TIDE}
)
turn([(0.185, 0.186), (0.19, 0.19), (0.19, 0.2), (0.18, 0.203)], HONEY)
# Refracting ridges leave dark seams across a pale central drum.
turn([(0.162, 0.197), (0.162, 0.507)], HONEY)
for j in range(6):
    z = 0.202 + j * 0.05
    turn(
        [(0.16, z), (0.172, z + 0.012), (0.174, z + 0.032), (0.162, z + 0.048)],
        CREAM,
        bands={0: HONEY, 2: HONEY},
    )
for j in range(6):
    a = math.tau * j / 6
    x, y = 0.184 * math.cos(a), 0.184 * math.sin(a)
    turn([(0.012, 0.194), (0.012, 0.515)], INK, n=8, offset=(x, y, 0))
turn(
    [(0.18, 0.502), (0.205, 0.509), (0.205, 0.529), (0.186, 0.537)],
    INK,
    bands={2: TIDE},
)
turn(
    [
        (0.204, 0.53),
        (0.234, 0.541),
        (0.234, 0.557),
        (0.213, 0.566),
        (0.139, 0.625),
        (0.115, 0.631),
    ],
    RED,
    bands={0: RUST, 2: CORAL, 4: CORAL},
)
turn([(0.103, 0.628), (0.103, 0.69)], BLACK)
for i in range(10):
    a = math.tau * i / 10
    turn(
        [(0.016, 0.626), (0.016, 0.695)],
        RED,
        6,
        offset=(0.104 * math.cos(a), 0.104 * math.sin(a), 0),
    )
turn(
    [(0.116, 0.68), (0.143, 0.693), (0.143, 0.708), (0.099, 0.73), (0.082, 0.732)],
    RED,
    bands={0: RUST, 2: CORAL},
)
turn([(0.056, 0.73), (0.056, 0.746), (0.045, 0.753)], HONEY, 16)
# Stamped brass clasp on the reservoir and rivets.
for side in (-1, 1):
    turn(
        [(0.012, 0.185), (0.012, 0.204), (0.007, 0.208)],
        HONEY,
        8,
        offset=(0, side * 0.065, 0.112),
        axis="X",
    )
# Bail pins and bushings
for side in (-1, 1):
    x = side * 0.204
    turn([(0.052, -0.043), (0.052, 0.043)], INK, 16, offset=(x, 0, 0.525), axis="X")
    turn(
        [(0.034, -0.012), (0.039, -0.008), (0.039, 0.008), (0.034, 0.012)],
        HONEY,
        16,
        offset=(side * 0.249, 0, 0.525),
        axis="X",
    )
    turn(
        [(0.017, -0.006), (0.017, 0.006)],
        RUST,
        10,
        offset=(side * 0.261, 0, 0.525),
        axis="X",
    )


def arch(t):
    return (0.233 * math.cos(t), 0, 0.67 + 0.27 * math.sin(t))


tube(
    [(0.226, 0, 0.525)]
    + [arch(i * math.pi / 16) for i in range(17)]
    + [(-0.226, 0, 0.525)],
    0.016,
    INK,
)
tube([arch(i * math.pi / 16) for i in range(6, 11)], 0.026, TIDE, 12)


# A painted diamond and ivory slit on the front enamel.
def badge(radius, y, color):
    sections(
        [
            [
                (
                    radius * math.cos(i * math.pi / 2),
                    d,
                    0.110 + radius * math.sin(i * math.pi / 2),
                )
                for i in range(4)
            ]
            for d in (y + 0.03, y)
        ],
        color,
    )


badge(0.038, -0.223, CREAM)
badge(0.022, -0.225, INK)
badge(0.011, -0.227, HONEY)

factor = 0.84 / max(p[2] for p in verts)
mesh = bpy.data.meshes.new(NAME)
mesh.from_pydata([tuple(factor * v for v in p) for p in verts], [], faces)
mesh.update()
assert not mesh.validate()
lamp = bpy.data.objects.new(NAME, mesh)
scene.collection.objects.link(lamp)
lamp.select_set(True)
bpy.context.view_layer.objects.active = lamp
# An intentionally shared, padded palette UV. Each face stays inside one tile.
uv = mesh.uv_layers.new(name="Palette")
for poly, k in zip(mesh.polygons, colors):
    for j, loop in enumerate(poly.loop_indices):
        a = math.tau * j / len(poly.loop_indices)
        uv.data[loop].uv = (
            (k % 4 + 0.5 + 0.22 * math.cos(a)) / 4,
            (k // 4 + 0.5 + 0.22 * math.sin(a)) / 2,
        )
palette = bpy.data.images.new("Enamel", width=128, height=64, alpha=False)
palette.pixels[:] = [
    v
    for y in range(64)
    for x in range(128)
    for v in (*rgb(inks[(y // 32) * 4 + x // 32]), 1)
]
palette.file_format = "PNG"
palette.pack()
material = bpy.data.materials.new("Enamel")
material.use_backface_culling = True
if bpy.app.version < (5, 0, 0):
    material.use_nodes = True
nodes = material.node_tree.nodes
bsdf = nodes.get("Principled BSDF")
bsdf.inputs["Roughness"].default_value = 0.36
tex = nodes.new("ShaderNodeTexImage")
tex.image = palette
tex.location = (-400, 300)
material.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
mesh.materials.append(material)
# Triangulate the planar end caps while keeping side quads editable.
bm = bmesh.new()
bm.from_mesh(mesh)
bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
bm.to_mesh(mesh)
bm.free()
mesh.update()
mesh.calc_loop_triangles()
print("Lamp", len(mesh.loop_triangles), "triangles", tuple(lamp.dimensions))
bpy.ops.export_scene.gltf(
    filepath=str(OUT / (NAME + ".glb")),
    use_selection=True,
    export_yup=True,
    export_animations=False,
    export_image_format="AUTO",
)
if "--save-source" in sys.argv:
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / (NAME + ".blend")), compress=True)

world = bpy.data.worlds.new("Coastal daylight")
scene.world = world
world.color = (0.35, 0.43, 0.58)


def aim(obj, point):
    obj.rotation_euler = (
        (Vector(point) - obj.location).to_track_quat("-Z", "Y").to_euler()
    )


def light(pos, power, size, color):
    bpy.ops.object.light_add(type="AREA", location=pos)
    ob = bpy.context.object
    ob.data.energy = power
    ob.data.size = size
    ob.data.color = color
    aim(ob, (0, 0, 0.4))


light((-1.6, -1.8, 2.8), 118, 1.45, (1, 0.9, 0.78))
light((1, 0.9, 1.5), 85, 1, (0.8, 0.93, 1))
light((1.6, -1.4, 0.3), 30, 1.8, (0.7, 0.8, 1))
bpy.ops.object.camera_add(location=(2.6, -5.2, 2.15))
cam = bpy.context.object
cam.data.type = "ORTHO"
cam.data.ortho_scale = 0.98
aim(cam, (0, 0, 0.408))
scene.camera = cam
scene.render.engine = "CYCLES"
scene.cycles.samples = 12
scene.cycles.use_denoising = True
scene.view_settings.view_transform = "Khronos PBR Neutral"
scene.render.resolution_x = scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
if RENDER:
    scene.render.filepath = str(OUT / ("low.png" if LOW else "lamp.png"))
    bpy.ops.render.render(write_still=True)
