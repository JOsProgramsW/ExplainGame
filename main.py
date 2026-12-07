import sys
import os
from lexer import Lexer, LexicalError
from parser import Parser, SyntaxErrorDSL
from semantics import SemanticValidator, SemanticError
from exporter import JSONExporter

def compile_file(input_path):
    if not os.path.exists(input_path):
        print(f"[Error] No se encontró el archivo: '{input_path}'")
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        source = f.read()

    tokens = Lexer(source).tokenize()
    ast = Parser(tokens).parse()
    SemanticValidator().validate(ast)

    output_path = os.path.splitext(input_path)[0] + ".json"
    JSONExporter.export(ast, output_path)

    print("=== COMPILACIÓN EXITOSA — EXPLAIN GAME BETA (SPRINT 3) ===")
    print(f"Archivo origen : {input_path}")
    print(f"Nivel compilado: {ast}")
    print(f"Salida JSON    : {output_path}")

def main():
    # US-06: Soporte de argumento por consola o archivo demo por defecto
    target = sys.argv[1] if len(sys.argv) > 1 else "ejemplos/nivel_bosque.egame"
    try:
        compile_file(target)
    except (LexicalError, SyntaxErrorDSL, SemanticError) as e:
        print(f"ERROR DE COMPILACIÓN:\n  {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()