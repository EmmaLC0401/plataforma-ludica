Prompts del taller 8
Prompts del ejemplo de la guía (curso Música, mecánica Vidas). Antes de enviarlos se aplica la Adaptación que indica la guía en cada paso: el curso y los ejemplos se reemplazan por los propios.
Actividad 1. Especificación del MVP (paso 3)
```

**Comprobación:** la terminal responde Switched to a new branch 'taller-8/actividades' y la barra inferior del editor muestra el nombre de la rama.

### Paso 2. Registrar las respuestas del cliente

1. Se crea el archivo specs/respuestas-cliente.md.
2. Se copian en él, desde el anexo A de esta guía, la sección «Para todas las mecánicas», la lista de avatares y la sección de la mecánica propia. Las secciones de las demás mecánicas no se copian.
3. Se guarda con Ctrl+S.

### Paso 3. Pedir la especificación al agente

1. Se abre el chat de Copilot con Ctrl+Alt+I, se inicia una conversación nueva con New Chat y se verifican el modo Interactive y los permisos Manual.
2. Se envía el prompt del recuadro. Está construido con la plantilla de prompts/plantilla.md.
```
Actividad 2. Modelo de datos (paso 1)
```
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos:
1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento, con los campos del contrato.
2. En app/db.py, la variable motor, la función crear_tablas() y la dependencia obtener_sesion(), que entrega una sesión por petición.
3. En app/main.py, un ciclo de vida (lifespan) que llame a crear_tablas() al iniciar la aplicación.
4. En specs/plan.md, el diagrama entidad-relación en Mermaid, dentro de la sección Modelo de datos.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.
Contrato de datos:
- Clase: id, nombre, codigo (texto de 6 caracteres, único).
- Nino: id, alias, avatar, clase_id (clave foránea a Clase).
- Actividad: id, titulo, descripcion (texto opcional, vacío por defecto), orden (entero).
- Pregunta: id, enunciado, opciones (lista de textos), respuesta_correcta, actividad_id (clave foránea a Actividad).
- Intento: id, nino_id, actividad_id, aciertos, total, duracion_segundos, fecha (fecha y hora).

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de la base de datos se lee de la variable de entorno DATABASE_URL, con el valor por defecto sqlite:///./plataforma.db.
- No agregues dependencias: sqlmodel ya está en requirements.txt.
- No crees endpoints ni modifiques las pruebas.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Pregunta(enunciado="¿Qué instrumento se toca soplando?", opciones=["Guitarra", "Flauta", "Maracas"], respuesta_correcta="Flauta", actividad_id=1)

## Criterio de éxito
python -m pytest -v pasa todas las pruebas existentes, ruff check . no reporta errores y la aplicación arranca con uvicorn app.main:app --reload. Si después de 3 intentos no se cumple, detente y explica el problema.
```
Actividad 4. API de actividades (paso 1)
```
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Implementar la API de actividades de la historia H1: crear, listar, consultar, actualizar y eliminar actividades con sus preguntas, según el contrato.

## Contexto
Lee AGENTS.md, la historia H1 de specs/spec.md, app/modelos/__init__.py, app/db.py, tests/aceptacion/conftest.py y tests/aceptacion/test_actividades.py. Las pruebas son el contrato: si el código y la prueba no coinciden, se corrige el código.
Contrato de la API:
- GET /api/actividades: 200 con la lista de actividades ordenadas por orden, cada una con sus preguntas.
- POST /api/actividades: 201 con la actividad creada, su id y el id de cada pregunta.
- GET /api/actividades/{id}: 200, o 404 si no existe.
- PUT /api/actividades/{id}: 200 y reemplaza titulo, descripcion, orden y preguntas, o 404 si no existe.
- DELETE /api/actividades/{id}: 204 y elimina también sus preguntas, o 404 si no existe.
- Responde 422 si el titulo está vacío, si hay menos de 5 preguntas, si una pregunta tiene menos de 3 o más de 4 opciones, o si la respuesta correcta no está entre las opciones.

## Restricciones
- La lógica va en app/servicios/actividades.py y las rutas en app/rutas/actividades.py, sin lógica de negocio. El router se registra en app/main.py.
- Las validaciones se declaran en esquemas de Pydantic para que FastAPI responda 422.
- La sesión se recibe con Annotated[Session, Depends(obtener_sesion)], porque Ruff rechaza Depends como valor por defecto (regla B008).
- No modifiques ningún archivo de la carpeta tests.
- No agregues dependencias.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
POST /api/actividades con {"titulo": "Instrumentos musicales", "orden": 1, "preguntas": [{"enunciado": "¿Qué instrumento se toca soplando?", "opciones": ["Guitarra", "Flauta", "Maracas"], "respuesta_correcta": "Flauta"}, y cuatro preguntas más]} responde 201 con la misma actividad, su id y el id de cada pregunta.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_actividades.py, y ruff check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica el problema.
```
Actividad 5. Contenido inicial del curso (paso 2)
```
## Rol
Actúa como desarrollador backend y diseñador de contenidos educativos para niños de 6 a 10 años.

## Objetivo
Crear en app/datos_iniciales.py la función cargar_datos_iniciales(sesion), que carga el contenido inicial del curso Música, y llamarla en el ciclo de vida de app/main.py después de crear_tablas().

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py.

## Restricciones
- Carga una clase con un código de 6 caracteres, 3 niños con alias de animales y avatares de la lista de specs/respuestas-cliente.md, y 3 actividades de 5 preguntas cada una, con su descripción.
- Las preguntas siguen los temas y los ejemplos de specs/encargo.md, tienen 3 o 4 opciones y una sola respuesta correcta.
- Solo carga los datos si la base de datos no tiene ninguna clase, para que al ejecutarla dos veces no se duplique nada.
- Todos los datos son ficticios y los alias no son nombres de personas.
- No modifiques ningún archivo de la carpeta tests.

## Formato de salida
Antes de escribir código, muestra los títulos de las 3 actividades y sus 15 preguntas con sus opciones y la respuesta correcta, y espera mi aprobación.

## Ejemplo
Actividad 1: «Instrumentos musicales». Pregunta: «¿Qué instrumento tiene teclas blancas y negras?». Opciones: Piano, Tambor, Flauta. Respuesta correcta: Piano.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_datos_iniciales.py, y ruff check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica el problema.
```
Extra 1. Página de actividades
```
## Rol
Actúa como desarrollador web con experiencia en FastAPI y Jinja2.

## Objetivo
Agregar la página GET /actividades, que muestra cada actividad en una tarjeta con su título, su descripción y el número de preguntas, y un enlace a esa página desde app/templates/inicio.html.

## Contexto
Lee AGENTS.md, app/rutas/paginas.py, app/servicios/actividades.py, app/templates/base.html, app/templates/inicio.html y app/static/estilos.css.

## Restricciones
- La página extiende base.html y reutiliza las clases de estilos.css.
- La ruta obtiene los datos con el servicio de actividades existente.
- Escribe primero la prueba en tests/test_paginas.py: la página responde 200 y muestra el título de una actividad creada en la prueba. La prueba usa una base de datos en memoria, con el mismo método de tests/aceptacion/conftest.py.
- No modifiques las pruebas existentes ni agregues dependencias.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas y ruff check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica el problema.
```