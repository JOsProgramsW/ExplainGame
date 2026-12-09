import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from main import compile_file


class TestCompileFile(unittest.TestCase):
    def test_compiles_source_to_json_next_to_input(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'nivel.egame'
            source.write_text('level "Prueba" { grid_size: (10, 10) spawn PlayerStart at (1, 2) }', encoding='utf-8')
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                compile_file(str(source))
            result = json.loads(source.with_suffix('.json').read_text(encoding='utf-8'))
            self.assertEqual(result['level_name'], 'Prueba')
            self.assertEqual(result['entities'][0]['position'], {'x': 1, 'y': 2})
            self.assertIn('COMPILACIÓN EXITOSA', output.getvalue())

    def test_missing_source_exits_with_error(self):
        with tempfile.TemporaryDirectory() as directory:
            with contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    compile_file(str(Path(directory) / 'inexistente.egame'))
            self.assertEqual(error.exception.code, 1)
