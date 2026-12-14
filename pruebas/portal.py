"""Pruebas locales con datos ficticios generados en un directorio temporal."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from jsonschema.exceptions import ValidationError
from herramientas.fragmento import Block, DATA, HTML, validate


class Portal(unittest.TestCase):
    def setUp(self):
        self.source = HTML.read_text(encoding="utf-8")
        self.data = json.loads(DATA.read_text(encoding="utf-8"))
        self.data["dependencias"] = [{"id": "demo", "nombre": "Prueba ficticia", "ambito": "regional"}]
        self.data["tipos"] = [{"id": "test", "nombre": "Prueba"}]
        self.data["ejercicios"] = [
            {"id": f"test-{i}", "titulo": f"Ejercicio ficticio {i}",
             "inicio": "2000-01-01T09:00:00-05:00", "cierre": "2001-01-01T09:00:00-05:00"}
            for i in range(500)
        ]
        self.row = self.data["ejercicios"][0]
        self.row.update(titulo="Diálogo ficticio", dependencia="demo", ambito="regional",
                        secciones=["6.2.3", "6.2.6"], vigencia=2000, tipo="test",
                        descripcion="</script><img src=x onerror=alert(1)>",
                        documentos=[{"titulo": "Prueba", "url": "https://example.org/"}])
        self.data["ejercicios"][1]["cierre"] = "2099-01-01T10:00:00-05:00"
        self.data["ejercicios"][2].update(inicio="2098-01-01T10:00:00-05:00",
                                         cierre="2099-01-01T10:00:00-05:00")
        self.data["ejercicios"][3] = {"id": "test-3", "titulo": "Prueba sin fecha"}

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
                      {"enlaceParticipacion": "javascript:alert(1)"}, {"cierre": "fecha inválida"},
                      {"dependencia": "desconocida"}, {"enlaceParticipacion": "https://a@b.test"}]:
            with self.subTest(extra=extra), self.assertRaises((ValueError, ValidationError)):
                validate({**self.data, "ejercicios": [{**self.row, **extra}, self.data["ejercicios"][1]]})

    def test_navegador(self):
        chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "prueba.html"
            checks = Path(__file__).with_name("portal.js").read_text(encoding="utf-8")
            file.write_text('<!doctype html><html lang="es"><meta charset="utf-8"><title>Pruebas</title>'
                            '<body><script>const start = performance.now()</script>' +
                            Block(self.source).replace(self.data) + '<script>' + checks + '</script></body></html>',
                            encoding="utf-8")
            result = subprocess.run([chrome, "--headless", "--disable-background-networking",
                                     "--no-first-run", "--user-data-dir=" + folder + "/chrome",
                                     "--virtual-time-budget=4000", "--dump-dom",
                                     file.as_uri() + "?seccion=6.2.3&ambito=regional&area=demo&otro=1"],
                                    capture_output=True, text=True, timeout=30, check=True)
            self.assertTrue('data-test="ok"' in result.stdout, result.stdout[-450:])
            print(result.stdout.split("<output>")[-1].split("</output>")[0][:150])


if __name__ == "__main__":
    unittest.main()
