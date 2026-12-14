"""Genera la página de revisión desde el mismo fragmento de producción."""
import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from herramientas.fragmento import Block, DATA, HTML

DEMO = HTML.with_name("demo-espacios-participacion.html")
TITLES = [
    "Entornos seguros para la niñez",
    "Prioridades para los espacios de juego",
    "Alimentación y bienestar en familia",
    "Ideas para una biblioteca viajera",
    "Diálogo sobre atención a las familias",
    "Seguimiento a los acuerdos comunitarios",
    "Barreras de acceso en zonas rurales",
    "Diseño de talleres para cuidadores",
    "Voces de adolescentes en el barrio",
    "Laboratorio de juegos inclusivos",
    "Balance de encuentros territoriales",
    "Veeduría de espacios recreativos",
    "Mapeo de rutas de cuidado",
    "Presupuesto para iniciativas juveniles",
    "Hábitos de lectura en casa",
    "Red de apoyo a la primera infancia",
    "Balance de la estrategia de escucha",
    "Seguimiento a comedores comunitarios",
    "Acceso a información en lengua de señas",
    "Propuestas para el encuentro anual",
    "Encuesta de orientación a familias",
    "Diseño de materiales de lectura fácil",
    "Resultados de los talleres de crianza",
    "Observatorio ciudadano de accesibilidad",
]
DESCRIPTIONS = [
    "Identifica con tu comunidad los obstáculos que afectan a niñas, niños y adolescentes.",
    "Elige qué propuestas deberían recibir prioridad en el próximo plan de trabajo.",
    "Comparte tu experiencia y sugiere cambios para mejorar la atención a las familias.",
    "Crea propuestas en equipo con otras personas de tu comunidad.",
    "Consulta los avances del último periodo y plantea preguntas sobre los resultados.",
    "Revisa los acuerdos alcanzados y señala qué acciones requieren seguimiento.",
]


def sample(today):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    areas = [
        ("juego", "Área de Juego", "misional"), ("cuidado", "Área de Cuidado", "misional"),
        ("rio", "Regional Río Claro", "regional"), ("valle", "Regional Valle Azul", "regional"),
    ]
    data["dependencias"] = [dict(id=key, nombre=name, ambito=scope) for key, name, scope in areas]
    data["centrosZonales"] = [dict(id="bosque", nombre="Centro Zonal Bosque", dependencia="rio")]
    data["tipos"] = [dict(id="taller", nombre="Taller"), dict(id="consulta", nombre="Consulta"),
                     dict(id="dialogo", nombre="Diálogo")]
    rows = []
    for i, title in enumerate(TITLES):
        section = i % 6
        area, _, scope = areas[(i + i // 6) % 4]
        start = today + timedelta(days=(-9 + i if i < 6 else i if i < 12 else -100 * (i - 11)))
        end = start + timedelta(days=30)
        mode = ["Virtual", "Presencial", "Híbrida"][i % 3]
        base = f"https://example.org/?demo={i + 1}"
        row = dict(
            id=f"demo-{i+1}", titulo=title, descripcion=DESCRIPTIONS[section],
            ambito=scope, dependencia=area, seccionPrincipal=f"6.2.{section+1}",
            tipo=data["tipos"][i % 3]["id"], vigencia=start.year,
            objetivo="Recoger propuestas sobre " + title.lower() + ".",
            alcance="Los aportes servirán para priorizar temas del siguiente encuentro.",
            gruposValor=["Familias", "Personas cuidadoras"], etiquetas=["bienestar", "comunidad"],
            contactoPublico="Punto de orientación de la demostración",
            accesibilidad="Material de lectura fácil y subtítulos en las sesiones virtuales.",
            retroalimentacion="pendiente", fechaPublicacion=(start - timedelta(days=20)).isoformat(),
            documentos=[dict(titulo="Guía de participación", url=base + "&recurso=guia")],
        )
        if area == "rio":
            row["centroZonal"] = "bosque"
        if i % 4 == 0:
            row["seccionesRelacionadas"] = [f"6.2.{(section + 2) % 6 + 1}"]
        if i < 22:
            row.update(inicio=start.isoformat(), cierre=end.isoformat(), modalidad=mode,
                       canales=["Mesa de diálogo" if mode == "Presencial" else "Formulario en línea"],
                       instrucciones="Consulta la guía y comparte tus propuestas durante la convocatoria.")
            if mode != "Virtual":
                row["lugar"] = "Salón comunitario de ejemplo"
            if mode != "Presencial":
                row["enlaceParticipacion"] = base + "&recurso=participar"
            if i % 4 != 3:
                events = []
                for j in range(2 if i % 5 == 0 else 1):
                    time = start + timedelta(days=14 + j * 7)
                    event = dict(id=f"sesion-{i+1}-{j+1}", titulo=["Encuentro de diálogo", "Mesa de cierre"][j],
                                 inicio=time.isoformat(), cierre=(time + timedelta(hours=2)).isoformat(),
                                 modalidad=mode)
                    if "lugar" in row:
                        event["lugar"] = row["lugar"]
                    if mode != "Presencial":
                        event["enlaceParticipacion"] = base + f"&sesion={j+1}"
                    events.append(event)
                row["eventos"] = events
        if i % 2 == 0 or i >= 12:
            row["publicaciones"] = [dict(titulo="Boletín de la comunidad", url=base + "&recurso=boletin")]
        if 12 <= i < 15:
            row["retroalimentacion"] = "en-analisis"
        if 15 <= i < 22:
            row.update(retroalimentacion="resultados-publicados",
                       resultados=[dict(titulo="Informe de aportes y decisiones", url=base + "&recurso=informe")],
                       compromisos=["Compartir el seguimiento de las propuestas en la próxima reunión."])
        rows.append(row)
    data["ejercicios"] = rows
    return data


if __name__ == "__main__":
    today = datetime.now(ZoneInfo("America/Bogota")).replace(hour=9, minute=0, second=0, microsecond=0)
    fragment = Block(HTML.read_text(encoding="utf-8")).replace(sample(today))
    DEMO.write_text("""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Demostración · Espacios de participación</title>
</head>
<body style="margin:0">
  <header style="max-width:1176px;margin:auto;padding:20px 12px 0;font-family:Montserrat,system-ui,sans-serif">
    <p style="margin:0;color:#704900;font-size:14px">Demostración · Datos y enlaces ficticios</p>
    <h1 style="margin:8px 0 0;color:#003366;font-size:clamp(26px,4vw,38px);line-height:1.2">Espacios de participación</h1>
  </header>
""" + fragment + "</body>\n</html>\n", encoding="utf-8")
