from ast_nodes import LevelNode, EntityNode

class SyntaxErrorDSL(Exception):
    def __init__(self, message, token):
        super().__init__(
            f"[SyntaxError] Línea {token.line}, Columna {token.column}: {message} (se encontró '{token.value}')"
        )
        self.line = token.line
        self.column = token.column

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    @property
    def current(self):
        return self.tokens[self.pos]

    def consume(self, expected_type, error_msg=None):
        if self.current.type == expected_type:
            tok = self.current
            self.pos += 1
            return tok
        msg = error_msg or f"Se esperaba '{expected_type}'"
        raise SyntaxErrorDSL(msg, self.current)

    def parse(self):
        self.consume("LEVEL", "El programa debe iniciar con la palabra clave 'level'")
        level_name = self.consume("STRING", "Se esperaba el nombre del nivel entre comillas").value
        self.consume("LBRACE", "Se esperaba '{' para abrir el bloque del nivel")

        level_node = LevelNode(name=level_name)

        while self.current.type not in ("RBRACE", "EOF"):
            if self.current.type == "GRID_SIZE":
                level_node.grid_size = self._parse_grid_size()
            elif self.current.type == "GRAVITY":
                level_node.gravity = self._parse_gravity()
            elif self.current.type == "SPAWN":
                level_node.entities.append(self._parse_spawn())
            else:
                raise SyntaxErrorDSL(
                    "Sentencia desconocida. Se esperaba 'grid_size', 'gravity' o 'spawn'",
                    self.current
                )

        self.consume("RBRACE", "Se esperaba '}' para cerrar el bloque 'level'")
        self.consume("EOF", "Tokens inesperados después del cierre de 'level'")
        return level_node

    def _parse_grid_size(self):
        self.consume("GRID_SIZE")
        self.consume("COLON", "Se esperaba ':' después de 'grid_size'")
        self.consume("LPAREN", "Se esperaba '(' antes de las dimensiones")
        w = self.consume("INTEGER", "El ancho debe ser un entero").value
        self.consume("COMMA", "Se esperaba ',' entre ancho y alto")
        h = self.consume("INTEGER", "El alto debe ser un entero").value
        self.consume("RPAREN", "Se esperaba ')' después de las dimensiones")
        return (w, h)

    def _parse_gravity(self):
        self.consume("GRAVITY")
        self.consume("COLON", "Se esperaba ':' después de 'gravity'")
        if self.current.type in ("INTEGER", "FLOAT"):
            val = float(self.current.value)
            self.pos += 1
            return val
        raise SyntaxErrorDSL("El valor de 'gravity' debe ser numérico", self.current)

    def _parse_spawn(self):
        spawn_tok = self.consume("SPAWN")
        entity_type = self.consume("IDENTIFIER", "Se esperaba el nombre de la entidad tras 'spawn'").value
        self.consume("AT", "Se esperaba 'at' después del nombre de la entidad")
        self.consume("LPAREN", "Se esperaba '(' antes de las coordenadas")
        x = self.consume("INTEGER", "La coordenada X debe ser un entero").value
        self.consume("COMMA", "Se esperaba ',' entre las coordenadas X y Y")
        y = self.consume("INTEGER", "La coordenada Y debe ser un entero").value
        self.consume("RPAREN", "Se esperaba ')' después de la coordenada Y")

        # US-03: Bloque opcional de propiedades { clave: valor ... }
        properties = {}
        if self.current.type == "LBRACE":
            properties = self._parse_property_block()

        return EntityNode(
            entity_type=entity_type,
            x=x,
            y=y,
            properties=properties,
            line=spawn_tok.line,
            column=spawn_tok.column
        )

    def _parse_property_block(self):
        self.consume("LBRACE")
        props = {}
        while self.current.type not in ("RBRACE", "EOF"):
            key = self.consume("IDENTIFIER", "Se esperaba el nombre de la propiedad (ej. health, speed)").value
            self.consume("COLON", f"Se esperaba ':' después de la propiedad '{key}'")
            
            if self.current.type in ("INTEGER", "FLOAT", "STRING"):
                props[key] = self.current.value
                self.pos += 1
            else:
                raise SyntaxErrorDSL(
                    f"Valor no válido para la propiedad '{key}'. Se esperaba número o texto",
                    self.current
                )
        self.consume("RBRACE", "Se esperaba '}' para cerrar el bloque de propiedades de la entidad")
        return props