"""Convierte una proyección pública V0.3.1 a V0.4 sin escribir sobre el original."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

from .catalogos import catalogs
from .fragmento import validate


def migrate(source):
    if source["version"] == "0.4.0":
        validate(source)
        return deepcopy(source)
    if source["version"] != "0.2.0":
        raise ValueError("Se esperaba el esquema de V0.3.1 (0.2.0)")
    result = dict(version="0.4.0", **catalogs(), ejercicios=deepcopy(source["ejercicios"]))
    for key in ("dependencias", "centrosZonales", "secciones", "tipos"):
        known = {r["id"]: r for r in result[key]}
        for entry in source[key]:
            defaults = dict(grupo="ejercicio", pestana=False) if key == "tipos" else {}
            if entry["id"] in known:
                current = known[entry["id"]]
                if any(current.get(k) != v for k, v in {**entry, **defaults}.items()):
                    raise ValueError("Conflicto de catálogo en " + key + ": " + entry["id"])
                continue
            result[key].append(dict(**entry, activo=True, **defaults))
    for owner in source["dependencias"]:
        group = result["areas" if owner["ambito"] == "misional" else "regionales"]
        if not any(item["id"] == owner["id"] for item in group):
            group.append(dict(id=owner["id"], nombre=owner["nombre"], activo=True))
    modes = {entry["nombre"]: entry["id"] for entry in result["modalidades"]}
    for row in result["ejercicios"]:
        for activity in [row, *row.get("eventos", [])]:
            if "modalidad" in activity:
                activity["modalidad"] = modes[activity["modalidad"]]
        center = row.pop("centroZonal", None)
        regional = row["ambito"] == "regional"
        row.update(areas=[] if regional else [row["dependencia"]],
                   regionales=[row["dependencia"]] if regional else [],
                   centrosZonales=[center] if center else [],
                   cobertura="territorial" if regional else "sin-definir")
    validate(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("origen", type=Path)
    parser.add_argument("destino", type=Path)
    args = parser.parse_args()
    data = migrate(json.loads(args.origen.read_text(encoding="utf-8")))
    with args.destino.open("x", encoding="utf-8") as output:
        json.dump(data, output, indent=2, ensure_ascii=False)
        output.write("\n")
