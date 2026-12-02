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
cinco preguntas del curso Inglés solo cuando la base de datos no tiene ninguna clase.

Ruff pasó, las pruebas existentes pasaron y `python -c "import app.main"` terminó sin
errores usando el entorno virtual del proyecto. También se verificó en SQLite en memoria
la creación de tablas y la lectura de opciones JSON.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | Añadir `GET /api/version`, con respuesta `{"version": proyecto.VERSION}`. | Exponer la versión desde la única fuente definida en `app/proyecto.py` y cubrir el contrato con una prueba. |
| 2026-12-01 | Redactar las seis historias del MVP en `specs/spec.md`. | Definir criterios comprobables para el curso Inglés y la mecánica Niveles a partir de las respuestas del cliente. |
| 2026-12-01 | Crear los modelos SQLModel, la conexión con la base de datos y el diagrama ER. | Establecer las entidades y relaciones necesarias para clases, niños, actividades, preguntas e intentos. |
| 2026-12-01 | Implementar el CRUD de actividades con sus preguntas. | Permitir al docente gestionar el contenido H1 y validar al menos cinco preguntas con opciones y respuesta correcta. |
| 2026-12-01 | Cargar el contenido inicial del curso de forma idempotente. | Disponer de una clase, tres niños y tres actividades de cinco preguntas sin duplicar datos al reiniciar la aplicación. |
| 2026-12-01 | Registrar los resultados del Taller 8 en `prompts/taller-8-actividades.md`. | Conservar trazabilidad de los prompts, los resultados y las correcciones realizadas. |

## Siguiente paso

Iniciar el taller 9: implementar la entrada del niño, la pantalla de juego y la regla de la
mecánica Niveles, incluida la apertura del nivel siguiente al alcanzar al menos 80 %.
