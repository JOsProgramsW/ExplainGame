import unittest

from ast_nodes import EntityNode, LevelNode
from semantics import SemanticError, SemanticValidator


class TestEntityValidation(unittest.TestCase):
    def test_default_gravity_and_boundary_positions(self):
        level = LevelNode("Bordes", grid_size=(10, 10), entities=[
            EntityNode("PlayerStart", 0, 0), EntityNode("Coin", 9, 9),
        ])
        self.assertTrue(SemanticValidator().validate(level))
        self.assertEqual(level.gravity, -9.8)

    def test_rejects_duplicate_player_starts(self):
        level = LevelNode("Duplicado", grid_size=(10, 10), entities=[
            EntityNode("PlayerStart", 0, 0), EntityNode("PlayerStart", 1, 1),
        ])
        with self.assertRaisesRegex(SemanticError, "exactamente 1"):
            SemanticValidator().validate(level)

    def test_rejects_nonpositive_health(self):
        for health in (0, -1):
            with self.subTest(health=health):
                level = LevelNode("Salud", grid_size=(10, 10), entities=[
                    EntityNode("PlayerStart", 1, 1, {"health": health}),
                ])
                with self.assertRaisesRegex(SemanticError, "salud"):
                    SemanticValidator().validate(level)
