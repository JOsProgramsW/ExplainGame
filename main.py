from lexer import Lexer, LexicalError
from parser import Parser, SyntaxErrorDSL
from semantics import SemanticValidator, SemanticError

def main():
    archivo = "nivel_sprint2.egame"
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            source = f.read()

        # 1. Análisis Léxico
        tokens = Lexer(source).tokenize()

        # 2. Análisis Sintáctico y Construcción del AST (TECH-02, US-03, US-04)
        ast = Parser(tokens).parse()

        # 3. Validación Semántica
        SemanticValidator().validate(ast)

        print("=== COMPILACIÓN EXITOSA (SPRINT 2) ===")
        print(f"Nodo Raíz AST: {ast}\n")
        print("Árbol de Entidades:")
        for idx, ent in enumerate(ast.entities, start=1):
            print(f"  {idx}. {ent}")

    except (LexicalError, SyntaxErrorDSL, SemanticError) as e:
        print(f"ERROR DURANTE LA COMPILACIÓN:\n  {e}")

if __name__ == "__main__":
    main()