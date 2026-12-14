# Integración de Espacios de participación y Participa Manager

## Contrato propuesto 0.1.0

El [esquema JSON](../04-datos/schema.json) distingue el registro de edición local, definido en `$defs.edicion`, de la raíz pública de [contenidos.json](../04-datos/contenidos.json). El gestor queda pendiente de la aprobación del diseño y del esquema. Las fichas técnicas orientan la clasificación, los canales, los tiempos, el título web, el resumen, las instrucciones, los anexos y la devolución. La presentación del procedimiento contempla actividades presenciales y virtuales.

| Grupo | Tratamiento |
| --- | --- |
| Identidad | Generar el `id` una sola vez, conservarlo en cada edición y comprobar unicidad frente al historial local. El título web puede cambiar. El contrato público exige únicamente `id` y `titulo` por ejercicio. |
| Clasificación | Usar los identificadores de los catálogos. Una dependencia requiere su ámbito compatible. La primera sección es la principal y las restantes permiten encontrar el mismo ejercicio desde otros contextos. |
| Contenido | Descripción, instrucciones, lugar, modalidad, tipo y vigencia son opcionales. Los textos son planos. |
| Adjuntos y seguimiento | Asociar documentos, publicaciones y resultados al ejercicio mediante listas de recursos con título, URL HTTPS y fecha opcional. Registrar compromisos como textos públicos. El enlace de participación puede dirigir a un formulario o evento. |
| Edición local | Propuesta de estados `borrador`, `publicado` y `retirado`. Exportar solo el objeto `ejercicio` de cada edición publicada y revisada. Retirar datos reservados, metadatos y recursos pendientes antes de generar cualquier archivo público. |
| Fechas | Usar fecha y hora ISO 8601 con desplazamiento `-05:00`, con segundos. Mostrar en America/Bogota. La vigencia es un año independiente. |

El inicio es inclusivo y el cierre exclusivo. Un ejercicio con inicio futuro es próximo. Al llegar el cierre pasa a finalizado. Con solo inicio se mantiene vigente desde ese instante y con solo cierre se considera vigente hasta el cierre. Sin fechas de actividad figura como «Sin fecha». Se calcula al cargar y al cambiar la selección. La fecha de publicación y la última actualización son informativas.

El listado prioriza los vigentes y próximos, luego los registros sin fecha y finalmente el histórico por cierre descendente. La agenda ordena por inicio ascendente y agrupa por mes. En ausencia de inicio utiliza el cierre. Cada ejercicio aparece una vez y muestra ambos extremos disponibles.

## Generación y lectura

1. Cargar los catálogos aprobados. Los identificadores de tipos y dependencias son estables y usan minúsculas sin tildes, números y guiones. Mantener privado el archivo de edición. La validación estructural requiere además revisión humana del contenido y los enlaces.
2. Proyectar los campos autorizados y validar contra la raíz del esquema. Comprobar referencias, identificadores, intervalos y URL. Resolver cualquier error antes de guardar. La herramienta local recibe únicamente la proyección pública.
3. Localizar en la plantilla un solo `script` de tipo `application/json` con identificador `participa-data`, entre los comentarios `PARTICIPA_DATA_START` y `PARTICIPA_DATA_END`. Rechazar duplicados, delimitadores invertidos y contenido intermedio inesperado. Ignorar espacios alrededor del texto de los comentarios y cambios de sangría o atributos ajenos.
4. Serializar mediante JSON y sustituir cada signo menor que por la secuencia literal `\u003c`. Reemplazar únicamente el contenido del script y verificar que el JSON leído coincide con la proyección. Consultar [la implementación de referencia](../herramientas/fragmento.py).
5. Presentar el archivo resultante para revisión y pegado manual en Drupal. Al importar una copia editada en CKEditor, recuperar solo los datos públicos. Conservar la base privada del gestor por separado y validar su persistencia bajo `file://` siguiendo la [prueba pendiente](validacion-tecnica-drupal.md).

## Parámetros admitidos

Los filtros son `q`, `ambito` (misional o regional), `seccion`, `area` (identificador de dependencia), `tipo`, `vigencia` y `estado` (vigente, proximo, finalizado o sin-fecha). La vista utiliza `vista=lista` o `vista=calendario`. `pagina` representa bloques acumulados de ocho resultados. Los valores desconocidos de catálogo se ignoran. El ejemplo con `area=nutricion` requiere su inclusión en un catálogo autorizado.

## Alcance de las pruebas

La suite usa 500 ejercicios ficticios y un presupuesto local de 1500 ms para la inicialización del listado, con ocho tarjetas visibles. Comprueba filtros combinados, historial, cambios de vista, enlaces, foco de paginación, dimensiones, texto potencialmente ejecutable y sustitución del JSON. La medición excluye el tema y la carga del sitio institucional.

En Chrome se comprobó además el árbol de accesibilidad, la navegación con Tab y el reflujo a 320, 640 y 1280 píxeles. Los pares principales de texto y fondo medidos superan 4,5 a 1. En la vista previa institucional comprobar con lector de pantalla los nombres de controles, el anuncio de resultados y la expansión de los detalles. Verificar zoom al 200 % y 400 %, contraste efectivo del tema, teclado, CSP y persistencia tras volver a guardar.
