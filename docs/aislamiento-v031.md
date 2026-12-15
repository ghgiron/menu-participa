# V0.3.1 · Diagnóstico y aislamiento visual

## Evidencia y método

Se examinó localmente el HTML guardado de la sesión y se encontró un `h1.page-header` del tema, el título interno con `hidden` y el bloque V0.3 con `font: 1rem/1.55`. Las mediciones y las capturas se obtuvieron en perfiles temporales de Chrome sin iniciar sesión. El código autenticado queda fuera del repositorio. [Página pública de prueba](https://www.icbf.gov.co/prueba-tecnica-menu-participa?ambito=misional)

La comparación usa el filtro misional, una ventana de 1440 px, zoom del 100 %, escala de dispositivo 1 y un componente de 1120 px en ambos entornos. El ancho de contenido es 1096 px tras descontar el relleno. Se registraron `getComputedStyle`, medidas del DOM y fuentes de plataforma con Chrome DevTools. Para evaluar el cambio bajo el tema se sustituyó el fragmento exclusivamente en el DOM de la pestaña temporal. La prueba de guardado institucional en CKEditor queda pendiente.

| Medida en píxeles CSS | Local V0.3 | Drupal V0.3 | Local V0.3.1 | Tema Drupal con V0.3.1 en memoria |
|---|---:|---:|---:|---:|
| Raíz del documento | 16 | 10 | 16 | 10 |
| Contenedor y descripción | 16 | 10 | 16 | 16 |
| Encabezado propio | 30 | Oculto | 30 | 30 |
| Título de tarjeta | 19,2 | 12 | 18 | 18 |
| Botón Ver detalles | 14,72 | 9,2 | 15 | 15 |
| Etiqueta de filtro | 14,88 | 9,3 | 14 | 14 |
| Selector | 14,88 | 9,3 | 16 | 16 |
| Dependencia | 14,08 | 8,8 | 14 | 14 |
| Estado | 13,12 | 8,2 | 13 | 13 |
| Altura del botón | 44 | 44 | 44 | 44 |
| Ancho de cada tarjeta | 540 | 543 | 540 | 540 |

| Entorno | Antes | Después |
|---|---|---|
| Tema institucional, escritorio | [V0.3](capturas/drupal-antes.png) | [Previsualización V0.3.1](capturas/drupal-despues.png) |
| Demo local, escritorio | [V0.3](capturas/local-antes.png) | [V0.3.1](capturas/local-despues.png) |
| Tema institucional, móvil | [V0.3](capturas/drupal-movil-antes.png) | [Previsualización V0.3.1](capturas/drupal-movil-despues.png) |

### Causa

La regla de `html` en la línea 2715 de `icbf.css` establece 10 px. El tamaño computado del documento confirma su efecto tras cargar las tres hojas. La escala anterior multiplicaba el tamaño de la raíz por cada valor en rem. Así, 0,92 rem se convertía en 9,2 px y el umbral de dos columnas de 52 rem cambiaba de 832 a 520 px. Las reglas de tipografía, márgenes y formularios de Bootstrap y el tema participan en la cascada. La diferencia medida de escala se explica por la unidad raíz. [icbf.css](https://www.icbf.gov.co/themes/custom/icbf/css/icbf.css) · [style.css, Bootstrap 5.3.3](https://www.icbf.gov.co/themes/custom/icbf/css/style.css) · [main.css](https://www.icbf.gov.co/themes/custom/icbf/dist/css/main.css)

La familia declarada es Montserrat, system-ui, sans-serif. Chrome informó «Montserrat Thin» como familia de plataforma en el tema y «.SF NS» en la demo local para títulos de tarjeta, etiquetas y botones. La familia efectiva depende de las fuentes disponibles en el entorno. Los saltos de línea pueden variar incluso con tamaños idénticos. El componente aprovecha Montserrat cuando está disponible y utiliza el respaldo del sistema sin descargar fuentes adicionales.

## Patrón reutilizable del Menú Participa

1. Definir variables tipográficas, colores, espaciado, dimensiones, radios, bordes, sombras y duración dentro de un contenedor exclusivo. Prefijar variables y selectores. Mantener el tamaño base local de 16 px, interlineado sin unidad y medidas en píxeles CSS. El zoom del navegador amplía estos píxeles.
2. Declarar explícitamente la tipografía de títulos, textos y controles. Usar `em` para detalles ligados al texto del propio elemento, como la distancia del subrayado. Aplicar la única prioridad `!important` del fragmento al atributo `hidden` para protegerlo de reglas de presentación.
3. Dimensionar según el espacio interior mediante consultas de contenedor. Los filtros cambian a 320, 560 y 960 px, las pestañas a 640 px y las tarjetas a 832 px. Con 24 px de relleno horizontal, 855 px exteriores dan una columna y 856 px dan dos. Usar áreas interactivas de al menos 44 px y 48 px con puntero grueso.
4. Elegir el elemento de título en `.mp-heading`. La demo local utiliza `<h1>Espacios de participación</h1>`. El fragmento Drupal utiliza `<h2>Espacios de participación</h2>`. Si el tema ya presenta el mismo título, configurar `<h2 hidden>Espacios de participación</h2>`. La jerarquía de meses y tarjetas deriva de esta elección local. La descripción permanece visible.
5. Conservar el foco visible y las preferencias de movimiento reducido. Revisar con la fuente realmente renderizada y comparar el mismo ancho de contenido antes de ajustar puntos de quiebre.

## Regresión

Ejecutar `python3 -m unittest pruebas.portal -v` con las dependencias de desarrollo descritas en el README. La prueba de aislamiento utiliza perfiles temporales con zoom de Chrome al 100 % y 200 %. Verifica la escala del dispositivo y el cambio de ventana útil de 1440 a 720 px. En el segundo caso el listado se ajusta a una columna.

Las seis pruebas pasaron. La matriz de aislamiento compara cuatro raíces (10, 12, 14 y 16 px), dos escenarios de estilos (base y reglas globales simuladas), seis anchos (320, 390, 720, 855, 856 y 1120 px) y dos niveles de zoom. Las 96 combinaciones verifican tipografía, columnas, separación, iconos, altura de tarjeta y botón y reflujo. A 1120 px la primera tarjeta de la demo midió 167 px de alto, el icono 18 px y el espacio entre columnas 16 px.

También se evaluó la demo a 320, 375, 390, 768, 1024 y 1440 px. En la previsualización móvil bajo el tema, los 390 px de ventana dejaron 360 px de contenedor y 336 px para la tarjeta, con una columna y sin desbordamiento horizontal. El título propio midió 28 px y el de tarjeta 17 px.

Se verificó la igualdad byte a byte de los tres bloques de datos frente a V0.3. La regresión funcional cubre además filtros, navegación, paginación, calendario, accesibilidad básica, exportación y delimitadores. Para cerrar la revisión institucional, guardar en un borrador autorizado, reabrir con CKEditor, comprobar la opción de título elegida y repetir la revisión de teclado, lector de pantalla y zoom bajo el tema.
