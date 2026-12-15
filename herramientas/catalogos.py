"""Catálogos de edición y proyección mínima para los formularios públicos."""
import json
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parents[1] / "04-datos" / "catalogos"
FILES = {
    "areas": "misionales", "regionales": "regionales", "centrosZonales": "centros-zonales",
    "dependencias": "dependencias", "secciones": "secciones", "tipos": "tipos",
    "modalidades": "modalidades",
}


def catalogs():
    result = {}
    for key, name in FILES.items():
        catalog = json.loads((DIRECTORY / (name + ".json")).read_text(encoding="utf-8"))
        rows = sorted(catalog["registros"], key=lambda row: row["orden"])
        result[key] = []
        for row in rows:
            if not isinstance(row["orden"], int) or "codigoOficial" not in row:
                raise ValueError("Falta orden o código en " + name)
            option = {k: row[k] for k in ("id", "nombre", "activo")}
            if key == "centrosZonales":
                option["dependencia"] = row["superior"]
            elif key == "dependencias":
                option["ambito"] = row["ambito"]
            elif key == "modalidades":
                option["requiereLugar"] = row["requiereLugar"]
            elif key == "tipos":
                option.update(grupo=row["grupo"], pestana=row["pestana"])
            elif key == "secciones" and row["codigoOficial"] != row["id"]:
                raise ValueError("Código normativo inconsistente")
            result[key].append(option)
    return result
