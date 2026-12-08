import json
import tempfile
import unittest
from pathlib import Path

from ast_nodes import EntityNode, LevelNode, ZoneNode
from exporter import JSONExporter


class TestJSONExporter(unittest.TestCase):
    def test_exports_complete_level_as_utf8_json(self):
        level = LevelNode(
            "Montaña",
            grid_size=(40, 30),
            gravity=-9.8,
            entities=[EntityNode("PlayerStart", 3, 4, {"label": "inicio"})],
            zones=[ZoneNode("Área segura", (0, 0), (10, 12), {"safe": "sí"})],
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nivel.json"
            self.assertEqual(JSONExporter.export(level, path), path)
            content = path.read_text(encoding="utf-8")
            self.assertIn("Montaña", content)
            self.assertEqual(json.loads(content), {
                "level_name": "Montaña",
                "grid_size": {"width": 40, "height": 30},
                "gravity": -9.8,
                "zones": [{"name": "Área segura", "bounds": {
                    "from": {"x": 0, "y": 0}, "to": {"x": 10, "y": 12}
                }, "properties": {"safe": "sí"}}],
                "entities": [{"type": "PlayerStart", "position": {"x": 3, "y": 4},
                              "properties": {"label": "inicio"}}],
            })

    def test_exports_empty_collections(self):
        level = LevelNode("Vacío", grid_size=(10, 10), gravity=0)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "vacio.json"
            JSONExporter.export(level, path)
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["entities"], [])
            self.assertEqual(data["zones"], [])


if __name__ == "__main__":
    unittest.main()
