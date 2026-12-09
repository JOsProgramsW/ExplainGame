class SemanticError(Exception):
    def __init__(self, message, line=None):
        loc = f" (Línea {line})" if line else ""
        super().__init__(f"[SemanticError]{loc}: {message}")

class SemanticValidator:
    """TECH-03 (v1.0): Valida reglas espaciales, integridad de entidades, zonas y valores por defecto."""
    def validate(self, level_node):
        if level_node.grid_size is None:
            raise SemanticError(f"El nivel '{level_node.name}' debe definir obligatoriamente 'grid_size'.")

        width, height = level_node.grid_size
        if width <= 0 or height <= 0:
            raise SemanticError(f"Las dimensiones de 'grid_size' deben ser positivas, se recibió ({width}, {height}).")

        # Valor por defecto estándar si no se declaró gravedad explícita
        if level_node.gravity is None:
            level_node.gravity = -9.8

        player_starts = 0
        for entity in level_node.entities:
            if not (0 <= entity.x < width and 0 <= entity.y < height):
                raise SemanticError(
                    f"La entidad '{entity.entity_type}' en ({entity.x}, {entity.y}) está fuera de los límites del mapa (0..{width-1}, 0..{height-1}).",
                    entity.line
                )
            if "health" in entity.properties and entity.properties["health"] <= 0:
                raise SemanticError(
                    f"La entidad '{entity.entity_type}' no puede iniciar con salud <= 0.",
                    entity.line
                )
            if entity.entity_type == "PlayerStart":
                player_starts += 1

        if player_starts != 1:
            raise SemanticError(
                f"El nivel '{level_node.name}' debe tener exactamente 1 'PlayerStart' (se encontraron {player_starts})."
            )

        seen_zones = set()
        for zone in level_node.zones:
            if zone.name in seen_zones:
                raise SemanticError(f"La zona '{zone.name}' está duplicada en el nivel.", zone.line)
            seen_zones.add(zone.name)

            x1, y1 = zone.start
            x2, y2 = zone.end
            if x1 > x2 or y1 > y2:
                raise SemanticError(
                    f"La zona '{zone.name}' tiene coordenadas invertidas: inicio ({x1}, {y1}) debe ser <= fin ({x2}, {y2}).",
                    zone.line
                )
            if not (0 <= x1 < width and 0 <= y1 < height and 0 <= x2 < width and 0 <= y2 < height):
                raise SemanticError(
                    f"La zona '{zone.name}' excede los límites del mapa ({width}x{height}).",
                    zone.line
                )

        return True