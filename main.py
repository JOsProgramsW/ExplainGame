import sys
import os
from lexer import Lexer, LexicalError
from parser import Parser, SyntaxErrorDSL
from semantics import SemanticValidator, SemanticError
from exporter import JSONExporter

VERSION = "1.0.0"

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

    print("=" * 58)
    print(f" EXPLAIN GAME COMPILER v{VERSION} — COMPILACIÓN EXITOSA")
    print("=" * 58)
    print(f" Archivo origen : {input_path}")
    print(f" Nivel          : {ast.name}")
    print(f" Dimensiones    : {ast.grid_size[0]} x {ast.grid_size[1]} celdas")
    print(f" Gravedad       : {ast.gravity} m/s²")
    print(f" Resumen AST    : {len(ast.zones)} zonas | {len(ast.entities)} entidades")
    print(f" Salida JSON    : {output_path}")
    print("=" * 58)

def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-v", "--version"):
        print(f"Explain Game Compiler v{VERSION}")
        sys.exit(0)

    target = sys.argv[1] if len(sys.argv) > 1 else "ejemplos/nivel_bosque.egame"
    try:
        compile_file(target)
    except (LexicalError, SyntaxErrorDSL, SemanticError) as e:
        print(f"\n[COMPILACIÓN FALLIDA]\n  {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()