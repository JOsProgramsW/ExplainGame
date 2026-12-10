# Explain Game (`.egame`) — Metalenguaje para Niveles de Videojuegos

Lenguaje de Dominio Específico (DSL) declarativo desarrollado bajo metodología **Scrum** para describir, validar y estructurar escenarios de videojuegos.

## Equipo Scrum
- **Product Owner:** Victor Manuel Aldana Cazares
- **Scrum Master:** David Arturo Marquez Castro
- **Development Team (Lexer/Parser):** Miguel Alexander Camacho Lopez
- **Development Team (AST/Runtime):** Jose Carlos Hernandez Alvarez

## Estructura del Proyecto (v1.0.0)
- `lexer.py`: Analizador léxico con rastreo de línea y columna (`TECH-01`).
- `parser.py`: Analizador sintáctico para bloques `level`, `zone` y `spawn` (`US-01`, `US-02`).
- `ast_nodes.py`: Nodos del árbol de sintaxis abstracta (AST).
- `semantics.py`: Validación semántica y espacial del nivel.
- `exporter.py`: Exportador del AST validado a JSON (`TECH-04`).
- `main.py`: CLI del compilador.
- `ejemplos/`: Niveles de ejemplo escritos en Explain Game (`.egame`).
- `tests/`: Pruebas unitarias de los Sprints 2 y 3.

## Ejecución
Compilar un nivel (genera un `.json` junto al archivo de origen):
```bash
python main.py ejemplos/nivel_bosque.egame
python main.py ejemplos/nivel_mazmorra.egame
```

Ver la versión del compilador:
```bash
python main.py --version
```

Correr las pruebas unitarias:
```bash
python -m unittest discover -s tests -v
```
