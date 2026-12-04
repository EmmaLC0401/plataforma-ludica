# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

La aplicación FastAPI ofrece la página de inicio (`/`), el indicador de salud (`/salud`),
los datos del proyecto (`/api/proyecto`), la versión (`/api/version`) y la documentación
(`/docs`), además de recursos de PWA. Al iniciar crea las tablas de SQLModel. Los modelos
`Clase`, `Nino`, `Actividad`, `Pregunta` e `Intento` están definidos en `app/modelos/`;
`app/db.py` configura el motor desde `DATABASE_URL` y proporciona la dependencia de sesión.
El modelo ER está documentado en `specs/plan.md`.

La especificación del MVP está terminada en `specs/spec.md`: contiene las seis historias,
sus criterios Dado/Cuando/Entonces, los requisitos y las dudas abiertas. El modelo de datos
de SQLModel y el diagrama entidad-relación están terminados, con las entidades Clase,
Nino, Actividad, Pregunta e Intento. La API de actividades permite crear, listar, consultar,
actualizar y eliminar actividades con sus preguntas, y valida el contrato mediante esquemas
Pydantic. La carga inicial está terminada: crea una clase, tres niños y tres actividades de
cinco preguntas del curso Inglés solo cuando la base de datos no tiene ninguna clase. La
entrada del niño permite consultar los alias por código de clase, elegir avatar y mantener
la sesión mediante `SessionMiddleware`. El niño puede listar y abrir actividades, responder
preguntas con retroalimentación del servidor y guardar intentos con duración y fecha de
Colombia; la pantalla de juego registra el resultado al completar todas las preguntas.
El docente ingresa con usuario y contraseña almacenada mediante PBKDF2-SHA256; el acceso se
mantiene en la sesión y protege la creación, actualización y eliminación de actividades. Si
`DOCENTE_CONTRASENA` está configurada y aún no hay docentes, el inicio crea el usuario `docente`.
El docente también consulta el reporte de intentos, actividades distintas y tiempo acumulado
por niño, con búsqueda por alias en la API y en la página protegida.

Ruff pasó y las 71 pruebas pasaron con el entorno virtual del proyecto. También se verificaron
la mecánica Niveles, los enlaces y redirects de niveles, la página de actividad, la carga de
`juego.js`, el cierre de sesión y, en SQLite en memoria, la creación de tablas y la lectura
de opciones JSON.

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

## Siguiente paso

Continuar el taller 9: revisar el estado de avance y resolver las dudas abiertas de la
especificación del MVP.
