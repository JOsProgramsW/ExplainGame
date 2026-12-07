import unittest
from lexer import Lexer, LexicalError
from parser import Parser, SyntaxErrorDSL
from semantics import SemanticValidator, SemanticError

class TestExplainGameSprint2(unittest.TestCase):

    def compile_code(self, code):
        tokens = Lexer(code).tokenize()
        ast = Parser(tokens).parse()
        SemanticValidator().validate(ast)
        return ast

    def test_ast_and_entity_properties(self):
        """TECH-02 y US-03: Construye AST con bloques de propiedades personalizados."""
        code = '''
        level "Test" {
            grid_size: (50, 50)
            gravity: -9.8
            spawn PlayerStart at (1, 1)
            spawn Goblin at (20, 5) {
                health: 100
                speed: 3.5
            }
            spawn Coin at (15, 2)
        }
        '''
        ast = self.compile_code(code)
        self.assertEqual(ast.name, "Test")
        self.assertEqual(ast.gravity, -9.8)
        self.assertEqual(len(ast.entities), 3)
        self.assertEqual(ast.entities[1].properties["health"], 100)
        self.assertEqual(ast.entities[2].properties, {})

    def test_syntax_error_line_column(self):
        """US-04: Reporta error sintáctico con línea y columna exacta."""
        bad_code = 'level "Test" {\n    grid_size: (50, 50)\n    spwn Enemy at (5, 5)\n}'
        with self.assertRaises(SyntaxErrorDSL) as ctx:
            self.compile_code(bad_code)
        self.assertEqual(ctx.exception.line, 3)

    def test_semantic_missing_grid_size(self):
        """Semántica: Rechaza niveles sin grid_size definido."""
        no_grid = 'level "SinMapa" {\n    spawn Coin at (1, 1)\n}'
        with self.assertRaises(SemanticError):
            self.compile_code(no_grid)

if __name__ == "__main__":
    unittest.main()