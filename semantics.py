class SemanticError(Exception):
    def __init__(self, message, line=None):
        loc = f" (Línea {line})" if line else ""
        super().__init__(f"[SemanticError]{loc}: {message}")

class SemanticValidator:
    """TECH-03: Valida reglas espaciales, integridad de entidades y zonas del nivel."""
    def validate(self, level_node):
        if level_node.grid_size is None:
            raise SemanticError(f"El nivel '{level_node.name}' debe definir obligatoriamente 'grid_size'.")

        width, height = level_node.grid_size
        if width <= 0 or height <= 0:
            raise SemanticError(f"Las dimensiones de 'grid_size' deben ser positivas, se recibió ({width}, {height}).")

        player_starts = 0

        for entity in level_node.entities:
            # 1. Validar límites espaciales
            if not (0 <= entity.x < width and 0 <= entity.y < height):
                raise SemanticError(
                    f"La entidad '{entity.entity_type}' en ({entity.x}, {entity.y}) está fuera de los límites del mapa (0..{width-1}, 0..{height-1}).",
                    entity.line
                )
            # 2. Validar salud positiva
            if "health" in entity.properties and entity.properties["health"] <= 0:
                raise SemanticError(
                    f"La entidad '{entity.entity_type}' no puede iniciar con salud <= 0.",
                    entity.line
                )
            # 3. Contar PlayerStart
            if entity.entity_type == "PlayerStart":
                player_starts += 1

        if player_starts != 1:
            raise SemanticError(
                f"El nivel '{level_node.name}' debe tener exactamente 1 'PlayerStart' (se encontraron {player_starts})."
            )

        # 4. Validar zonas rectangulares (US-05)
        for zone in level_node.zones:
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