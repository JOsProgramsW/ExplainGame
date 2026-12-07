import unittest
import os
import json
from lexer import Lexer
from parser import Parser
from semantics import SemanticValidator, SemanticError
from exporter import JSONExporter

class TestExplainGameSprint3(unittest.TestCase):

    def compile_ast(self, code):
        tokens = Lexer(code).tokenize()
        ast = Parser(tokens).parse()
        SemanticValidator().validate(ast)
        return ast

    def test_zones_and_json_export(self):
        """US-05 y TECH-04: Parsea zonas rectangulares y exporta JSON válido."""
        code = '''
        level "BetaTest" {
            grid_size: (100, 100)
            gravity: -9.8
            zone "SpawnZone" from (0, 0) to (20, 20) { safe: "yes" }
            spawn PlayerStart at (5, 5) { health: 100 }
        }
        '''
        ast = self.compile_ast(code)
        self.assertEqual(len(ast.zones), 1)
        self.assertEqual(ast.zones[0].name, "SpawnZone")

        out_file = "test_output_temp.json"
        JSONExporter.export(ast, out_file)
        self.assertTrue(os.path.exists(out_file))

        with open(out_file, "r", encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["level_name"], "BetaTest")
        self.assertEqual(exported["zones"][0]["bounds"]["to"]["x"], 20)
        os.remove(out_file)

    def test_out_of_bounds_entity(self):
        """TECH-03: Rechaza entidades fuera del tamaño de grid_size."""
        bad_pos = '''
        level "FueraDeMapa" {
            grid_size: (50, 50)
            spawn PlayerStart at (5, 5)
            spawn Enemy at (60, 10)
        }
        '''
        with self.assertRaises(SemanticError) as ctx:
            self.compile_ast(bad_pos)
        self.assertIn("fuera de los límites", str(ctx.exception))

    def test_missing_or_duplicate_player_start(self):
        """TECH-03: Exige exactamente un PlayerStart en el nivel."""
        no_player = '''
        level "SinJugador" {
            grid_size: (50, 50)
            spawn Coin at (10, 10)
        }
        '''
        with self.assertRaises(SemanticError):
            self.compile_ast(no_player)

if __name__ == "__main__":
    unittest.main()