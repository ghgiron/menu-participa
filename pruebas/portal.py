"""Pruebas locales con datos ficticios generados en un directorio temporal."""
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from jsonschema.exceptions import ValidationError
from herramientas.fragmento import Block, DATA, HTML, project, validate
from herramientas.demo import DEMO, DRUPAL
from herramientas.migrar_v04 import migrate


class Portal(unittest.TestCase):
    def setUp(self):
        self.source = HTML.read_text(encoding="utf-8")
        self.data = json.loads(DATA.read_text(encoding="utf-8"))
        self.data["dependencias"] = [dict(id="demo", nombre="Prueba ficticia", ambito="regional", activo=True)]
        self.data["regionales"].append(dict(id="demo", nombre="Regional histórica", activo=False))
        self.data["centrosZonales"].append(dict(id="zona", nombre="Centro de prueba", dependencia="demo", activo=True))
        self.data["areas"].append(dict(id="nueva", nombre="Área sintética", activo=True))
        self.data["tipos"].extend([
            dict(id="test", nombre="Prueba", grupo="ejercicio", pestana=False, activo=True),
            dict(id="nuevo", nombre="Tipo adicional", grupo="ejercicio", pestana=True, activo=True)])
        self.data["ejercicios"] = [
            {"id": f"test-{i}", "titulo": f"Ejercicio ficticio {i}",
             "ambito": "regional", "dependencia": "demo", "seccionPrincipal": "6.2.1",
             "areas": [], "regionales": [], "centrosZonales": [], "cobertura": "nacional",
             "tipo": "test", "vigencia": 2000, "objetivo": "Prueba", "alcance": "Prueba",
             "gruposValor": ["Prueba"], "retroalimentacion": "pendiente", "descripcion": "Prueba",
             "inicio": "2000-01-01T09:00:00-05:00", "cierre": "2001-01-01T09:00:00-05:00"}
            for i in range(500)
        ]
        self.row = self.data["ejercicios"][0]
        self.row.update(titulo="Diálogo ficticio", dependencia="demo", ambito="regional",
                        seccionPrincipal="6.2.3", seccionesRelacionadas=["6.2.6"], canales=["Web"],
                        areas=["nueva", "nutricion"], regionales=["demo", "amazonas"], centrosZonales=["zona"],
                        cobertura="territorial", modalidad="virtual",
                        descripcion="</script><img src=x onerror=alert(1)>",
                        documentos=[{"titulo": "Prueba", "url": "https://example.org/"}])
        self.data["ejercicios"][1]["cierre"] = "2099-01-01T10:00:00-05:00"
        self.data["ejercicios"][1].update(tipo="nuevo", vigencia=2099)
        self.data["ejercicios"][2].update(inicio="2098-01-01T10:00:00-05:00",
                                         cierre="2099-01-01T10:00:00-05:00")
        self.data["ejercicios"][1].update(canales=["Web"], enlaceParticipacion="https://example.org/")
        self.data["ejercicios"][2].update(canales=["Web"], enlaceParticipacion="https://example.org/")
        for key in ("inicio", "cierre"):
            del self.data["ejercicios"][3][key]

    def test_migracion(self):
        old = dict(version="0.2.0", dependencias=[dict(id="demo", nombre="Demo", ambito="regional")],
                   centrosZonales=[dict(id="zona", nombre="Zona", dependencia="demo")],
                   tipos=[dict(id="test", nombre="Prueba")], secciones=[], ejercicios=[])
        row = {k: v for k, v in self.row.items() if k not in ("areas", "regionales", "centrosZonales", "cobertura")}
        old["ejercicios"].append(dict(row, centroZonal="zona", modalidad="Virtual"))
        migrated = migrate(old)
        self.assertEqual(migrated["ejercicios"], [dict(row, centrosZonales=["zona"], areas=[],
                                                       regionales=["demo"], cobertura="territorial")])
        self.assertEqual(migrate(migrated), migrated)

    def test_demo(self):
        demo = DEMO.read_text(encoding="utf-8")
        drupal = DRUPAL.read_text(encoding="utf-8")
        self.assertIn(drupal.replace("<h2>Espacios de participación</h2>", "<h1>Espacios de participación</h1>"), demo)
        self.assertNotRegex(drupal, r"<(?:html|head|body)\b")
        data = Block(demo).read()
        self.assertIn(Block(self.source).replace(data), drupal)
        self.assertEqual(Block(self.source).read(), json.loads(DATA.read_text(encoding="utf-8")))
        self.assertFalse(any(row["id"].startswith("demo-") for row in Block(self.source).read()["ejercicios"]))
        self.assertGreaterEqual(len(data["ejercicios"]), 24)
        self.assertEqual(len({row["seccionPrincipal"] for row in data["ejercicios"]}), 6)

    def test_exportacion(self):
        editions = [{"estadoEditorial": state, "interno": "Privado", "ejercicio": row}
                    for state, row in zip(["borrador", "publicado", "retirado"], self.data["ejercicios"])]
        public = project(self.data, editions)
        self.assertEqual(public["ejercicios"], [self.data["ejercicios"][1]])
        self.assertNotIn("Privado", json.dumps(public))

    def test_delimitadores(self):
        formatted = self.source.replace("<!-- PARTICIPA_DATA_START -->", "<!--\n PARTICIPA_DATA_START-->")
        formatted = formatted.replace('type="application/json"', 'data-list-item-id="x" type="application/json"')
        block = Block(formatted)
        updated = block.replace(self.data)
        self.assertEqual(Block(updated).read(), self.data)
        self.assertEqual(updated[:block.start], formatted[:block.start])
        self.assertTrue(updated.endswith(formatted[block.end:]))
        self.assertNotIn("</script><img", updated)
        for bad in [formatted * 2, formatted.replace("PARTICIPA_DATA_END", "x"),
                    formatted + '<script type="application/json">{}</script>']:
            with self.assertRaises(ValueError):
                Block(bad)

    def test_seguridad(self):
        for extra in [{"estadoEditorial": "borrador"}, {"interno": True}, {"id": "test-1"},
                      {"seccionPrincipal": "6.2.6"}, {"centrosZonales": ["otro"]},
                      {"regionales": ["antioquia"]}, {"areas": ["nueva", "nueva"]},
                      {"retroalimentacion": "resultados-publicados"}, {"cierre": self.row["inicio"]},
                      {"enlaceParticipacion": "javascript:alert(1)"}, {"cierre": "fecha inválida"},
                      {"dependencia": "desconocida"}, {"enlaceParticipacion": "https://a@b.test"}]:
            with self.subTest(extra=extra), self.assertRaises((ValueError, ValidationError)):
                validate({**self.data, "ejercicios": [{**self.row, **extra}, self.data["ejercicios"][1]]})

    def test_aislamiento(self):
        chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        checks = Path(__file__).with_name("aislamiento.js").read_text(encoding="utf-8")
        for zoom in (1, 2):
            with self.subTest(zoom=zoom), tempfile.TemporaryDirectory() as folder:
                profile = Path(folder) / "Default"
                profile.mkdir()
                preferences = {"partition": {"default_zoom_level": {"x": math.log(zoom, 1.2)}}}
                (profile / "Preferences").write_text(json.dumps(preferences), encoding="utf-8")
                page = Path(folder) / "aislamiento.html"
                page.write_text('<!doctype html><meta charset="utf-8"><h1>Drupal</h1><div class="field">' +
                                DRUPAL.read_text(encoding="utf-8") + '</div><script>' + checks + '</script>',
                                encoding="utf-8")
                result = subprocess.run([chrome, "--headless", "--disable-background-networking",
                                         "--no-first-run", "--user-data-dir=" + folder,
                                         "--force-device-scale-factor=1", "--window-size=1440,1000",
                                         "--dump-dom", page.as_uri() + "?zoom=" + str(zoom)],
                                        capture_output=True, text=True, timeout=40, check=True)
                report = result.stdout.split("<output>")[-1].split("</output>")[0][:350]
                self.assertTrue('data-isolation="ok"' in result.stdout, report)
                print(report)

    def test_navegador(self):
        chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "prueba.html"
            checks = Path(__file__).with_name("portal.js").read_text(encoding="utf-8")
            file.write_text('<!doctype html><html lang="es"><meta charset="utf-8"><title>Pruebas</title>'
                            '<body><h1>Título de Drupal</h1><script>const start = performance.now()</script>' +
                            Block(self.source).replace(self.data) + '<script>' + checks + '</script></body></html>',
                            encoding="utf-8")
            result = subprocess.run([chrome, "--headless", "--disable-background-networking",
                                     "--no-first-run", "--user-data-dir=" + folder + "/chrome",
                                     "--virtual-time-budget=4000", "--dump-dom",
                                     file.as_uri() + "?seccion=6.2.3&ambito=regional&area=demo&centro=zona&otro=1"],
                                    capture_output=True, text=True, timeout=30, check=True)
            report = result.stdout.split("<output>")[-1].split("</output>")[0]
            self.assertTrue('data-test="ok"' in result.stdout, report[:500])
            print(report[:150])


if __name__ == "__main__":
    unittest.main()
