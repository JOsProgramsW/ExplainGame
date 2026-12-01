class SemanticError(Exception):
    def __init__(self, message):
        super().__init__(f"[SemanticError] {message}")

class SemanticValidator:
    """Valida el significado lógico de las construcciones del AST."""
    def validate(self, level_node):
        if level_node.grid_size is None:
            raise SemanticError(f"El nivel '{level_node.name}' debe definir obligatoriamente 'grid_size'.")

        width, height = level_node.grid_size
        if width <= 0 or height <= 0:
            raise SemanticError(f"Las dimensiones de 'grid_size' deben ser positivas, se recibió ({width}, {height}).")

        for entity in level_node.entities:
            if "health" in entity.properties and entity.properties["health"] <= 0:
                raise SemanticError(
                    f"La entidad '{entity.entity_type}' (Línea {entity.line}) no puede iniciar con salud <= 0."
                )
        return True