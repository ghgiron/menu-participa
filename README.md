# Menú Participa del ICBF

El proyecto organiza el portal público de participación ciudadana y su gestor offline. La prueba de **Full HTML** superó la validación institucional. El diseño de «Espacios de participación» y su esquema JSON requieren aprobación antes de desarrollar Participa Manager.

## Estructura

| Ruta | Propósito |
| --- | --- |
| `01-referencias/` | Lineamientos y materiales de consulta del proyecto. |
| `02-portal-publico/` | Prueba de compatibilidad y futuro código del portal público. |
| `03-gestor-offline/` | Futuro código del gestor offline. |
| `04-datos/` | Insumos y datos de trabajo locales. |
| `05-backups/` | Copias de seguridad locales. |
| `06-publicaciones/` | Artefactos preparados para publicación. |

Git conserva las carpetas vacías mediante archivos `.gitkeep`. El contenido de referencias, datos, respaldos y publicaciones se excluye por defecto. Para versionar material autorizado, revisa su contenido y agrega una excepción específica en `.gitignore`. El archivo preexistente `consulta-ciudadana.html` permanece en la copia de trabajo local.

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

La prueba usa texto ficticio, funciona sin dependencias externas y sus botones solo modifican el contenido visible de la página.
