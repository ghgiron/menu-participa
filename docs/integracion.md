# Integración de Espacios de participación y Participa Manager

## Contrato propuesto 0.4.0

El [esquema JSON](../04-datos/schema.json) distingue el registro de edición local, definido en `$defs.edicion`, de la raíz pública de [contenidos.json](../04-datos/contenidos.json). El gestor queda pendiente de la aprobación del diseño y del esquema. Las fichas técnicas orientan la clasificación, los canales, los tiempos, el título web, el resumen, las instrucciones, los anexos y la devolución. La presentación del procedimiento contempla actividades presenciales y virtuales.

### Reglas de publicación propuestas

La ficha de identificación y clasificación sustenta la dependencia y la sección principal. Los apartados sobre incidencia, metodología, accesibilidad, contenidos y devolución orientan los siguientes requisitos de publicación. Los anexos de análisis y tratamiento de aportes sirven para identificar los resultados y compromisos que se pueden divulgar. Estas reglas de producto quedan sujetas a aprobación.

| Condición | Campos y reglas |
| --- | --- |
| Obligatorios para publicar | `id` único e inmutable, `titulo`, `descripcion`, `ambito`, `dependencia`, `seccionPrincipal`, `tipo`, `vigencia`, `objetivo`, `alcance`, `gruposValor`, `retroalimentacion`, `areas`, `cobertura`, `regionales` y `centrosZonales`. Conservar el identificador al editar. El alcance explica qué se puede modificar. |
| Clasificación opcional | `seccionesRelacionadas` admite otras secciones del catálogo sin repetir la principal. Cada centro debe pertenecer a una regional vinculada al ejercicio. Las etiquetas ayudan a buscar. |
| Actividad | Inicio y cierre son opcionales. Con enlace de participación se exigen ambos y al menos un canal. El catálogo determina las modalidades que requieren lugar. |
| Eventos | Cada evento anidado necesita identificador único, título, inicio, cierre y modalidad. Lugar según modalidad y enlace HTTPS opcional. El calendario de Eventos agrupa cada sesión por su propio mes. |
| Información de apoyo | Instrucciones, canales, contacto público institucional, ajustes de accesibilidad, fecha de publicación y actualización son opcionales. Usar solo texto apto para divulgación. |
| Documentos, publicaciones y resultados | Cada recurso anidado tiene título y URL HTTPS. La fecha es opcional. Los resultados publicados requieren al menos un recurso y viceversa. Los compromisos se registran como textos públicos. |

### Tres estados independientes

- **Editorial**. El sobre de edición local usa `borrador`, `publicado` o `retirado`. La función `project` recibe catálogos públicos y ediciones, selecciona únicamente el objeto `ejercicio` publicado y valida una lista cerrada de campos. Los metadatos del sobre quedan fuera del fragmento. Un campo administrativo dentro de la ficha provoca un error de validación.
- **Retroalimentación**. La ficha pública indica `pendiente`, `en-analisis` o `resultados-publicados`. El cierre por fecha no implica que existan resultados.
- **Temporal**. Calcular `proximo`, `abierto`, `finalizado` o `sin-fecha` con fechas ISO 8601 con segundos y desplazamiento `-05:00`. Mostrar en America/Bogota. La vigencia es el año de clasificación.

El inicio es inclusivo y el cierre exclusivo. Un ejercicio con inicio futuro es próximo. Al llegar el cierre pasa a finalizado. Con solo inicio se mantiene abierto desde ese instante y con solo cierre se considera abierto hasta el cierre. Sin fechas de actividad figura como «Sin fecha». Se calcula al cargar y al cambiar la selección y al pasar un límite horario. El botón de participación exige un ejercicio abierto y un enlace válido. Para entrar a un evento también debe estar abierta la sesión. La fecha de publicación y la última actualización son informativas.

El listado prioriza los abiertos y próximos, luego los registros sin fecha y finalmente el histórico por cierre descendente. La agenda ordena por inicio ascendente y agrupa por mes. En ausencia de inicio utiliza el cierre. El listado agrupa los recursos en el ejercicio maestro. Ver detalles muestra primero el acordeón de la pestaña activa.

Para migrar la propuesta 0.1.0, separar la primera entrada de `secciones` en `seccionPrincipal` y el resto en `seccionesRelacionadas`. Incorporar el catálogo `centrosZonales`, completar los campos requeridos con la ficha autorizada y validar antes de cambiar la versión. El archivo público inicial estaba vacío. Las URL antiguas con `estado=vigente` seleccionan Abierto.

## Generación y lectura

1. Cargar los catálogos aprobados. Los identificadores de tipos y dependencias son estables y usan minúsculas sin tildes, números y guiones. Mantener privado el archivo de edición. La validación estructural requiere además revisión humana del contenido y los enlaces.
2. Proyectar los campos autorizados y validar contra la raíz del esquema. Comprobar referencias, identificadores, intervalos y URL. Resolver cualquier error antes de guardar. La herramienta local recibe únicamente la proyección pública.
3. Localizar en la plantilla un solo `script` de tipo `application/json` con identificador `participa-data`, entre los comentarios `PARTICIPA_DATA_START` y `PARTICIPA_DATA_END`. Rechazar duplicados, delimitadores invertidos y contenido intermedio inesperado. Ignorar espacios alrededor del texto de los comentarios y cambios de sangría o atributos ajenos.
4. Serializar mediante JSON y sustituir cada signo menor que por la secuencia literal `\u003c`. Reemplazar únicamente el contenido del script y verificar que el JSON leído coincide con la proyección. Consultar [la implementación de referencia](../herramientas/fragmento.py).
5. Presentar el archivo resultante para revisión y pegado manual en Drupal. Al importar una copia editada en CKEditor, recuperar solo los datos públicos. Conservar la base privada del gestor por separado y validar su persistencia bajo `file://` siguiendo la [prueba pendiente](validacion-tecnica-drupal.md).

## Catálogos y cardinalidad V0.4

Cada archivo de [catálogos](../04-datos/catalogos) contiene una versión y una lista de registros. La función de proyección ordena por `orden` ascendente, conserva referencias inactivas y publica solo los campos de consulta. Al cambiar una denominación se conserva la clave técnica. El código oficial permanece nulo si falta evidencia. En secciones, conservar los seis códigos 6.2.1–6.2.6 y su correspondencia normativa. Los identificadores se interpretan dentro de su catálogo. El mismo identificador en dos catálogos permite expresar funciones distintas.

Cada ejercicio conserva exactamente una dependencia y su ámbito organizativo. Las áreas temáticas se justifican en la ficha. Una cobertura territorial tiene una o varias regionales. Cada centro zonal depende de una de ellas. Una cobertura nacional tiene listas territoriales vacías y aparece sin filtro regional. Para seleccionar una regional se exige una vinculación explícita. La cobertura sin definir preserva casos pendientes de clasificación. Los arrays son obligatorios, admiten listas vacías donde corresponda y excluyen repetidos.

Las modalidades, sus nombres y la necesidad de lugar se resuelven por identificador. Las pestañas se activan con `pestana` y se ordenan como el catálogo de tipos. El grupo `ejercicio` compara el identificador con `tipo`. Los otros grupos consultan los recursos anidados y mantienen el vínculo con el ejercicio. Se reserva `todos` al control general. Para añadir un tipo de ejercicio basta con una nueva entrada de grupo ejercicio y una ficha publicada que lo use. Las tres pestañas de recursos iniciales son categorías de interfaz. La tipología oficial de ejercicios queda pendiente de entrega.

Al retirar una entrada, conservar su clave y marcar `activo` como falso. Mantener las referencias históricas y ofrecer solo entradas activas para nuevas asignaciones en el futuro gestor. Antes de publicar, validar el esquema y las relaciones, después regenerar el fragmento y las demostraciones. El gestor podrá aplicar la misma proyección desde los catálogos editados sin cambiar la presentación.

## Migración de V0.3.1

Ejecutar desde la raíz con un archivo de salida nuevo.

```sh
python3 -m herramientas.migrar_v04 04-datos/anterior.json 04-datos/migrado.json
```

La entrada es la proyección pública con versión 0.2.0. El proceso copia los registros, mantiene sus identificadores y recursos, convierte las etiquetas de modalidad en claves estables y pasa el centro singular a una lista. Propone el área o la regional de la dependencia anterior como primera asociación según su ámbito. Una dependencia misional queda con cobertura sin definir. Revisar esas asociaciones antes de publicar. Un conflicto de identificadores o de metadatos interrumpe la conversión. Los datos 0.4.0 válidos se devuelven equivalentes. Integrar cualquier entrada adicional de un archivo migrado en su catálogo fuente antes de regenerar el fragmento.

## Consulta y URL

Los menús desplegables admiten un valor por dimensión. Las dimensiones se intersectan. En listas del ejercicio basta la coincidencia de cualquiera de sus referencias. Las opciones de cada menú conservan su etiqueta y se pueden elegir aunque la combinación actual deje el listado vacío. El recuento se muestra de forma general sobre los resultados. Las opciones de catálogo se ordenan alfabéticamente en español. Las vigencias y los años aparecen de mayor a menor y los meses siguen el calendario. Área misional, Regional y Dependencia responsable permiten buscar sin distinguir tildes ni mayúsculas. La consulta territorial llega hasta la regional. El contrato conserva las relaciones de centro zonal.

- `misional`, `regional`, `responsable`, `seccion`, `tipo`, `modalidad`, `vigencia` y `estado` filtran fichas. `q` busca sin distinguir mayúsculas ni tildes.
- En enlaces anteriores, cuando llega `centro` sin `regional`, la consulta recupera la regional del centro si figura en el catálogo. La selección regional explícita tiene prioridad. Al actualizar los filtros se retira `centro` de la URL.
- `ambito` y `area` en enlaces anteriores siguen refiriéndose al ámbito de la dependencia y a su identificador. Al actualizar la URL, area se convierte en responsable. El chip correspondiente permite retirar el filtro de origen. `origen` conserva la sección inicial.
- `consulta` selecciona el ID de pestaña. `pagina` representa bloques acumulados de ocho tarjetas. `vista=calendario` combina `anio`, `mes`, `desde` y `hasta` con extremos inclusivos. El año de actividad se deriva del inicio o del cierre en Bogotá, independientemente de la vigencia del maestro. Eventos utiliza la fecha y modalidad de la sesión.
