import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from tempfile import TemporaryDirectory

import install
from example.build import build

ROOT = Path(__file__).resolve().parents[1]


class Package(unittest.TestCase):
    def test_skills(self):
        for entry in (ROOT / "skills").iterdir():
            with self.subTest(entry=entry.name):
                content = (entry / "SKILL.md").read_text(encoding="utf8")
                self.assertTrue(content.startswith("---\n"))
                header = content.split("---\n")[1]
                values = dict(
                    line.split(": ", 1) for line in header.strip().splitlines()
                )
                self.assertEqual(values["name"], entry.name)
                self.assertRegex(entry.name, r"^mare-[a-z]+(-[a-z]+)*$")
                self.assertTrue(20 < len(json.loads(values["description"])) < 1025)
                self.assertNotIn("TODO", content)

    def test_links(self):
        for md in ROOT.rglob("*.md"):
            if ".git" in md.parts:
                continue
            for url in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf8")):
                if url.startswith(("https://", "#", "mailto:")):
                    continue
                target = (md.parent / url.split("#")[0]).resolve()
                self.assertTrue(
                    target.is_relative_to(ROOT) and target.exists(), (md.name, url)
                )

    def test_install_and_conflict(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp).resolve()
            paths = install.install(folder, "both", [], True)
            self.assertEqual(len(paths), 20)
            self.assertEqual(list(folder.iterdir()), [])
            (a,) = install.install(folder, "claude", ["mare-hud"])
            self.assertEqual(a, folder / ".claude" / "skills" / "mare-hud")
            (a / "SKILL.md").write_text("custom", encoding="utf8")
            with self.assertRaises(FileExistsError):
                install.install(folder, "both", [])
            self.assertEqual((a / "SKILL.md").read_text(encoding="utf8"), "custom")
            self.assertFalse((folder / ".agents").exists())
            with self.assertRaises(ValueError):
                install.install(folder, "codex", ["../art"])
            (b,) = install.install(folder, "codex", ["mare-mesh"])
            self.assertTrue((b / "scripts" / "inspect_glb.py").is_file())
            self.assertTrue((b / "references" / "measure.md").is_file())
            self.assertFalse((b / "scripts" / "__pycache__").exists())

    def test_place(self):
        data = ET.tostring(build())
        self.assertEqual(data, ET.tostring(build()))
        doc = ET.fromstring(data)
        items = list(doc.iter("Item"))
        refs = {v.get("referent") for v in items}
        self.assertEqual(len(refs), len(items))
        self.assertIn(doc.findtext(".//Ref[@name='CurrentCamera']"), refs)
        scripts = doc.findall(".//ProtectedString[@name='Source']")
        self.assertEqual(len(scripts), 3)
        self.assertEqual(
            {s.text for s in scripts},
            {
                p.read_text(encoding="utf8")
                for p in (ROOT / "example" / "src").glob("*.luau")
            },
        )
        self.assertNotIn(b"rbxassetid://", data)
        self.assertNotIn(b"https://", data)
        self.assertEqual(len(doc.findall(".//Item[@class='SpawnLocation']")), 1)

        def name(i):
            return i.findtext("Properties/string[@name='Name']")

        board = next(i for i in items if name(i) == "Signals")
        self.assertEqual([name(p) for p in board.findall("Item")], list("1234"))
        for post in board.findall("Item"):
            parts = [name(i) for i in post.findall("Item")]
            for role in ("Column", "Lens", "Lever"):
                self.assertEqual(parts.count(role), 1)
            self.assertEqual(parts.count("Mark"), int(name(post)))
        for p in doc.findall(".//Item[@class='Part']"):
            self.assertEqual(p.findtext("Properties/bool[@name='Anchored']"), "true")
            for coord in p.find("Properties/Vector3[@name='size']"):
                self.assertGreater(float(coord.text), 0)
