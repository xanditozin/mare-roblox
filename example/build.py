"""Build the editable Farol do Sal place using Python 3.10+ and no packages."""

import itertools
import math
import random
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MATERIALS = {
    "brick": 848,
    "wood": 512,
    "boards": 528,
    "metal": 1088,
    "cloth": 1312,
    "light": 288,
    "rock": 800,
    "stone": 820,
    "paint": 816,
    "grass": 1280,
    "sand": 1296,
    "ice": 1536,
}
NAVY = "18384B"
DARK = "372A32"
GOLD = "FFAE37"
PAPER = "FFF1CB"
RED = "D7462D"
BLUE = "237491"
FOAM = "BBF1DF"
WOOD = "995433"
SEA = "258FA7"


def rgb(hexcode):
    return [int(hexcode[i : i + 2], 16) / 255 for i in (0, 2, 4)]


def prop(parent, kind, name, value):
    tag = ET.SubElement(parent.find("Properties"), kind, name=name)
    if kind in ("Vector3", "Color3", "CoordinateFrame"):
        keys = (
            "RGB"
            if kind == "Color3"
            else ["X", "Y", "Z"] + [f"R{i}{j}" for i in range(3) for j in range(3)]
        )
        for key, v in zip(keys, value):
            ET.SubElement(tag, key).text = f"{v:.7g}"
    else:
        tag.text = str(value).lower() if kind == "bool" else str(value)


def angles(x, y, z):
    a, b, c = map(math.radians, (x, y, z))
    sx, sy, sz = map(math.sin, (a, b, c))
    cx, cy, cz = map(math.cos, (a, b, c))
    return [
        cy * cz + sy * sx * sz,
        -cy * sz + sy * sx * cz,
        sy * cx,
        cx * sz,
        cx * cz,
        -sx,
        -sy * cz + cy * sx * sz,
        sy * sz + cy * sx * cz,
        cy * cx,
    ]


class Place:
    def __init__(self):
        self.refs = itertools.count()
        self.doc = ET.Element("roblox", version="4")
        self.space = self.add(self.doc, "Workspace")
        prop(self.space, "bool", "StreamingEnabled", False)
        camera = self.add(self.space, "Camera")
        prop(self.space, "Ref", "CurrentCamera", camera.get("referent"))
        prop(camera, "CoordinateFrame", "CFrame", [0, 11, 26, *angles(-11, 0, 0)])
        prop(camera, "CoordinateFrame", "Focus", [0, 5, -5, *angles(0, 0, 0)])
        prop(camera, "float", "FieldOfView", 70)
        self.rng = random.Random(418)
        self.scenery = self.add(self.space, "Model", "Restinga")

    def add(self, root, kind, name=None):
        obj = ET.SubElement(
            root, "Item", {"class": kind, "referent": f"RBX{next(self.refs)}"}
        )
        ET.SubElement(obj, "Properties")
        prop(obj, "string", "Name", name or kind)
        return obj

    def part(
        self,
        group,
        name,
        pos,
        size,
        color,
        material="wood",
        rotation=(0, 0, 0),
        shape=1,
        solid=False,
        kind="Part",
    ):
        obj = self.add(group, kind, name)
        prop(obj, "Vector3", "size", size)
        prop(obj, "CoordinateFrame", "CFrame", [*pos, *angles(*rotation)])
        prop(obj, "Color3uint8", "Color3uint8", int("FF" + color, 16))
        prop(obj, "token", "Material", MATERIALS[material])
        prop(obj, "bool", "Anchored", True)
        prop(obj, "bool", "CanCollide", solid)
        prop(obj, "bool", "CanTouch", False)
        prop(obj, "token", "shape", shape)
        prop(obj, "token", "TopSurface", 0)
        prop(obj, "token", "BottomSurface", 0)
        return obj

    def drum(self, group, name, pos, h, d, color, mat="metal", solid=False):
        return self.part(group, name, pos, (h, d, d), color, mat, (0, 0, 90), 2, solid)

    def pier(self):
        group = self.add(self.scenery, "Model", "Cais")
        p = self.part
        p(group, "Deck", (0, -0.65, 5), (44, 0.8, 22), DARK, solid=True)
        for i in range(28):
            x = (i - 13.5) * 1.56
            p(
                group,
                "Plank",
                (x, -0.13, 5),
                (1.535, 0.26, 22),
                self.rng.choice(["B97244", "BD784A", "B06940", "C07E51"]),
                "boards",
                solid=True,
            )
            if i % 3 == 0:
                for z in (-4, 13):
                    self.drum(group, "Pin", (x, 0, z), 0.035, 0.16, DARK)
        for x in (-21, 21):
            for z in (-5, 2, 9, 15):
                self.drum(group, "Pile", (x, -1.7, z), 8, 1.25, WOOD, "wood", True)
                self.drum(group, "Cap", (x, 2.3, z), 0.18, 1.4, NAVY)
                for y in (1.35, 1.65):
                    self.drum(group, "Rope", (x, y, z), 0.25, 1.37, PAPER, "cloth")
            for y in (0.5, 1.8):
                p(group, "Rail", (x, y, 5), (0.36, 0.27, 20), WOOD, solid=True)
        for z in (-5.65, 15.5):
            p(group, "Cross rail", (0, 1.15, z), (42, 0.45, 0.5), WOOD, solid=True)
            for x in range(-18, 19, 6):
                p(group, "Post", (x, 0.78, z), (0.55, 1.9, 0.55), NAVY, solid=True)
        spawn = p(
            self.space,
            "Arrival",
            (0, 0.04, 8),
            (6, 0.08, 3),
            WOOD,
            kind="SpawnLocation",
        )
        prop(spawn, "float", "Transparency", 1)
        prop(spawn, "int", "Duration", 0)
        prop(spawn, "bool", "Neutral", True)
        for x in range(-20, 21, 5):
            self.drum(group, "Brace", (x, -2.3, 15), 4.2, 1.2, WOOD, "wood")
            self.drum(group, "Waterline", (x, -3.47, 15), 0.13, 1.94, FOAM, "ice")
        for x in (-18, 18):
            for z in (10, 12.5):
                self.drum(group, "Barrel", (x, 1.35, z), 2.7, 2.3, WOOD, "wood", True)
                for y in (0.35, 2.32):
                    self.drum(group, "Hoop", (x, y, z), 0.24, 2.38, NAVY)
                self.drum(group, "Lid", (x, 2.7, z), 0.1, 2.18, "D5985A", "wood")

    def signals(self):
        posts = self.add(self.space, "Folder", "Signals")
        for i, x in enumerate((-13.5, -4.5, 4.5, 13.5), 1):
            g = self.add(posts, "Model", str(i))
            self.drum(g, "Foot", (x, 0.2, 0), 0.4, 3, NAVY, "metal", True)
            self.drum(g, "Column", (x, 1.49, 0), 2.4, 2.42, RED, "metal", True)
            self.drum(g, "Stripe", (x, 1.9, 0), 0.43, 2.48, PAPER, "metal")
            self.drum(g, "Collar", (x, 2.68, 0), 0.28, 2.85, NAVY)
            self.drum(g, "Brass", (x, 2.91, 0), 0.18, 2.5, GOLD)
            self.drum(g, "Lens", (x, 4.05, 0), 2.12, 2.22, "304F62", "metal", True)
            for y in (3.42, 4.68):
                self.drum(g, "Rib", (x, y, 0), 0.085, 2.28, GOLD)
            for dx in (-0.88, 0.88):
                for dz in (-0.78, 0.78):
                    self.drum(g, "Rod", (x + dx, 4.06, dz), 2.2, 0.16, NAVY)
            for y, h, d, c in (
                (5.18, 0.23, 2.75, NAVY),
                (5.43, 0.31, 3, RED),
                (5.71, 0.32, 2.35, RED),
                (5.94, 0.19, 1.75, NAVY),
                (6.16, 0.28, 1.32, GOLD),
            ):
                self.drum(g, "Top", (x, y, 0), h, d, c)
            self.part(
                g, "Lever", (x, 1.4, 1.42), (0.42, 1.74, 0.4), GOLD, "metal", (0, 0, 58)
            )
            self.part(
                g, "Pin", (x, 1.4, 1.28), (0.66, 0.66, 0.66), NAVY, "metal", shape=0
            )
            # Number plates remain distinguishable without color or custom fonts.
            for j in range(i):
                self.part(
                    g,
                    "Mark",
                    (x + (j - (i - 1) / 2) * 0.39, 0.023, 2.72),
                    (0.25, 0.04, 1.05),
                    PAPER,
                    "paint",
                )

    def coast(self):
        p = self.part
        rng = self.rng
        g = self.add(self.scenery, "Model", "Baia")
        p(g, "Sea", (0, -4, 0), (1800, 1, 1800), SEA, "ice")
        for _ in range(145):
            x, z = rng.uniform(-115, 115), rng.uniform(-105, 35)
            p(
                g,
                "Ripple",
                (x, -3.48, z),
                (rng.uniform(1.5, 8), 0.04, rng.uniform(0.16, 0.83)),
                rng.choice([FOAM, "6FCEC6", "57BDB9"]),
                "ice",
            )
        for x, z, r in (
            (-40, -49, 18),
            (48, -62, 26),
            (-84, -58, 29),
            (-33, 67, 45),
            (54, 52, 27),
        ):
            self.drum(g, "Foam", (x, -3.52, z), 0.25, 2 * r + 1.8, FOAM, "ice")
            self.drum(g, "Sandbar", (x, -2.85, z), 1.5, r * 2, "E7C581", "sand")
            for j in range(11):
                a = math.tau * j / 11
                size = rng.uniform(0.3, 0.68) * r
                p(
                    g,
                    "Boulder",
                    (x + 0.64 * r * math.cos(a), -2, z + 0.64 * r * math.sin(a)),
                    (size, size * 0.78, size),
                    rng.choice(["46596A", "5F6973", "78787A"]),
                    "rock",
                    (
                        rng.randrange(-22, 18),
                        rng.randrange(180),
                        rng.randrange(-13, 12),
                    ),
                )
            self.drum(g, "Dune", (x, -0.95, z), 4, r * 1.35, "81A354", "grass")
        for x, z, scale in [
            (42, -55, 1.25),
            (56, -63, 1.65),
            (-50, -51, 0.9),
            (-73, -47, 1.55),
            (51, 46, 1.4),
            (-40, 60, 1.3),
        ]:
            self.palm(g, x, z, scale)
        for i in range(18):
            a = i * math.tau / 18
            x, z = math.cos(a) * 168, math.sin(a) * 168
            # Split a ridgeline into leaning strata and let the bay keep a horizon.
            if abs(x) < 52 and z < 0:
                continue
            for j in range(3):
                h = rng.uniform(18, 80)
                dx = rng.uniform(-16, 16)
                dz = rng.uniform(-13, 13)
                slope = rng.uniform(-32, 32)
                shade = rng.choice(["546D76", "4A7081", "547683", "416976"])
                p(
                    g,
                    "Cliff",
                    (x + dx, -8, z + dz),
                    (34, h, 36),
                    shade,
                    "rock",
                    (9, 20 * i, slope),
                )
                self.drum(
                    g,
                    "Crown",
                    (
                        x + dx - 0.44 * h * math.sin(math.radians(slope)),
                        h * 0.42 - 9,
                        z + dz,
                    ),
                    8,
                    30,
                    "71996C",
                    "grass",
                )
        for i in range(4):
            x, y, z = 7 + i * 5, 17 + math.sin(i * 1.5) * 3, -55 + i * 2
            for side in (-1, 1):
                p(
                    g,
                    "Tern",
                    (x + side * 0.86, y, z),
                    (1.92, 0.21, 0.6),
                    PAPER,
                    "cloth",
                    (0, 5, side * 24),
                )

    def palm(self, g, x, z, s):
        for j in range(5):
            self.part(
                g,
                "Trunk",
                (x + s * 0.25 * j, 1 + s * (1 + 2 * j), z),
                (1.13 * s, 2.4 * s, 1.18 * s),
                WOOD,
                "wood",
                (0, 0, -7),
            )
        for j in range(8):
            a = math.tau * j / 8
            for k in (0, 1):
                radius = (1.7 + 3 * k) * s
                self.part(
                    g,
                    "Frond",
                    (
                        x + s + radius * math.cos(a),
                        1 + s * (10.5 - 0.22 * k + (j % 2) * 0.4),
                        z - radius * math.sin(a),
                    ),
                    (3.8 * s, 0.47 * s, (2.2 - 0.9 * k) * s),
                    ["35805B", "68A044", "90B141"][j % 3],
                    "grass",
                    (0, 45 * j, 21 - 52 * k),
                )

    def tower(self):
        x, z = -39, -49
        g = self.add(self.scenery, "Model", "Farol")
        p = self.part
        self.drum(g, "Foundation", (x, 1.28, z), 2, 15, "657477", "rock")
        for j in range(5):
            self.drum(
                g,
                "Stripe",
                (x, 4.5 + 4.5 * j, z),
                4.55,
                12 - j * 0.65,
                [PAPER, RED][j % 2],
                "paint",
            )
        for y in (5.7, 14, 21.8):
            p(
                g,
                "Window",
                (x, y, z + (6 - (y - 4.5) * 0.073)),
                (1.7, 2.34, 0.55),
                NAVY,
                "metal",
            )
        for y, h, d, c in (
            (24.8, 1.1, 13.5, NAVY),
            (25.4, 0.4, 14, RED),
            (26, 0.98, 8.5, NAVY),
            (28.55, 4.2, 7.4, "FFCC66"),
            (30.68, 0.52, 10, NAVY),
            (31.22, 0.73, 10.6, RED),
            (31.86, 0.6, 8.5, RED),
            (32.44, 0.65, 6.2, RED),
            (33, 0.53, 3.8, RED),
            (34.65, 3, 0.39, GOLD),
        ):
            self.drum(
                g,
                "Glass" if y == 28.55 else "Gallery",
                (x, y, z),
                h,
                d,
                c,
                "light" if y == 28.55 else "metal",
            )
        for j in range(12):
            a = j * math.tau / 12
            for r, y, h in ((3.82, 28.5, 4.35), (6.4, 26.48, 2.15)):
                self.drum(
                    g,
                    "Rail",
                    (x + r * math.cos(a), y, z + r * math.sin(a)),
                    h,
                    0.26,
                    NAVY,
                )
            p(
                g,
                "Rail",
                (x + 6.18 * math.cos(a), 27.52, z + 6.18 * math.sin(a)),
                (0.22, 0.27, 3.4),
                NAVY,
                "metal",
                (0, -30 * j, 0),
            )
        p(g, "Pennant", (x + 1.9, 35.35, z), (3.8, 1.4, 0.15), GOLD, "cloth")
        # Keeper's cottage on the sheltered side.
        p(g, "House", (-30, 4, -47), (11, 7, 8), PAPER, "paint")
        for side in (-1, 1):
            p(
                g,
                "Roof",
                (-30, 8.2, -47 + side * 2.3),
                (13, 0.56, 5.45),
                RED,
                "brick",
                (side * 19, 0, 0),
            )
        for dx in (-3, 0, 3):
            p(g, "Shutter", (-30 + dx, 4.7, -42.92), (1.8, 3, 0.31), BLUE, "wood")

    def boat(self):
        g = self.add(self.space, "Model", "Boat")
        p = self.part
        for y, h, w, d, c in [
            (-3, 0.9, 14, 5, RED),
            (-2.18, 0.9, 16, 5.8, NAVY),
            (-1.58, 0.38, 17, 6.2, PAPER),
            (-1.25, 0.36, 17.4, 6.4, RED),
        ]:
            p(g, "Hull", (13, y, -48), (w, h, d), c)
        p(g, "Cabin", (15, 0.33, -48), (5.9, 3, 4.9), PAPER, "wood")
        for dx in (-1.3, 1.3):
            p(g, "Glass", (15 + dx, 0.6, -45.49), (1.98, 1.46, 0.2), NAVY, "metal")
        p(g, "Roof", (15, 2.06, -48), (7.2, 0.54, 5.6), BLUE)
        p(g, "Stack", (16, 3.16, -48), (1.3, 2, 1.3), RED, "metal")
        p(g, "Mast", (10, 3.38, -48), (0.33, 9, 0.33), NAVY, "metal")
        p(g, "Pennant", (11.35, 7.09, -48), (2.69, 1.6, 0.14), GOLD, "cloth")
        for dx in (-5, 0, 5):
            self.drum(g, "Buoy", (13 + dx, -1.72, -44.82), 1.52, 1.16, GOLD, "metal")

        for item in g.findall("Item"):
            cf = item.find("Properties/CoordinateFrame")
            for axis, delta in (("X", 7), ("Z", 7)):
                coordinate = cf.find(axis)
                coordinate.text = str(float(coordinate.text) + delta)

    def finish(self):
        lighting = self.add(self.doc, "Lighting")
        for key, value in [
            ("Brightness", 2.35),
            ("GeographicLatitude", 18),
            ("EnvironmentDiffuseScale", 0.53),
            ("EnvironmentSpecularScale", 0.44),
        ]:
            prop(lighting, "float", key, value)
        prop(lighting, "string", "TimeOfDay", "15:45:00")
        prop(lighting, "bool", "GlobalShadows", True)
        for key, c in [("Ambient", "7D7685"), ("OutdoorAmbient", "9AA0B0")]:
            prop(lighting, "Color3", key, rgb(c))
        at = self.add(lighting, "Atmosphere")
        for key, v in (
            ("Density", 0.265),
            ("Offset", 0.13),
            ("Haze", 1.33),
            ("Glare", 0.18),
        ):
            prop(at, "float", key, v)
        prop(at, "Color3", "Color", rgb("FDE7CE"))
        prop(at, "Color3", "Decay", rgb("83BCD9"))
        server = self.add(self.doc, "ServerScriptService")
        starter = self.add(self.doc, "StarterPlayer")
        prop(starter, "bool", "LoadCharacterAppearance", False)
        client = self.add(starter, "StarterPlayerScripts")
        for root, kind, name, file in [
            (server, "ModuleScript", "Puzzle", "Puzzle.luau"),
            (server, "Script", "Harbour", "Harbour.server.luau"),
            (client, "LocalScript", "Watch", "Watch.client.luau"),
        ]:
            prop(
                self.add(root, kind, name),
                "ProtectedString",
                "Source",
                (ROOT / "src" / file).read_text(encoding="utf8"),
            )
        return self.doc


def build():
    place = Place()
    place.pier()
    place.signals()
    place.coast()
    place.tower()
    place.boat()
    return place.finish()


if __name__ == "__main__":
    out = ROOT / "build" / "FarolDoSal.rbxlx"
    out.parent.mkdir(exist_ok=True)
    tree = build()
    ET.indent(tree)
    ET.ElementTree(tree).write(out, encoding="utf-8")
    print(out)
