import unittest

from lexer import Lexer, LexicalError


class TestLexerCases(unittest.TestCase):
    def test_comments_numbers_and_positions(self):
        tokens = Lexer('// comentario\ngravity: -9.8\nspawn PlayerStart at (2, 3)').tokenize()
        self.assertEqual([(t.type, t.value) for t in tokens[:3]], [
            ('GRAVITY', 'gravity'), ('COLON', ':'), ('FLOAT', -9.8),
        ])
        self.assertEqual((tokens[0].line, tokens[0].column), (2, 1))
        self.assertEqual((tokens[3].line, tokens[3].column), (3, 1))
        self.assertEqual(tokens[-1].type, 'EOF')

    def test_illegal_character_reports_location(self):
        with self.assertRaises(LexicalError) as error:
            Lexer('level "A" {\n  @\n}').tokenize()
        self.assertEqual((error.exception.line, error.exception.column), (2, 3))
