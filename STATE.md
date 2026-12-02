# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

La aplicación FastAPI ofrece la página de inicio (`/`), el indicador de salud (`/salud`),
los datos del proyecto (`/api/proyecto`), la versión (`/api/version`) y la documentación
(`/docs`), además de recursos de PWA. Al iniciar crea las tablas de SQLModel. Los modelos
`Clase`, `Nino`, `Actividad`, `Pregunta` e `Intento` están definidos en `app/modelos/`;
`app/db.py` configura el motor desde `DATABASE_URL` y proporciona la dependencia de sesión.
El modelo ER está documentado en `specs/plan.md`.

Ruff pasó, las siete pruebas existentes pasaron y `python -c "import app.main"` terminó
sin errores usando el entorno virtual del proyecto. También se verificó en SQLite en
memoria la creación de tablas y la lectura de opciones JSON.

La API de actividades de H1 permite crear, listar, consultar, actualizar y eliminar
actividades con sus preguntas; las validaciones del contrato se aplican mediante esquemas
Pydantic. Al iniciar, la aplicación carga una clase, tres niños y tres actividades del
curso si todavía no existe ninguna clase. La lógica de sesiones y progreso sigue pendiente.
`specs/spec.md` contiene las seis historias del MVP; las dudas sin respuesta siguen
registradas allí. `prompt-correccion.md` incluye un ejemplo de pregunta de vocabulario
de animales, con enunciado en español y opciones en inglés.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | Añadir `GET /api/version`, con respuesta `{"version": proyecto.VERSION}`. | Exponer la versión desde la única fuente definida en `app/proyecto.py` y cubrir el contrato con una prueba. |

## Siguiente paso

Implementar las historias pendientes de sesiones, niveles y registro de intentos.
