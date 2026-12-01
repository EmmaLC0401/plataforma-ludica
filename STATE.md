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

Todavía no hay lógica de cursos o sesiones en servicios ni datos iniciales cargados.
`specs/spec.md` contiene las seis historias del MVP; las dudas sin respuesta siguen
registradas allí.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | Añadir `GET /api/version`, con respuesta `{"version": proyecto.VERSION}`. | Exponer la versión desde la única fuente definida en `app/proyecto.py` y cubrir el contrato con una prueba. |

## Siguiente paso

Implementar la carga del contenido inicial definido en `specs/spec.md` y añadir pruebas de
aceptación para las reglas de niveles y el registro de intentos.
