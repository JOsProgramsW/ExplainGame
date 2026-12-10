import unittest

from ast_nodes import EntityNode, LevelNode, ZoneNode
from semantics import SemanticError, SemanticValidator


class TestZoneValidation(unittest.TestCase):
    def make_level(self, zones):
        return LevelNode("Zonas", grid_size=(10, 10),
                         entities=[EntityNode("PlayerStart", 0, 0)], zones=zones)

    def test_rejects_duplicate_names(self):
        zones = [ZoneNode("A", (0, 0), (1, 1)), ZoneNode("A", (2, 2), (3, 3))]
        with self.assertRaisesRegex(SemanticError, "duplicada"):
            SemanticValidator().validate(self.make_level(zones))

    def test_rejects_inverted_and_out_of_bounds_coordinates(self):
        cases = [
            (ZoneNode("Invertida", (4, 4), (2, 5)), "invertidas"),
            (ZoneNode("Fuera", (0, 0), (10, 9)), "límites"),
        ]
        for zone, message in cases:
            with self.subTest(zone=zone.name):
                with self.assertRaisesRegex(SemanticError, message):
                    SemanticValidator().validate(self.make_level([zone]))

    def test_accepts_zone_at_grid_boundaries(self):
        zone = ZoneNode("Mapa", (0, 0), (9, 9))
        self.assertTrue(SemanticValidator().validate(self.make_level([zone])))
