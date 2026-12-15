# Diccionario de datos · V0.3

El contrato público conserva la versión 0.2.0. La V0.3 utiliza las relaciones existentes y añade catálogos independientes con su propia versión 0.3.0. El ejercicio es el registro maestro. Una sesión, un documento o un resultado pertenece al ejercicio que lo contiene.

Las referencias A–I remiten a las secciones de la ficha técnica. A identifica al responsable, B clasifica, C describe el objeto y la incidencia, D define la metodología, E contempla accesibilidad, F controla la publicación, G reúne el contenido público, H establece la devolución e I registra el cierre. Los anexos de aportes y tratamiento orientan la devolución y los compromisos. Las reglas de obligatoriedad corresponden a esta propuesta técnica. Los ejemplos son ilustrativos.

## Raíz pública

| Nombre técnico | Nombre visible y descripción | Tipo | Obligatorio y validación | Visibilidad | Origen | Ejemplo |
|---|---|---|---|---|---|---|
| version | Versión del contrato | Texto | Sí, constante | Pública | Técnico | 0.2.0 |
| secciones | Sección del menú | Lista de id y nombre | Sí, seis valores fijos | Pública | B | 6.2.3 · Consulta ciudadana |
| dependencias | Área o regional responsable | Lista de id, nombre y ambito | Sí, referencias únicas | Pública | A | nutricion · Dirección de Nutrición |
| centrosZonales | Centro zonal y regional superior | Lista de id, nombre y dependencia | Sí, solo regionales válidas | Pública | A | amazonas-leticia → amazonas |
| tipos | Tipos de ejercicio autorizados | Lista de id y nombre | Sí, puede estar vacía | Pública | B y G | taller · Taller (demo) |
| ejercicios | Fichas publicadas | Lista de objetos | Sí, admite lista vacía | Pública | A a I | [] |

## Ejercicio

Las fechas y horas usan ISO 8601 con segundos y desplazamiento de Colombia. Ejemplo `2027-02-05T09:00:00-05:00`. Cada texto debe contener caracteres visibles. Un identificador usa minúsculas ASCII, números y guiones entre segmentos.

| Técnico | Nombre visible y descripción | Tipo | Obligatoriedad y validación | Visibilidad | Ficha | Ejemplo |
|---|---|---|---|---|---|---|
| id | Identidad estable del ejercicio | Identificador | Sí, único e inmutable | Pública | Técnico | demo-1 |
| titulo | Título ciudadano | Texto | Sí | Pública | A, G | Entornos seguros |
| descripcion | Resumen del ejercicio | Texto | Sí | Pública | G | Comparte ideas sobre el barrio. |
| ambito | Alcance organizativo | Enum | Sí, misional o regional | Pública | A | regional |
| dependencia | Responsable | Identificador | Sí, debe coincidir con ámbito | Pública | A | amazonas |
| centroZonal | Centro responsable | Identificador | Cuando aplique, pertenece a la regional | Pública | A | amazonas-leticia |
| seccionPrincipal | Sección principal | Código | Sí, catálogo de secciones | Pública | B | 6.2.3 |
| seccionesRelacionadas | Otras secciones de acceso | Lista de códigos | Opcional, sin duplicados ni principal | Pública | B | ["6.2.6"] |
| tipo | Tipo de contenido | Identificador | Sí, catálogo de tipos | Pública | B, G | taller |
| vigencia | Año de clasificación institucional | Entero | Sí, cuatro cifras | Pública | B | 2026 |
| objetivo | Propósito | Texto | Sí | Pública | C | Identificar obstáculos. |
| alcance | Aspectos que pueden cambiar | Texto | Sí | Pública | C | Priorización de temas. |
| gruposValor | Público convocado | Lista de textos | Sí, al menos uno | Pública | C | ["Familias"] |
| etiquetas | Términos de búsqueda | Lista de textos | Opcional, valores únicos | Pública | G | ["cuidado"] |
| fechaPublicacion | Publicación del ejercicio | Fecha y hora | Opcional | Pública | G, I | 2026-12-01T09:00:00-05:00 |
| inicio | Apertura | Fecha y hora | Con enlace de participación | Pública | D | 2027-02-05T09:00:00-05:00 |
| cierre | Fin de recepción | Fecha y hora | Con enlace, posterior a inicio | Pública | D, I | 2027-02-06T17:00:00-05:00 |
| modalidad | Forma de asistencia | Enum | Opcional, Virtual, Presencial o Híbrida | Pública | D | Presencial |
| lugar | Sitio de encuentro | Texto | Obligatorio si presencial o híbrida | Pública | D | Sala de ejemplo |
| canales | Medios de participación | Lista de textos | Con enlace, mínimo uno | Pública | D | ["Formulario"] |
| instrucciones | Cómo participar | Texto | Opcional | Pública | G | Abre la guía. |
| contactoPublico | Canal institucional autorizado | Texto | Opcional, revisar privacidad | Pública | F, G | Punto de orientación |
| accesibilidad | Ajustes disponibles | Texto | Opcional | Pública | E | Lectura fácil |
| enlaceParticipacion | Participar | URL | Opcional, HTTPS sin credenciales | Pública | D, F | https://example.org/ |
| eventos | Sesiones del ejercicio | Lista de eventos | Opcional, mínimo uno si se incluye | Pública | D | Encuentro de diálogo |
| documentos | Anexos de consulta | Lista de recursos | Opcional, únicos | Pública | G | Guía |
| publicaciones | Piezas de divulgación | Lista de recursos | Opcional, únicas | Pública | G | Boletín |
| resultados | Informes de devolución | Lista de recursos | Obligatorios si publicados | Pública | H, I | Informe de aportes |
| compromisos | Acciones acordadas | Lista de textos | Opcional, sin repetidos | Pública | Anexo de tratamiento | ["Compartir avances"] |
| retroalimentacion | Estado de devolución | Enum | Sí, pendiente, en-analisis o resultados-publicados según recursos | Pública | H, I | pendiente |
| actualizacion | Última modificación pública | Fecha y hora | Opcional | Pública | I | 2027-02-07T10:00:00-05:00 |
| temporal | Disponibilidad calculada | Enum derivado | Automática según inicio y cierre, fuera del JSON | Pública | D | abierto |
| estadoEditorial | Autorización de difusión | Enum | Sí en edición, borrador, publicado o retirado | Administrativa | F, I | borrador |
| ejercicio | Ficha del sobre de edición | Objeto | Sí en edición, exportar su contenido solo al publicar | Administrativa | Técnico | Ficha demo-1 |

## Sesiones y recursos

| Técnico | Nombre visible y descripción | Tipo | Obligatoriedad y validación | Visibilidad | Ficha | Ejemplo |
|---|---|---|---|---|---|---|
| eventos[].id | Identificador de sesión | Identificador | Sí, único incluso frente a ejercicios | Pública | Técnico | sesion-1 |
| eventos[].titulo | Nombre del evento | Texto | Sí | Pública | D | Mesa de cierre |
| eventos[].inicio | Inicio de sesión | Fecha y hora | Sí | Pública | D | 2027-02-05T10:00:00-05:00 |
| eventos[].cierre | Fin de sesión | Fecha y hora | Sí, posterior al inicio | Pública | D | 2027-02-05T12:00:00-05:00 |
| eventos[].modalidad | Asistencia | Enum | Sí, mismas opciones del ejercicio | Pública | D | Virtual |
| eventos[].lugar | Ubicación | Texto | Si presencial o híbrida | Pública | D | Sala de ejemplo |
| eventos[].enlaceParticipacion | Entrar al evento | URL | Opcional, HTTPS sin credenciales | Pública | D | https://example.org/ |
| recurso.titulo | Nombre del enlace | Texto | Sí | Pública | G, I | Guía |
| recurso.url | Dirección del recurso | URL | Sí, HTTPS sin credenciales | Pública | G, I | https://example.org/ |
| recurso.fecha | Publicación del recurso | Fecha y hora | Opcional | Pública | G, I | 2027-02-06T18:00:00-05:00 |

## Catálogos de organización

Cada archivo contiene una versión semántica y una lista `registros`. El directorio oficial identifica 33 direcciones regionales y 216 entradas denominadas Centro Zonal. Se excluyen casas de justicia y otros puntos de atención. Se conserva el nombre publicado, incluidas las especialidades. La inclusión en el directorio fundamenta la marca de activo al corte. [Directorio del ICBF](https://www.icbf.gov.co/puntos-de-atencion-icbf-1) · [Continuación del directorio](https://www.icbf.gov.co/puntos-de-atencion-icbf-1?page=1)

El alcance misional corresponde a las cinco direcciones bajo la Subdirección General y sus doce subdirecciones. Se usa el organigrama 2026 para la denominación, incluidas las variantes de atención institucional y prevención. El SNBF tiene otra línea de dependencia. [Estructura orgánica del ICBF](https://www.icbf.gov.co/estructura-organica-icbf) · [Organigrama 2026](https://www.icbf.gov.co/system/files/Organigrama%20DG%202026%20%281%29.pdf)

| Técnico | Nombre visible y descripción | Tipo | Obligatoriedad y validación | Visibilidad | Origen | Ejemplo |
|---|---|---|---|---|---|---|
| version | Versión de catálogo | Texto | Sí, SemVer | Administrativa | Técnico | 0.3.0 |
| registros | Entidades de la categoría | Lista | Sí | Administrativa | A | Lista de regionales |
| id | Clave estable | Identificador | Sí, único entre catálogos, conservar al renombrar | Pública | Técnico | amazonas |
| nombre | Nombre institucional | Texto | Sí, fuente oficial | Pública | A | Dirección Regional Amazonas |
| codigoOficial | Código interno ICBF | Texto o nulo | Pendiente si no se verifica, excluir DANE e identificadores web | Administrativa | A | null |
| ambito | Ámbito | Enum | Sí, regional o misional | Pública | A | regional |
| superior | Unidad superior | Identificador, texto o nulo | Centro → regional, subdirección → dirección, dirección misional → Subdirección General. Regional como raíz territorial | Administrativa, proyectada como dependencia del centro | A | amazonas |
| activo | Disponibilidad en selectores | Booleano | Sí, proyectar activos | Administrativa | Directorio | true |
| fuente | Referencia institucional | URL | Sí, HTTPS del ICBF | Administrativa | Directorio u organigrama | https://www.icbf.gov.co/puntos-de-atencion-icbf-1 |
| actualizacion | Fecha de revisión del registro | Fecha | Sí, año-mes-día | Administrativa | Técnico | 2026-12-14 |

El año calendario se obtiene de la fecha de inicio o, en su ausencia, del cierre. En la agenda de Eventos se calcula por sesión. La vigencia siempre corresponde al ejercicio maestro. Los filtros de fecha son parámetros de consulta y se excluyen del registro.
