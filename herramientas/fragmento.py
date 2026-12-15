"""Valida y sincroniza el bloque público sin reformatear el fragmento."""
import argparse
import json
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker

if __package__:
    from .catalogos import catalogs
else:
    from catalogos import catalogs

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "02-portal-publico/espacios-participacion.html"
DATA = ROOT / "04-datos/contenidos.json"
SCHEMA = ROOT / "04-datos/schema.json"


class Block(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.source = source
        self.lines = [0] + [i + 1 for i, char in enumerate(source) if char == "\n"]
        self.events = []
        self.inside = False
        self.feed(source)
        self.close()
        if self.events != ["PARTICIPA_DATA_START", "open", "close", "PARTICIPA_DATA_END"]:
            raise ValueError("Se requiere exactamente un bloque delimitado")
        if source[self.after_marker:self.opening].strip() or source[self.after_script:self.marker].strip():
            raise ValueError("Contenido inesperado entre delimitadores")

    def source_position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_comment(self, text):
        marker = text.strip()
        if marker == "PARTICIPA_DATA_START":
            self.after_marker = self.source_position() + len(text) + 7
            self.events.append(marker)
        if marker == "PARTICIPA_DATA_END":
            self.marker = self.source_position()
            self.events.append(marker)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        identified = attributes.get("id") == "participa-data"
        is_json = tag == "script" and (attributes.get("type") or "").lower() == "application/json"
        if identified or is_json:
            if not (identified and is_json) or "src" in attributes or len(attributes) != len(attrs):
                raise ValueError("Identificador o tipo de bloque incorrecto")
            self.events.append("open")
            self.inside = True
            self.opening = self.source_position()
            self.start = self.opening + len(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag == "script" and self.inside:
            self.end = self.source_position()
            self.after_script = self.source.index(">", self.end) + 1
            self.inside = False
            self.events.append("close")

    def read(self):
        return json.loads(self.source[self.start:self.end])

    def replace(self, data):
        validate(data)
        payload = json.dumps(data, indent=2, ensure_ascii=False).replace("<", r"\u003c")
        return self.source[:self.start] + "\n" + payload + "\n  " + self.source[self.end:]


def project(catalogs, editions):
    """Exporta solo la ficha pública de cada edición autorizada."""
    rows = [entry["ejercicio"] for entry in editions if entry["estadoEditorial"] == "publicado"]
    data = {**catalogs, "ejercicios": rows}
    validate(data)
    return data


def validate_period(row):
    if "inicio" in row and "cierre" in row:
        if datetime.fromisoformat(row["inicio"]) >= datetime.fromisoformat(row["cierre"]):
            raise ValueError("El cierre debe ser posterior al inicio")


def validate(data):
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(data)
    for key in schema["properties"].keys() - {"version"}:
        if len({row["id"] for row in data[key]}) != len(data[key]):
            raise ValueError("Identificadores duplicados en " + key)
    owners = {row["id"]: row["ambito"] for row in data["dependencias"]}
    areas = {row["id"] for row in data["areas"]}
    regions = {row["id"] for row in data["regionales"]}
    sections = {row["id"] for row in data["secciones"]}
    modes = {row["id"]: row["requiereLugar"] for row in data["modalidades"]}
    if areas & regions or sections != set(schema["$defs"]["ejercicio"]["properties"]["seccionPrincipal"]["enum"]):
        raise ValueError("Catálogos territoriales o normativos inconsistentes")
    centers = {row["id"]: row["dependencia"] for row in data["centrosZonales"]}
    if any(area not in regions for area in centers.values()):
        raise ValueError("El centro zonal requiere una regional válida")
    ids = {row["id"] for row in data["ejercicios"]}
    types = {row["id"] for row in data["tipos"] if row["grupo"] == "ejercicio"}
    if any(t["id"] == "todos" for t in data["tipos"]):
        raise ValueError("Identificador reservado para la pestaña general")
    for row in data["ejercicios"]:
        if "dependencia" in row and owners.get(row["dependencia"]) != row.get("ambito", ""):
            raise ValueError("Dependencia desconocida o ámbito incompatible")
        if "tipo" in row and row["tipo"] not in types:
            raise ValueError("Tipo desconocido")
        if not areas.issuperset(row["areas"]) or not regions.issuperset(row["regionales"]):
            raise ValueError("Área o regional desconocida")
        for activity in [row, *row.get("eventos", [])]:
            if "modalidad" in activity:
                mode = activity["modalidad"]
                if mode not in modes or (modes[mode] and not activity.get("lugar")):
                    raise ValueError("Modalidad desconocida o lugar obligatorio")
        if any(centers.get(center) not in row["regionales"] for center in row["centrosZonales"]):
            raise ValueError("Centro zonal incompatible")
        if row["seccionPrincipal"] in row.get("seccionesRelacionadas", []):
            raise ValueError("Sección principal repetida")
        validate_period(row)
        links = [row["enlaceParticipacion"]] if "enlaceParticipacion" in row else []
        for event in row.get("eventos", []):
            validate_period(event)
            if event["id"] in ids:
                raise ValueError("Identificador de evento duplicado")
            ids.add(event["id"])
            if "enlaceParticipacion" in event:
                links.append(event["enlaceParticipacion"])
        for group in ("documentos", "publicaciones", "resultados"):
            links.extend(resource["url"] for resource in row.get(group, []))
        for link in links:
            url = urlsplit(link)
            if not url.hostname or url.username is not None or url.port == 0:
                raise ValueError("Enlace no admitido")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--actualizar", action="store_true")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    options = catalogs()
    if not args.actualizar and any(data[key] != value for key, value in options.items()):
        raise ValueError("Catálogos desactualizados")
    data.update(options)
    source = HTML.read_bytes().decode("utf-8")
    block = Block(source)
    updated = block.replace(data)
    if args.actualizar:
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        HTML.write_bytes(updated.encode("utf-8"))
    elif block.read() != data or "<" in source[block.start:block.end]:
        raise ValueError("Actualizar el fragmento con --actualizar")
    print("Bloque único y datos públicos validados.")
