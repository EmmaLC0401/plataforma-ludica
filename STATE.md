# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

El MVP del curso Inglés con la mecánica Niveles está completo y se identifica como versión
1.0.0 en `app/proyecto.py`. Están implementadas las seis historias de `specs/spec.md`: gestión
de actividades; carga inicial idempotente; entrada del niño por código, alias y avatar; juego
con retroalimentación por respuesta e intentos; desbloqueo progresivo de niveles; y reporte
docente del progreso y las métricas.

La aplicación FastAPI ofrece la página de inicio (`/`), el indicador de salud (`/salud`), los
datos del proyecto (`/api/proyecto`), la versión (`/api/version`), la API y la documentación
(`/docs`), además de recursos PWA. Al iniciar crea las tablas SQLModel y, si corresponde, el
contenido inicial y el docente. Los modelos `Clase`, `Nino`, `Docente`, `Actividad`, `Pregunta`
e `Intento` están definidos en `app/modelos/`; `app/db.py` configura el motor desde
`DATABASE_URL` y proporciona la sesión. El modelo entidad-relación está en `specs/plan.md`.

La API y las pantallas permiten gestionar actividades con preguntas de opción múltiple,
identificar al niño mediante sesión, jugar y consultar el progreso. La respuesta a cada
pregunta se comprueba en el servidor sin incluir la respuesta correcta en los datos iniciales
del juego. El docente accede mediante sesión; su contraseña se persiste como hash
PBKDF2-SHA256, no en texto plano. El reporte muestra el nivel actual y el mejor porcentaje
por nivel, además de intentos, actividades distintas completadas y tiempo acumulado, con
búsqueda por alias.

Limitaciones operativas conocidas: en Render se usa SQLite sobre almacenamiento temporal; la
pérdida de ese almacenamiento elimina los intentos y provoca que los datos iniciales y el
docente se vuelvan a crear al iniciar. Además, `GET /api/actividades` es público y expone las
respuestas correctas, y el navegador envía los aciertos acumulados del intento.

La documentación principal se actualizó en `README.md`. En local, Ruff pasó y
`python -m pytest -v` pasó las 73 pruebas en el entorno virtual del proyecto. Se comprobó
también el inicio con una base SQLite temporal vacía. La instancia de Render no incluye aún
los cambios locales del reporte.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | Añadir `GET /api/version`, con respuesta `{"version": proyecto.VERSION}`. | Exponer la versión desde la única fuente definida en `app/proyecto.py` y cubrir el contrato con una prueba. |
| 2026-12-01 | Redactar las seis historias del MVP en `specs/spec.md`. | Definir criterios comprobables para el curso Inglés y la mecánica Niveles a partir de las respuestas del cliente. |
| 2026-12-01 | Crear los modelos SQLModel, la conexión con la base de datos y el diagrama ER. | Establecer las entidades y relaciones necesarias para clases, niños, actividades, preguntas e intentos. |
| 2026-12-01 | Implementar el CRUD de actividades con sus preguntas. | Permitir al docente gestionar el contenido H1 y validar al menos cinco preguntas con opciones y respuesta correcta. |
| 2026-12-01 | Cargar el contenido inicial del curso de forma idempotente. | Disponer de una clase, tres niños y tres actividades de cinco preguntas sin duplicar datos al reiniciar la aplicación. |
| 2026-12-01 | Registrar los resultados del Taller 8 en `prompts/taller-8-actividades.md`. | Conservar trazabilidad de los prompts, los resultados y las correcciones realizadas. |
| 2026-12-04 | Corregir el ejemplo del Taller 9 con los datos iniciales reales. | Mantener el código `ABC123` y el alias `colibri` coherentes con `app/datos_iniciales.py`. |
| 2026-12-04 | Adaptar el ejemplo de `prompt9.md` a una pregunta de la carga inicial. | Mostrar una respuesta incorrecta (`cat`) y la correcta (`dog`) para la pregunta sobre «perro» en inglés. |
| 2026-12-04 | Reemplazar el ejemplo de `prompt9.md` por un caso exacto de la mecánica Niveles. | Mostrar 4 de 5 aciertos, la apertura de `[1, 2]` y el nivel 3 cerrado con valores reales del curso inicial. |
| 2026-12-04 | Implementar la entrada del niño por código de clase, alias y avatar. | Cumplir H3 mediante rutas API, páginas HTML y una sesión de Starlette. |
| 2026-12-04 | Registrar la actividad «Entrada del niño» en `prompts/taller-9-mvp.md`. | Conservar el objetivo, el prompt, el resultado y la corrección aplicada durante la actividad. |
| 2026-12-04 | Implementar la experiencia de juego y el registro de intentos. | Permitir que el niño complete preguntas con revisión del servidor y guardar sus resultados con la hora de Colombia. |
| 2026-12-04 | Limitar en el servicio las preguntas preparadas para jugar a sus campos públicos. | Evitar incluir la respuesta correcta antes de que el niño responda. |
| 2026-12-04 | Corregir la presentación de las actividades en `/juego`. | Mostrar cada enlace como una tarjeta de bloque y aplicar estilos de interacción visibles, con una nueva caché PWA. |
| 2026-12-04 | Registrar la sección «Pantalla de juego» en `prompts/taller-9-mvp.md`. | Conservar el prompt, el objetivo y los resultados de la implementación del juego. |
| 2026-12-04 | Implementar la mecánica Niveles en el servicio, la API y las pantallas del niño. | Abrir cada actividad con el mejor intento de 80 % o más, bloquear niveles cerrados y mostrar el progreso actualizado. |
| 2026-12-04 | Centralizar el umbral de Niveles en `UMBRAL_NIVELES`. | Mantener el valor de la regla en una única constante con nombre y evitar duplicarlo en la interfaz. |
| 2026-12-04 | Registrar «Regla de la mecánica» en `prompts/taller-9-mvp.md`. | Conservar el objetivo, el prompt y los resultados de la implementación de Niveles. |
| 2026-12-04 | Implementar el acceso del docente y proteger la gestión de actividades. | Guardar hashes PBKDF2-SHA256, mantener la autenticación en sesión y crear el docente inicial desde `DOCENTE_CONTRASENA`. |
| 2026-12-04 | Registrar «Acceso del docente» en `prompts/taller-9-mvp.md`. | Conservar el objetivo, el prompt, los criterios de aceptación y el resultado de la implementación. |
| 2026-12-04 | Ajustar el ejemplo de `prompt9.md` a los alias iniciales. | Usar `colibri` y `tortuga`, coherentes con `app/datos_iniciales.py`. |
| 2026-12-04 | Implementar el reporte de progreso del docente. | Consultar intentos, actividades distintas y tiempo acumulado por niño, con filtro por alias y página autenticada. |
| 2026-12-04 | Registrar «Reporte al docente» en `prompts/taller-9-mvp.md`. | Conservar el objetivo, el prompt, las validaciones y los resultados de la implementación del reporte. |
| 2026-12-04 | Comprobar cada respuesta en el servidor y no incluir la respuesta correcta en las preguntas entregadas al juego. | Evitar que el cliente conozca la solución antes de responder y dar retroalimentación basada en la comprobación del servidor. |
| 2026-12-04 | Almacenar la contraseña docente como hash PBKDF2-SHA256 con sal aleatoria, no como texto plano. | Reducir el impacto de una exposición de la base de datos y permitir verificar contraseñas sin conservar su valor original. |
| 2026-12-05 | Declarar el MVP como versión 1.0.0. | Las seis historias están implementadas y las verificaciones de Ruff y las 73 pruebas pasan. |
| 2026-12-05 | Registrar «Versión 1.0» en `prompts/taller-9-mvp.md`. | Conservar el prompt aprobado y el resultado de la reescritura del README para facilitar su trazabilidad. |
| 2026-12-05 | Añadir al reporte docente el nivel actual y el mejor porcentaje por nivel. | Completar los criterios de H6 y mostrar el progreso de niveles junto con las métricas existentes. |

## Siguiente paso

Enviar los cambios locales a GitHub para que se desplieguen en Render y verificar allí el
reporte H6 actualizado. Para verificar H2 en Render, usar una instancia de prueba con base
vacía; no reiniciar ni borrar la base de producción.
