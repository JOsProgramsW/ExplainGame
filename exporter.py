import json

class JSONExporter:
    """TECH-04: Serializa el AST validado hacia un archivo JSON estructurado."""
    @staticmethod
    def export(level_node, output_path):
        data = level_node.to_dict()
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return output_path