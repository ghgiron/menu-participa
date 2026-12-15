# PROYECTO: ESPACIOS DE PARTICIPACIÓN — ICBF

## 1. Rol

Actúa como arquitecto de software, desarrollador frontend senior y especialista en UX/UI, accesibilidad digital, arquitectura de información y plataformas gubernamentales basadas en Drupal.

## 2. Objetivo

Desarrollar una página transversal denominada «Espacios de participación», perteneciente al Menú Participa del Instituto Colombiano de Bienestar Familiar (ICBF), que centralice los ejercicios de participación ciudadana de las áreas misionales y regionales.

Implementar el principio de navegación distribuida e información centralizada (Single Source of Truth).

## 3. Insumos de referencia

Antes de desarrollar, analiza:

- El archivo consulta-ciudadana.html.
- Las capturas del home y las secciones existentes del Menú Participa.
- La documentación funcional del proyecto.
- Las fichas técnicas de los ejercicios de participación.
- Los catálogos oficiales de áreas misionales y regionales.

No inventar información institucional, convocatorias, documentos, dependencias ni enlaces oficiales.

## 4. Restricciones tecnológicas

El usuario administra contenidos mediante el editor Full HTML de Drupal y no requiere modificar el core, instalar módulos ni intervenir el tema institucional.

El entregable público debe ser un fragmento HTML autocontenido, listo para copiar y pegar en Drupal.

No incorporar etiquetas html, head o body al fragmento público.

No duplicar el encabezado, navegación institucional, breadcrumb o footer proporcionados por Drupal.

No utilizar React, Vue, Angular, Node.js, npm, frameworks externos ni procesos de compilación como requisitos de ejecución.

Utilizar HTML5 semántico, CSS3 y JavaScript Vanilla cuando esté autorizado.

## 5. Prueba previa de compatibilidad

Antes de implementar la solución definitiva, generar test-compatibilidad-drupal.html para verificar:

- Persistencia de etiquetas style.
- Persistencia de scripts JavaScript.
- Ejecución de JavaScript después de guardar el contenido.
- Persistencia de atributos data-*.
- Persistencia de bloques script type="application/json".
- Lectura de parámetros URL.
- Funcionamiento de details y summary.
- Comportamiento de CKEditor.
- Restricciones CSP y conflictos con Drupal.

El usuario realizará esta prueba en una página de prueba de Drupal.

No asumir que el funcionamiento del HTML de referencia garantiza la ejecución de JavaScript.

Si Drupal restringe JavaScript, plantear una alternativa basada en HTML estático generado, acordeones, navegación por anclas y agrupaciones por categorías, explicando qué funcionalidades dinámicas no estarán disponibles.

## 6. Sistema de diseño

Reutilizar el sistema de diseño de consulta-ciudadana.html:

- Tipografía Montserrat con fuentes de respaldo.
- Azul oscuro: #003366.
- Azul institucional: #004884.
- Verde institucional: #266b1f.
- Verde CTA: #1f6b24.
- Azul CTA: #0056b3.
- Fondos neutros y superficies suaves.
- Regla cromática 60-30-10.
- Bordes redondeados de 8, 14 y 20 px.
- Sombras discretas.
- Iconografía Lucide mediante máscaras CSS.
- Indicadores de foco visibles.
- Diseño mobile-first.

Crear un wrapper exclusivo denominado .icbf-espacios-participacion-wrapper.

Encapsular todos los selectores CSS y comportamientos JavaScript dentro del wrapper.

Reutilizar las estrategias de protección frente a CKEditor, especificidad CSS, Container Queries y Media Queries del archivo de referencia.

No modificar estilos globales de Drupal.

## 7. Arquitectura de navegación

Crear una página independiente con la ruta provisional:

/participa/espacios-de-participacion

Implementar accesos contextualizados desde:

- Home del Menú Participa.
- Diagnóstico e identificación de problemas.
- Planeación y presupuesto participativo.
- Consulta ciudadana.
- Colaboración e innovación.
- Rendición de cuentas.
- Control social.

Conservar el Canal de Interacción Deliberatoria y sus funcionalidades existentes.

Los accesos deberán permitir preseleccionar filtros mediante parámetros URL, por ejemplo:

?seccion=6.2.3&ambito=regional

?seccion=6.2.6&ambito=misional&area=nutricion

Validar los parámetros contra los catálogos autorizados.

Permitir compartir las URLs filtradas y utilizar correctamente la navegación atrás y adelante del navegador.

## 8. Funcionalidades públicas

Implementar:

- Encabezado introductorio en lenguaje claro.
- Selector de ámbito: todos, misionales y regionales.
- Buscador de texto tolerante a tildes y mayúsculas.
- Filtro por sección del Menú Participa.
- Filtro por dependencia.
- Filtro por vigencia.
- Filtro por tipo de contenido.
- Filtro por estado.
- Contador de resultados.
- Acción para limpiar filtros.
- Vista de listado.
- Vista de calendario para contenidos con fechas de actividad.
- Paginación progresiva.
- Estados vacíos.
- Acordeones accesibles para ampliar información.
- Accesos a documentos, formularios, eventos y resultados.

Priorizar actividades vigentes y próximas. Organizar los contenidos históricos de manera cronológica descendente.

Los filtros deben ser combinables y mantener el contexto de navegación.

No mostrar registros en borrador ni información de uso exclusivamente interno.

## 9. Modelo de información

Definir un esquema JSON versionado, compartido con el gestor administrativo offline.

Cada ejercicio debe contar con un identificador único e inmutable.

El modelo debe contemplar, según corresponda:

- Título.
- Descripción pública.
- Ámbito.
- Dependencia responsable.
- Sección o secciones del Menú Participa.
- Tipo de ejercicio.
- Vigencia.
- Fecha de publicación.
- Fecha y hora de inicio.
- Fecha y hora de cierre.
- Modalidad.
- Lugar.
- Enlace de participación.
- Documentos asociados.
- Publicaciones.
- Resultados.
- Compromisos.
- Estado editorial.
- Fecha de última actualización.

Permitir relacionar publicaciones y resultados con su ejercicio original, evitando duplicar registros.

Diferenciar el estado editorial del estado temporal de una actividad.

Calcular los estados temporales según las fechas y la zona horaria America/Bogota.

No establecer campos obligatorios sin contrastarlos con las fichas técnicas institucionales.

## 10. Integración de datos

Mantener el JSON separado de la lógica de presentación durante el desarrollo.

Incorporar los datos públicos en un bloque identificable dentro del HTML final:

<!-- PARTICIPA_DATA_START -->

Bloque de datos JSON.

<!-- PARTICIPA_DATA_END -->

El gestor offline utilizará estos delimitadores para actualizar exclusivamente los datos de la plantilla.

Validar que exista un único bloque de datos.

Serializar el JSON de forma segura, evitando que el contenido pueda cerrar etiquetas script o ejecutar código.

Renderizar textos mediante textContent y validar los protocolos de los enlaces.

No utilizar eval ni insertar HTML arbitrario procedente de los registros.

## 11. Accesibilidad

Cumplir como mínimo los criterios aplicables de WCAG 2.1 AA y procurar compatibilidad con WCAG 2.2 AA.

Validar:

- Contraste.
- Navegación por teclado.
- Lectores de pantalla.
- Etiquetas de formularios.
- Jerarquía semántica.
- Indicadores de foco.
- Anuncios accesibles de resultados.
- Tamaño de áreas interactivas.
- Adaptación a pantallas pequeñas.
- Zoom y reflujo del contenido.
- Alternativa accesible al calendario.

No depender exclusivamente del color para comunicar estados.

Utilizar lenguaje claro y la terminología institucional «niñez y adolescencia».

## 12. Componentes de acceso

Generar un componente para el home con accesos a:

- Áreas misionales.
- Regionales.
- Todos los espacios de participación.

Generar un componente reutilizable para las seis secciones temáticas, con títulos y enlaces contextualizados.

No duplicar listados dinámicos dentro de las páginas existentes.

## 13. Entregables

- test-compatibilidad-drupal.html
- espacios-participacion.html
- componente-home.html
- componente-acceso-contextual.html
- contenidos.json
- schema.json
- README.md

Incluir documentación de integración con el gestor offline.

## 14. Metodología

Primero analiza los insumos y presenta la arquitectura, el modelo de información y el plan de implementación.

Después genera la prueba de compatibilidad con Drupal.

Espera la confirmación del usuario sobre la ejecución de JavaScript antes de finalizar la arquitectura dinámica.

Implementa, prueba y documenta la solución sin modificar los archivos originales de referencia.

Utiliza datos ficticios claramente identificados únicamente durante las pruebas. La versión inicial de producción no debe contener información ficticia.

Almacena las instrucciones y requerimientos de este prompt como documentación Markdown dentro del directorio docs/ del proyecto local. Conserva su contenido completo y actualízalo cuando se aprueben nuevas decisiones.

Utiliza estos documentos como fuente de contexto para futuras sesiones de desarrollo. Incorpóralos al control de versiones de GitHub, previa verificación de que no contienen información reservada.

## Decisiones aprobadas

La [validación de Drupal](validacion-tecnica-drupal.md) confirma la ejecución de JavaScript y la arquitectura dinámica. Participa Manager depende de la aprobación del diseño público y del esquema. Registrar aquí cada decisión aprobada posterior y conservar arriba la solicitud original.

## Revisión funcional 0.2

Se aprueba la arquitectura tecnológica inicial. El diseño y el [modelo de publicación](integracion.md) requieren aprobación explícita antes de desarrollar Participa Manager.

- La demostración usa el mismo fragmento que producción con 24 ejercicios ficticios de ambos ámbitos, seis secciones y varias vigencias. Incluye actividades abiertas, futuras y finalizadas, documentos, publicaciones, resultados, compromisos y modalidades virtuales, presenciales e híbridas.
- Las pestañas Todos, Eventos, Publicaciones y Resultados mantienen los filtros y la URL. La sección inicial sigue visible al cambiar filtros. Drupal aporta el título y las rutas de navegación.
- Las tarjetas distinguen estados con texto y color, muestran acciones según disponibilidad y agrupan los detalles por tema. El calendario de Eventos permite consultar cada sesión vinculada al registro maestro.
- La publicación distingue requisitos obligatorios, condicionales y opcionales. Se separan las dimensiones editorial, temporal y de retroalimentación. La proyección pública excluye borradores, retirados y campos administrativos.
- Verificar sincronización del JSON, fechas, referencias, identificadores, seguridad de enlaces, accesibilidad, comportamiento en Drupal y capturas de escritorio y móvil. El repositorio público solo admite contenidos autorizados y ejemplos ficticios claramente identificados.

## Fase 3

La arquitectura y las funcionalidades de la V0.2 recibieron aprobación preliminar. La [solicitud completa V0.3](fase-3.md) incorpora tarjetas compactas, filtros activos, catálogos y agenda. El [diccionario](diccionario-de-datos.md) y la [validación institucional](pruebas-v03.md) documentan la revisión pendiente.

## Fase 4

El usuario confirmó la integración visual y técnica de la V0.3.1 en Drupal. La [solicitud V0.4](fase-4.md) establece la parametrización de catálogos y la consulta multidimensional. La aprobación definitiva de la V0.4 es el requisito previo para comenzar Participa Manager.
