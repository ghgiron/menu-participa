# Menú Participa del ICBF

El proyecto organiza el portal público de participación ciudadana y su gestor offline. La prueba de **Full HTML** superó la validación institucional. El diseño de «Espacios de participación» y su esquema JSON requieren aprobación antes de desarrollar Participa Manager.

## Estructura

| Ruta | Propósito |
| --- | --- |
| `01-referencias/` | Lineamientos y materiales de consulta del proyecto. |
| `02-portal-publico/` | Prueba de compatibilidad y fragmentos Full HTML listos para revisión. |
| `03-gestor-offline/` | Futuro código del gestor offline. |
| `04-datos/` | Esquema y datos públicos versionados. Los demás insumos son locales. |
| `05-backups/` | Copias de seguridad locales. |
| `06-publicaciones/` | Artefactos preparados para publicación. |

Git conserva las carpetas vacías mediante archivos `.gitkeep`. El contenido de referencias, datos, respaldos y publicaciones se excluye por defecto. Para versionar material autorizado, revisa su contenido y agrega una excepción específica en `.gitignore`. El archivo preexistente `consulta-ciudadana.html` permanece en la copia de trabajo local.

## Vista previa 0.3.1

Abre la [demostración local](02-portal-publico/demo-espacios-participacion.html) en un navegador. Incluye 24 ejemplos ficticios. Los enlaces de ejemplo apuntan a example.org. [Escritorio](docs/capturas/escritorio.png) · [Móvil](docs/capturas/movil.png)

El título se configura directamente en el marcado de `.mp-heading`. La demo local utiliza `h1`. Los fragmentos Drupal utilizan `h2` bajo el título principal del tema. Si el tema ya muestra el mismo texto, añade el atributo `hidden` al `h2` del componente. Si el componente aporta el título principal, cambia ambas etiquetas del título a `h1`. Consulta las [mediciones, las capturas comparativas y el patrón de aislamiento](docs/aislamiento-v031.md).

Prueba las pestañas con las flechas, Inicio y Fin. Selecciona ámbito, dependencia, centro zonal y vigencia. Abre Más filtros para elegir sección, tipo y estado. Quita cada filtro con su botón. Prueba `?seccion=6.2.3&ambito=regional&consulta=eventos`. En Eventos, cambia a Calendario para ver las sesiones por fecha. La pestaña Resultados abre la devolución y los compromisos.

Para probar en un borrador Full HTML usa el [fragmento de demostración](02-portal-publico/demo-drupal.html). Consulta la [regresión de aislamiento](docs/aislamiento-v031.md), el [checklist institucional](docs/pruebas-v03.md), el [diccionario de datos](docs/diccionario-de-datos.md) y la [solicitud de fase 3](docs/fase-3.md).

## Espacios de participación

Al comenzar una sesión, consulta los [requerimientos completos y decisiones aprobadas](docs/requerimientos.md), la [validación institucional](docs/validacion-tecnica-drupal.md) y el [contrato de integración propuesto](docs/integracion.md). Registra en los requerimientos las nuevas decisiones cuando se aprueben.

1. Crea la página en la ruta provisional `/participa/espacios-de-participacion`. Copia todo el [fragmento central](02-portal-publico/espacios-participacion.html) en el modo fuente de Full HTML. Este fragmento funciona sin compilación, peticiones de datos ni almacenamiento local. Usa Montserrat si está disponible en el tema y una fuente del sistema como respaldo.
2. Agrega el [componente de inicio](02-portal-publico/componente-home.html) en el home del Menú Participa. Conserva el Canal de Interacción Deliberatoria y la navegación del tema.
3. En cada sección temática pega el bloque de estilos del [componente contextual](02-portal-publico/componente-acceso-contextual.html) y solo el elemento `section` correspondiente, identificado por su número y título. Si cambia la ruta, actualiza ambos componentes. Cada acceso conserva un único listado central.
4. En un borrador, guarda y abre de nuevo el código fuente. Verifica los delimitadores, las etiquetas, la jerarquía de títulos frente al tema y el funcionamiento de los filtros. Prueba `?seccion=6.2.3&ambito=regional` y la navegación atrás y adelante. La barra de direcciones permite compartir la selección.

La entrega inicial tiene cero ejercicios. Los [catálogos oficiales](04-datos/catalogos) incluyen las áreas misionales, las regionales y los centros zonales. Quedan pendientes los códigos internos, los tipos autorizados y el contenido que se apruebe para publicación. Las seis secciones corresponden a la ficha técnica. Los datos sintéticos se generan temporalmente en las pruebas.

## Validación local

Solo las herramientas de desarrollo requieren Python 3.11 o posterior con `jsonschema[format-nongpl]` 4.x. Para las pruebas de navegador se usa Chrome. Fuera de macOS define `CHROME` con la ruta al ejecutable.

```sh
python3 -m pip install 'jsonschema[format-nongpl]>=4.20,<5'
python3 herramientas/fragmento.py
python3 -m herramientas.demo
python3 -m unittest pruebas.portal -v
```

Tras actualizar los datos públicos, ejecuta `python3 herramientas/fragmento.py --actualizar` para proyectar los catálogos activos en contenidos.json y sustituir el JSON del fragmento. Regenera la demo con `python3 -m herramientas.demo` antes de ejecutar las pruebas. El generador usa la fecha de Bogotá del día de ejecución y sustituye los registros y catálogos de ejemplo solo en la demo. Revisa los cambios y repite las comprobaciones. El navegador abre el HTML directamente. Para evaluar reflujo y zoom locales usa una página de prueba con viewport móvil o la vista previa de Drupal.

## Flujo de trabajo

1. Usa `develop` para preparar y validar cambios. En una copia existente, ejecuta `git switch develop` y `git pull --ff-only` para actualizarla.
2. Antes de cada commit, revisa `git diff --cached --stat` y `git diff --cached`. El repositorio es público. Incluye solo contenido autorizado para publicación y registra cada funcionalidad en un commit descriptivo.
3. Tras validar los cambios, sincroniza `develop` con `git push -u origin develop`. Si GitHub rechaza la actualización por cambios remotos, integra esos cambios antes de volver a intentar el envío.
4. Reserva `main` para versiones estables. Obtén la aprobación del usuario antes de fusionar cambios en esa rama.

Las versiones siguen SemVer (`MAYOR.MENOR.PARCHE`). Incrementa MAYOR ante cambios incompatibles, MENOR al agregar funcionalidad compatible y PARCHE al corregir errores de forma compatible. Registra los cambios pendientes en [CHANGELOG.md](CHANGELOG.md) y asígnales versión y fecha al aprobar una publicación estable.

## Prueba de compatibilidad con Drupal

La [validación técnica institucional](docs/validacion-tecnica-drupal.md) registra las capacidades confirmadas y el comportamiento de CKEditor. Estos pasos permiten repetir las comprobaciones del fragmento local.

1. Abre [test-compatibilidad-drupal.html](02-portal-publico/test-compatibilidad-drupal.html) en el navegador para observar el resultado esperado. Usa el código fuente del archivo para el siguiente paso.
2. En un borrador de Drupal, selecciona **Full HTML**. Si el editor ofrece un modo **Código fuente**, ábrelo y pega solo el fragmento comprendido entre `INICIO DEL FRAGMENTO PARA DRUPAL` y `FIN DEL FRAGMENTO PARA DRUPAL`. Guarda el borrador y abre la página renderizada.
3. En la página renderizada, comprueba cada prueba según la tabla. Reduce el ancho de la ventana para revisar la redistribución de las tarjetas.
4. Abre de nuevo el código fuente del campo guardado y anota qué etiquetas y atributos se conservaron, cambiaron o desaparecieron. Si algo se conserva pero falla al renderizar, registra el comportamiento y cualquier mensaje pertinente de la consola del navegador.
5. Comparte el resultado de cada prueba, el navegador utilizado y la versión de Drupal si está disponible. Revisa el borrador sin publicarlo.

| Prueba | Resultado esperado |
| --- | --- |
| Enlace interno | Lleva a la sección «Destino del enlace interno». |
| HTML nativo | La tabla mantiene sus encabezados y el bloque desplegable se abre y se cierra. |
| Bloque `<style>` | Las tarjetas se ven en dos columnas cuando hay espacio y en una en pantallas estrechas. |
| Atributo `style` | El recuadro tiene un borde morado y fondo claro. |
| Bloque `<script>` | El primer estado muestra «Script ejecutado. Pulsa el botón.» al cargar y «El botón ejecutó el controlador.» tras pulsarlo. |
| Atributo `onclick` | El segundo estado cambia a «Controlador inline ejecutado.» al pulsar su botón. |
| Datos y contexto | Abre con `?prueba=ok` y comprueba JSON, atributo personalizado y parámetro de la URL. |

Revisa en la consola si la política CSP bloquea estilos o scripts. Comprueba después del guardado que siguen funcionando los controles del tema y que CKEditor conserva los dos comentarios del bloque de datos.

La prueba usa texto ficticio, funciona sin dependencias externas y sus botones solo modifican el contenido visible de la página.
