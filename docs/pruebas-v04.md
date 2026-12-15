# Pruebas de aceptación de la V0.4

El 14 de diciembre de 2026 se completaron las siete pruebas de `python3 -m unittest pruebas.portal -v` en 12,59 s. La ejecución local de Chrome midió 140 ms para cargar y representar la primera página de una colección de 500 ejercicios de prueba. Es una medición puntual.

## Resultados de la revisión inicial

| Caso | Resultado observado |
| --- | --- |
| Búsqueda | Al escribir DIALOGO se recuperó el título con tilde tras la espera de 250 ms. El contador y la URL cambiaron sin pulsar Buscar. Borrar conservó los demás filtros. |
| Combinación | Área, regional, centro, responsable, sección, modalidad, tipo, estado, vigencia y texto coincidieron en un único ejercicio. Al cambiar el estado se mostró la vista vacía. |
| Catálogos | Aparecieron una nueva área, una pestaña de tipo nuevo y la vigencia 2099 en primer lugar sin cambiar la presentación. Una regional inactiva mantuvo su histórico. Las opciones sin coincidencias indicaron cero resultados. |
| Navegación | Se conservaron el origen y parámetros ajenos. Atrás y Adelante restauraron las selecciones. Retirar la regional eliminó el centro. |
| Agenda | Se distinguieron el año de la actividad y la vigencia. Se verificaron el mes vacío, los extremos inclusivos de fechas y la consulta histórica. |
| Teclado y paginación | La flecha derecha desplazó el foco a Eventos. Al ampliar de 8 a 16 tarjetas el foco pasó al noveno título. |
| Integridad | Se validaron esquema, proyección pública, enlaces y bloque JSON único. La producción quedó sin ejercicios y cada demo contiene 24. |
| Migración | Se compararon las proyecciones de producción y demostración del commit `5647854` con la conversión. Se conservaron los 24 ejercicios de demostración, sus sesiones y recursos al normalizar las modalidades y el centro zonal. |

## Ejemplo reproducible

Abre la [demostración](../02-portal-publico/demo-espacios-participacion.html) y añade `?misional=primera-infancia&regional=amazonas&vigencia=2026`. El listado muestra un ejercicio. Añade `&consulta=eventos&vista=calendario` para ver las dos sesiones del mismo registro.

## Aislamiento y alcance

Las 96 combinaciones de raíces de 10, 12, 14 y 16 px, seis anchos de contenedor, dos condiciones de estilos globales y zoom del 100 % y 200 % conservaron la escala. Se observaron dos columnas desde 856 px y una por debajo. Los controles visibles midieron al menos 44 px. La demo se revisó a 320, 375, 390, 768, 1024 y 1440 px sin desbordamiento horizontal. Consulta las capturas de [escritorio](capturas/escritorio.png) y [móvil](capturas/movil.png).

La simulación local reproduce interferencias de Drupal y Bootstrap. La aprobación institucional previa cubre V0.3.1. Queda pendiente revisar la V0.4 en Full HTML tras guardar y volver a editar, comprobar los anuncios con lector de pantalla y obtener la aprobación definitiva. El portal institucional permanece sin cambios.

## Ajuste de los desplegables

La consulta pública llega hasta Regional. Las pruebas de navegador cubren las URL anteriores con centro zonal, el orden alfabético, la búsqueda interna sin tildes, el estado sin coincidencias y el manejo con flechas, Intro y Escape. Los catálogos y registros mantienen sus asociaciones originales.

La inspección visual comprobó la apertura con ratón a 1440 px y con toque a 390 y 320 px. A 390 px se comprobó que buscar «amazo» y tocar Amazonas aplica el filtro regional. Consulta el desplegable de [Dependencia responsable en escritorio](capturas/desplegable-escritorio.png) y el de [Regional en móvil](capturas/desplegable-movil.png).

La prueba de Vigencia confirma que las opciones muestran solo sus etiquetas y siguen disponibles cuando la combinación activa produce un único resultado.
