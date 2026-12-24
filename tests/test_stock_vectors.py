import json
import pathlib
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent / "products" / "stock-vectors"


class StockVectors(unittest.TestCase):
    def setUp(self):
        self.meta = json.loads((ROOT / "metadata.json").read_text())
        self.svgs = {p.stem: p for p in (ROOT / "svg").glob("*.svg")}

    def test_every_file_has_metadata(self):
        self.assertEqual(set(self.meta), set(self.svgs))

    def test_artboard_and_content(self):
        for name, p in self.svgs.items():
            with self.subTest(name):
                root = ET.parse(p).getroot()
                px = int(root.get("width")) * int(root.get("height"))
                self.assertTrue(15e6 <= px <= 65e6)
                self.assertEqual(root.get("viewBox"), f"0 0 {root.get('width')} {root.get('height')}")
                self.assertLess(p.stat().st_size, 45e6)
                tags = {e.tag.split("}")[1] for e in root.iter()}
                self.assertLessEqual(tags, {"svg", "g", "path", "ellipse", "rect", "clipPath"})
                self.assertNotIn("nan", p.read_text())

    def test_metadata_limits(self):
        for name, m in self.meta.items():
            with self.subTest(name):
                kw = [k.strip() for k in m["keywords"].split(",")]
                self.assertLessEqual(len(m["title"]), 70)
                self.assertTrue(10 <= len(kw) <= 49)
                self.assertEqual(len(kw), len(set(kw)))
                self.assertNotIn("generative", (m["title"] + m["keywords"]).lower())


if __name__ == "__main__":
    unittest.main()
