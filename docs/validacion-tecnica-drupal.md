# Validación técnica de Drupal

La fase 1 fue superada según los resultados confirmados por el equipo del proyecto en el portal institucional del ICBF con el formato Full HTML. [Prueba institucional](https://www.icbf.gov.co/prueba-tecnica-menu-participa?prueba=ok)

| Capacidad | Resultado confirmado |
| --- | --- |
| CSS personalizado | Correcto. |
| JavaScript inline y ejecución automática | Correctos. |
| Eventos de interacción | Correctos. |
| JSON embebido mediante `script type="application/json"` | Correcto. |
| Atributos `data-*` | Correctos. |
| Lectura de parámetros URL | Correcta. |
| `localStorage` en Drupal | Correcto en el entorno probado. |
| Acordeones nativos `details` y `summary` | Correctos. |
| Código después de editar y guardar | Se conservó. |
| Comentarios delimitadores del JSON | Se conservaron. |

## Cambios de formato de CKEditor

CKEditor modifica sangría, espacios y saltos de línea. También añade `data-list-item-id` a los elementos de listas. Estas transformaciones conservaron las funcionalidades probadas. La extracción y la sustitución de datos deben identificar el bloque por la estructura HTML, su tipo, su identificador único y los comentarios `PARTICIPA_DATA_START` y `PARTICIPA_DATA_END`, admitiendo espacios alrededor del texto de los comentarios.

## Decisión de arquitectura

La página pública se implementará con HTML5 semántico, CSS encapsulado, JavaScript Vanilla y JSON embebido, con navegación contextual por parámetros URL. El portal renderizará con sus propios datos, independientemente de `localStorage`, y el código se aislará del tema y los scripts de Drupal. El bloque JSON tendrá un identificador estable y único. El diseño y el esquema público se someterán a aprobación antes de implementar Participa Manager y automatizar la generación del fragmento Full HTML.

La persistencia del futuro gestor requiere una prueba independiente bajo `file://`. Esa prueba debe guardar un dato ficticio, recargar, cerrar y volver a abrir el mismo archivo en cada navegador objetivo, comprobar la recuperación y registrar qué ocurre con almacenamiento bloqueado. El resultado obtenido en Drupal corresponde a su origen web.

El fragmento de publicación incluirá solo contenido autorizado para difusión pública. Los borradores, el material reservado y los metadatos administrativos permanecerán en el flujo de trabajo interno.

Los resultados anteriores corresponden a la prueba técnica. La página pública requiere sus propias comprobaciones de seguridad, accesibilidad, rendimiento y compatibilidad con el tema Drupal antes de publicarse.

## Revisión local 0.2

En Chrome se verificaron el árbol de accesibilidad de las cuatro pestañas, el cambio con teclado, el historial, los controles etiquetados y el reflujo a 320 píxeles. Las pruebas del bloque de datos toleran espacios y saltos de línea en los delimitadores y atributos adicionales. El fragmento de producción delega el título principal y la navegación al tema.

Queda pendiente comprobar la versión 0.2 en un borrador institucional tras guardar con CKEditor. Verificar allí que se conserva un único título principal, que las pestañas y filtros responden con teclado y lector de pantalla, que el anuncio de resultados funciona y que los estilos del tema mantienen el contraste y el reflujo con zoom.
