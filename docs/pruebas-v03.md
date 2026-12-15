# Informe de pruebas V0.3

Corte del 14 de diciembre de 2026. Entorno local de Chrome sin interfaz y Python 3.13. Los resultados corresponden a la plantilla local y a la simulación del título del tema. La validación institucional está pendiente.

| Comprobación | Resultado |
|---|---|
| Pruebas automatizadas | Cinco de cinco aprobadas mediante `python3 -m unittest pruebas.portal -v`. |
| Datos y privacidad | La proyección coincide con el bloque único de producción. Cero ejercicios públicos y 24 ficticios en cada demo. Exportación limitada a fichas publicadas y campos admitidos. |
| CKEditor | Lectura con saltos en los comentarios y atributos adicionales. Rechazo de delimitadores ausentes, bloques duplicados, datos ejecutables como enlace, identificadores repetidos e intervalos inválidos. |
| Navegación | Sección inicial, búsqueda sin tildes, filtros combinados, centro dependiente, eliminación individual, atrás y adelante, foco tras Mostrar más. |
| Agenda | Año independiente de vigencia, mes vacío, rango de un día inclusivo, histórico y limpieza. |
| Accesibilidad | Cuatro pestañas en el árbol de accesibilidad. Tab y flecha derecha activaron Eventos. Controles visibles de al menos 44 px de alto. Título local oculto al existir un H1 externo visible. |
| Rendimiento | 164 ms en la última ejecución para inicializar 500 registros sintéticos con ocho tarjetas visibles. Umbral de prueba local de 1500 ms. |
| Integridad | El hash SHA-256 de Consulta Ciudadana coincide con la referencia inicial. |

## Reflujo

Se emularon en Chrome los siguientes anchos. La anchura del documento descuenta la barra vertical en escritorio. También se probaron filtros desplegados y agenda dentro del contenedor.

| Ventana en px | Documento en px | Desbordamiento horizontal |
|---:|---:|---|
| 320 | 320 | Ninguno |
| 375 | 375 | Ninguno |
| 390 | 390 | Ninguno |
| 768 | 753 | Ninguno |
| 1024 | 1009 | Ninguno |
| 1440 | 1425 | Ninguno |

[Captura de escritorio](capturas/escritorio.png) · [Captura móvil](capturas/movil.png)

## Checklist de validación institucional

- [ ] Abrir un borrador Full HTML con título de página y pegar el contenido de [demo-drupal.html](../02-portal-publico/demo-drupal.html). Confirmar el aviso de datos ficticios.
- [ ] Guardar, volver a editar y guardar. Revisar delimitadores, JSON único, estilos, eventos, consola CSP y compatibilidad con los controles del tema.
- [ ] Comprobar un solo título visible y la jerarquía del contenido con y sin título del tema.
- [ ] Entrar desde el home y las seis secciones. Comprobar que se conserva el canal deliberatorio, el contexto, los filtros compartidos y el historial.
- [ ] Probar Regionales → Regional Río Claro (demo) → Centro Zonal Bosque (demo). Quitar la regional y comprobar el restablecimiento del centro. Verificar las denominaciones institucionales y los códigos pendientes con el área responsable.
- [ ] Comparar vigencia y año en Eventos → Calendario, comprobar mes actual, próximas, histórico, fecha inicial posterior a final, limpieza y alternativa de listado.
- [ ] Usar Tab, flechas, Inicio, Fin, Espacio y Enter. Verificar con lector de pantalla las pestañas, los nombres de campos, el contador, los acordeones y el foco después de Mostrar más.
- [ ] Comprobar contraste en el tema, zoom al 200 % y 400 %, movimiento reducido, controles táctiles y reflujo en dispositivos reales.
- [ ] Confirmar horarios en Colombia, vigencia de acciones y destino de documentos. Evaluar el texto público y la ausencia de datos personales, borradores y observaciones internas antes de sustituir la demo por el fragmento de producción.
- [ ] Registrar navegador, dispositivo, versión de Drupal, hallazgos y aprobación del diseño y del modelo antes de iniciar Participa Manager.
