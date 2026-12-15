# V0.4 — Optimización UX/UI y arquitectura parametrizable

La versión V0.3.1 ha sido validada satisfactoriamente dentro de Drupal. Se aprueba su integración visual y técnica.

Implementar los siguientes ajustes antes de iniciar el desarrollo de Participa Manager.

## 1. Mensaje introductorio

Reemplazar el mensaje actual por:

«Conoce los espacios de participación del ICBF, comparte tus ideas y consulta los resultados.»

Conservar el diseño institucional del encabezado.

## 2. Búsqueda instantánea

- Eliminar el botón Buscar.
- Aplicar automáticamente la búsqueda mientras el usuario escribe.
- Incorporar un icono de búsqueda dentro del campo.
- Incorporar una acción para limpiar el texto.
- Implementar debounce de aproximadamente 250 ms.
- Mantener la búsqueda tolerante a tildes y mayúsculas.
- Actualizar automáticamente los resultados y su contador.

## 3. Diseño de campos y selectores

Rediseñar los campos de búsqueda y las listas desplegables mediante estilos propios, encapsulados dentro del componente.

Aplicar:

- Bordes suaves.
- Fondos neutros.
- Iconografía consistente.
- Indicador desplegable personalizado.
- Estados hover, focus, activo y deshabilitado.
- Alturas y espaciados consistentes.
- Transiciones discretas.
- Compatibilidad táctil y navegación por teclado.

Priorizar controles HTML nativos con estilos personalizados. Para catálogos extensos, evaluar selectores con búsqueda interna, garantizando accesibilidad.

No replicar los estilos predeterminados de los formularios de Drupal.

## 4. Filtros multidimensionales

Eliminar la lógica excluyente entre áreas misionales y regionales.

Implementar selectores independientes para:

- Área misional.
- Regional.
- Vigencia.
- Sección de participación.

Permitir combinarlos simultáneamente.

Ejemplo:

Área misional: Primera Infancia.
Regional: Amazonas.
Vigencia: 2026.

El sistema debe mostrar los ejercicios de Primera Infancia relacionados con Amazonas durante la vigencia seleccionada.

Aplicar una lógica AND entre dimensiones y, cuando se habilite selección múltiple, OR entre valores de una misma dimensión.

Diferenciar la dependencia responsable del ejercicio, el área temática y su cobertura territorial.

Contemplar ejercicios nacionales, regionales y multirregionales sin duplicar registros.

Mantener el centro zonal como filtro dependiente de la regional, cuando corresponda.

Conservar los filtros activos, su eliminación individual y la navegación mediante parámetros URL.

Garantizar compatibilidad con los enlaces contextualizados existentes.

## 5. Parametrización de catálogos

Eliminar los valores estáticos incorporados directamente en la lógica de presentación.

Implementar catálogos versionados para:

- Áreas misionales.
- Regionales.
- Centros zonales.
- Tipos de contenido.
- Secciones de participación.
- Modalidades.
- Dependencias responsables.

Cada catálogo debe permitir administrar:

- Identificador único y estable.
- Código oficial, cuando exista.
- Nombre visible.
- Descripción opcional.
- Orden de presentación.
- Estado activo o inactivo.
- Relaciones jerárquicas, cuando correspondan.

Conservar los códigos institucionales y normativos previamente verificados.

No inventar valores oficiales.

La desactivación de un elemento no debe eliminar ni invalidar los contenidos históricos asociados.

## 6. Generación dinámica de filtros

Construir los selectores y pestañas automáticamente a partir de los catálogos y contenidos publicados.

- Generar las vigencias disponibles a partir de los registros publicados.
- Ordenar las vigencias de forma descendente.
- Generar las pestañas de tipos de contenido según su configuración.
- Incorporar automáticamente nuevas opciones cuando se publiquen contenidos asociados.
- Mantener la opción Todos como control general.
- Evitar opciones duplicadas.
- Identificar opciones sin resultados para las combinaciones seleccionadas.
- Conservar el catálogo institucional completo cuando corresponda, especialmente las regionales.

Las secciones de participación deben conservar su correspondencia normativa.

No confundir la vigencia institucional con el año calendario de un evento.

## 7. Modelo de datos

Revisar el esquema JSON existente y adaptarlo a las relaciones multidimensionales.

Permitir que un ejercicio esté asociado con:

- Una dependencia responsable.
- Una o varias áreas misionales, cuando esté justificado.
- Una o varias regionales.
- Centros zonales, cuando corresponda.
- Una sección principal de participación.
- Eventos, publicaciones y resultados relacionados.

Conservar el principio de registro maestro único por ejercicio.

Los tipos de contenido deben seguir diferenciando los eventos, publicaciones y resultados asociados al ejercicio.

Documentar las reglas de cardinalidad y validación.

Actualizar el esquema, el diccionario de datos y la documentación de integración.

Implementar una migración de los datos V0.3.1 a V0.4 sin pérdida de información.

## 8. Preparación para Participa Manager

Diseñar los catálogos para que posteriormente puedan administrarse desde Participa Manager, sin modificar manualmente el HTML ni JavaScript.

El futuro gestor deberá permitir crear, editar, ordenar, activar y desactivar elementos de catálogo, según sus restricciones institucionales.

El HTML público debe incorporar los catálogos y contenidos necesarios dentro de su JSON embebido.

No implementar todavía Participa Manager.

## 9. Restricciones técnicas

- Conservar las correcciones de aislamiento CSS de la V0.3.1.
- Mantener la independencia respecto al tamaño de fuente raíz de Drupal.
- No modificar los estilos globales del portal.
- Preservar los delimitadores JSON.
- Mantener la compatibilidad con CKEditor y Full HTML.
- No incorporar dependencias externas.
- Conservar las microinteracciones, accesibilidad y diseño responsive.
- No modificar directamente Drupal.

## 10. Pruebas de aceptación

Verificar:

- Búsqueda instantánea sin botón Buscar.
- Combinación de área misional y regional.
- Combinación simultánea de todos los filtros.
- Incorporación de una nueva vigencia sin modificar código.
- Incorporación de un nuevo tipo de contenido desde el catálogo.
- Incorporación de nuevas opciones de catálogo.
- Conservación de registros históricos.
- Compatibilidad con enlaces contextualizados.
- Calendario y agenda.
- Paginación.
- Navegación por teclado.
- Visualización móvil.
- Regresión visual dentro de un entorno que simule Drupal.

## 11. Entregables

- Página pública V0.4.
- Demostración local.
- Demostración para Drupal.
- Catálogos actualizados.
- Esquema JSON actualizado.
- Migración de datos.
- Diccionario de datos actualizado.
- Informe de pruebas.
- README y CHANGELOG.

Conservar los datos ficticios exclusivamente en las demostraciones.

Presentar el plan de implementación, ejecutar los ajustes y sincronizar los cambios autorizados con develop.

Detener el desarrollo hasta recibir la aprobación definitiva de la V0.4.