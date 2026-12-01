class ASTNode:
    """Clase base para todos los nodos del Árbol de Sintaxis Abstracta."""
    pass

class EntityNode(ASTNode):
    def __init__(self, entity_type, x, y, properties=None, line=0, column=0):
        self.entity_type = entity_type
        self.x = x
        self.y = y
        self.properties = properties if properties is not None else {}
        self.line = line
        self.column = column

    def __repr__(self):
        return (f"EntityNode(type='{self.entity_type}', pos=({self.x}, {self.y}), "
                f"props={self.properties})")

class LevelNode(ASTNode):
    def __init__(self, name, grid_size=None, gravity=None, entities=None):
        self.name = name
        self.grid_size = grid_size
        self.gravity = gravity
        self.entities = entities if entities is not None else []

    def __repr__(self):
        return (f"LevelNode(name='{self.name}', grid_size={self.grid_size}, "
                f"gravity={self.gravity}, entities_count={len(self.entities)})")