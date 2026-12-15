# FASE 3 — OPTIMIZACIÓN UX/UI Y VALIDACIÓN INSTITUCIONAL V0.3

Actúa como un equipo senior especializado en UX/UI, frontend, arquitectura de información, accesibilidad y diseño de servicios digitales gubernamentales.

La versión V0.2 está aprobada preliminarmente en su arquitectura y funcionalidades. Sin embargo, requiere los siguientes ajustes antes de su validación definitiva en Drupal.

## 1. Referencia visual

Analiza nuevamente el archivo `consulta-ciudadana.html`, ubicado en la raíz del proyecto o en la carpeta de referencias.

Identifica y reutiliza su lenguaje visual:

- Encabezados y títulos.
- Tipografía y jerarquías.
- Paleta de colores.
- Iconografía.
- Espaciados.
- Bordes y sombras.
- Componentes interactivos.
- Comportamiento responsive.

El resultado debe sentirse como una extensión natural de las páginas actuales del Menú Participa.

No modificar el archivo original de referencia.

## 2. Dirección de diseño

Implementar una interfaz minimalista, moderna, institucional y limpia.

Aplicar los siguientes principios:

- Menos información inicialmente visible.
- Mayor densidad de información útil.
- Divulgación progresiva mediante acordeones.
- Jerarquía visual clara.
- Uso moderado del color.
- Consistencia entre componentes.
- Lenguaje ciudadano.
- CTA cortos, preferiblemente de dos o tres palabras.

Evitar que la interfaz parezca un repositorio documental o un dashboard administrativo.

## 3. Encabezado principal

Diseñar un encabezado siguiendo la referencia de Consulta Ciudadana.

Incluir título, descripción breve y elementos visuales institucionales cuando corresponda.

Garantizar que exista un único encabezado principal visible, evitando duplicidades con Drupal.

## 4. Microinteracciones y animaciones

Incorporar animaciones discretas mediante CSS y JavaScript nativo:

- Elevación ligera de tarjetas al pasar el mouse.
- Transición del color de los títulos.
- Cambios sutiles en bordes y sombras.
- Transiciones de botones y enlaces.
- Expansión y contracción suave de acordeones.
- Rotación de iconos desplegables.
- Aparición discreta de nuevos registros al seleccionar Mostrar más.
- Retroalimentación visual al aplicar filtros.

Utilizar transiciones de aproximadamente 150 a 250 ms.

Evitar animaciones excesivas, desplazamientos del contenido y efectos que afecten el rendimiento.

Respetar `prefers-reduced-motion` y garantizar que ninguna funcionalidad dependa exclusivamente del hover.

## 5. Tarjetas compactas

Rediseñar las tarjetas para reducir significativamente su altura inicial.

Mostrar inicialmente:

- Dependencia responsable.
- Estado.
- Título del ejercicio.
- Sección de participación.
- Fecha relevante.
- CTA Ver detalles.

Mostrar descripciones extensas, objetivos, alcance, instrucciones, documentos, publicaciones, resultados y compromisos únicamente al expandir el contenido.

Evaluar una distribución de dos columnas en escritorio y una columna en móvil.

Evitar alturas fijas, truncamientos que oculten información esencial y espacios vacíos innecesarios.

Mantener la paginación progresiva existente.

## 6. Filtros y navegación

Mantener las pestañas:

- Todos.
- Eventos.
- Publicaciones.
- Resultados.

Mantener los selectores de ámbito:

- Todos.
- Áreas misionales.
- Regionales.

Dar mayor visibilidad a los filtros principales:

- Vigencia.
- Dependencia, área misional o regional, según corresponda.

La vigencia no debe quedar oculta exclusivamente dentro de los filtros avanzados.

Ubicar los filtros secundarios dentro de un componente desplegable.

Mostrar los filtros activos y permitir eliminarlos individualmente.

Conservar la navegación contextual mediante parámetros URL y la compatibilidad con el historial del navegador.

## 7. Catálogos institucionales

Investigar y verificar en fuentes oficiales del ICBF:

- Todas las direcciones regionales.
- Áreas y dependencias misionales.
- Centros zonales y su relación con las regionales, cuando exista información oficial disponible.

Crear catálogos independientes y versionados dentro de `04-datos/catalogos/`.

Cada registro deberá contemplar:

- Identificador técnico único y estable.
- Código institucional oficial, cuando esté disponible.
- Nombre oficial.
- Ámbito.
- Dependencia superior, cuando corresponda.
- Estado activo o inactivo.
- Fuente oficial.
- Fecha de actualización.

No confundir códigos territoriales DANE con códigos internos del ICBF.

Si no existe un código institucional verificable, utilizar un identificador técnico estable y dejar el código oficial pendiente.

No inventar dependencias, regionales ni códigos.

Implementar selectores dependientes:

Ámbito → Área misional o regional → Centro zonal, cuando corresponda.

Los catálogos deben ser reutilizables por el futuro Participa Manager.

La página pública deberá funcionar sin realizar consultas externas a estos archivos, incorporando los catálogos necesarios dentro del JSON embebido.

## 8. Calendario y agenda

Optimizar la vista cronológica existente.

Incorporar:

- Selector de año.
- Selector de mes.
- Fecha inicial y final.
- Acceso rápido al mes actual.
- Próximas actividades.
- Consulta de actividades históricas.
- Limpieza del rango seleccionado.

Permitir combinar los filtros temporales con regionales, áreas misionales y secciones.

Diferenciar la vigencia institucional del año calendario de realización de un evento.

Conservar la relación entre las sesiones individuales y su ejercicio principal.

Evitar duplicar registros innecesariamente.

Mantener una alternativa accesible en formato de agenda.

## 9. Experiencia móvil

Optimizar especialmente:

- Altura de las tarjetas.
- Distribución de filtros.
- Pestañas.
- Selectores de fechas.
- Acordeones.
- Botones y controles táctiles.
- Legibilidad.
- Desplazamiento vertical.

Evaluar resoluciones de 320, 375, 390, 768, 1024 y 1440 píxeles.

Evitar desplazamiento horizontal involuntario.

## 10. Modelo de datos

Actualizar el esquema JSON únicamente cuando los nuevos requerimientos lo justifiquen.

Conservar la arquitectura de registro maestro por ejercicio.

Generar `docs/diccionario-de-datos.md`, documentando:

- Nombre técnico.
- Nombre visible.
- Descripción.
- Tipo de dato.
- Obligatoriedad.
- Validaciones.
- Visibilidad pública o administrativa.
- Correspondencia con la ficha técnica original.
- Ejemplo de diligenciamiento.

Documentar las relaciones con los catálogos y cualquier cambio respecto a V0.2.

## 11. Demostración y validación Drupal

Actualizar los siguientes archivos:

- `espacios-participacion.html`
- `demo-espacios-participacion.html`
- `demo-drupal.html`
- Componentes de acceso contextual y home, si corresponde.

La demostración deberá conservar los 24 ejercicios ficticios y permitir evaluar todas las funcionalidades.

El archivo `demo-drupal.html` deberá ser un fragmento listo para copiar y pegar mediante Full HTML, sin etiquetas html, head ni body.

Identificar claramente los contenidos ficticios.

Mantener el JSON de producción sin ejercicios ficticios.

## 12. Lenguaje institucional

Utilizar la expresión «niñez y adolescencia», de acuerdo con los lineamientos institucionales del ICBF.

Revisar todos los textos visibles.

## 13. Restricciones técnicas

- HTML, CSS y JavaScript nativo.
- Sin frameworks ni dependencias externas.
- CSS y JavaScript encapsulados.
- Compatibilidad con Drupal y CKEditor.
- Accesibilidad WCAG 2.1 AA como objetivo.
- Preservar los delimitadores del JSON.
- Mantener la seguridad de enlaces y datos.
- No almacenar información reservada en GitHub.
- No modificar directamente Drupal.

## 14. Entregables

- Versión pública V0.3.
- Demostración local actualizada.
- Fragmento de demostración para Drupal.
- Catálogos institucionales verificados.
- Diccionario de datos.
- Capturas de escritorio y móvil.
- Informe de pruebas.
- Checklist de validación institucional.
- README y CHANGELOG actualizados.

Ejecutar pruebas de regresión sobre las funcionalidades existentes.

Sincronizar los cambios autorizados con develop.

## 15. Criterio de cierre

La versión V0.3 debe ofrecer una experiencia más compacta, visualmente consistente, minimalista, accesible y fácil de explorar.

Presentar inicialmente un plan de implementación y posteriormente ejecutar los ajustes.

No iniciar el desarrollo de Participa Manager hasta recibir la aprobación explícita del diseño y del modelo de datos.