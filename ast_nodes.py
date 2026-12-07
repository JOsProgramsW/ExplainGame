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

    def to_dict(self):
        return {
            "type": self.entity_type,
            "position": {"x": self.x, "y": self.y},
            "properties": self.properties
        }

    def __repr__(self):
        return f"EntityNode(type='{self.entity_type}', pos=({self.x}, {self.y}), props={self.properties})"

class ZoneNode(ASTNode):
    def __init__(self, name, start, end, properties=None, line=0, column=0):
        self.name = name
        self.start = start  # Tupla (x1, y1)
        self.end = end      # Tupla (x2, y2)
        self.properties = properties if properties is not None else {}
        self.line = line
        self.column = column

    def to_dict(self):
        return {
            "name": self.name,
            "bounds": {
                "from": {"x": self.start[0], "y": self.start[1]},
                "to": {"x": self.end[0], "y": self.end[1]}
            },
            "properties": self.properties
        }

    def __repr__(self):
        return f"ZoneNode(name='{self.name}', from={self.start}, to={self.end}, props={self.properties})"

class LevelNode(ASTNode):
    def __init__(self, name, grid_size=None, gravity=None, entities=None, zones=None):
        self.name = name
        self.grid_size = grid_size
        self.gravity = gravity
        self.entities = entities if entities is not None else []
        self.zones = zones if zones is not None else []

    def to_dict(self):
        return {
            "level_name": self.name,
            "grid_size": {"width": self.grid_size[0], "height": self.grid_size[1]},
            "gravity": self.gravity,
            "zones": [z.to_dict() for z in self.zones],
            "entities": [e.to_dict() for e in self.entities]
        }

    def __repr__(self):
        return (f"LevelNode(name='{self.name}', grid_size={self.grid_size}, "
                f"gravity={self.gravity}, zones={len(self.zones)}, entities={len(self.entities)})")