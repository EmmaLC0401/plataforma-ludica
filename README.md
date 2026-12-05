# Plataforma lúdica de cursos de inglés

## Descripción

Plataforma web de práctica de vocabulario en inglés para niños de primaria, con herramientas para que el docente acompañe el aprendizaje. El curso utiliza la mecánica **Niveles**: cada actividad corresponde a un nivel y se abre el nivel siguiente cuando se obtiene al menos un 80 % de aciertos en el nivel anterior.

## Funcionalidades

- **H1. Gestión de actividades:** selección de temas de vocabulario y actividades con preguntas de opción múltiple.
- **H2. Contenido inicial:** creación de una clase de ejemplo, tres actividades y tres niños ficticios cuando la base de datos está vacía.
- **H3. Entrada del niño:** acceso mediante código de clase, alias y avatar, sin correo electrónico.
- **H4. Resolución de actividades:** respuesta con retroalimentación inmediata y registro del intento completado.
- **H5. Mecánica Niveles:** desbloqueo del nivel siguiente al alcanzar el 80 % de aciertos; un nivel abierto permanece abierto.
- **H6. Progreso del niño:** consulta docente del nivel y los mejores porcentajes por nivel, el tiempo de juego y las actividades completadas sin repetir.

## Requisitos

- Python 3.13.
- `pip` para instalar las dependencias.
- PowerShell en Windows para seguir los comandos de esta guía.

## Ejecución local

Desde la carpeta del proyecto, cree y active un entorno virtual e instale las dependencias de desarrollo:

```powershell
python -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

```powershell
python -m pip install -r requirements-dev.txt
```

Defina una clave para las sesiones y la contraseña inicial del docente en la sesión actual de PowerShell. Sustituya los valores entre corchetes por valores propios:

```powershell
$env:SECRET_KEY = "[clave de sesión]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

Inicie el servidor:

```powershell
python -m uvicorn app.main:app --reload
```

La aplicación estará disponible en `http://127.0.0.1:8000` y la documentación de la API en `http://127.0.0.1:8000/docs`. Si no se define `DATABASE_URL`, se utiliza SQLite en el archivo local `plataforma.db`.

## Pruebas

Ejecute Ruff y las pruebas automatizadas:

```powershell
ruff check .
```

```powershell
python -m pytest -v
```

## Despliegue

El archivo `render.yaml` configura el servicio web en Render, instala las dependencias de `requirements.txt`, inicia Uvicorn y utiliza `/salud` como comprobación de salud. La configuración genera `SECRET_KEY` automáticamente. En la configuración de variables de entorno del servicio, defina `DOCENTE_CONTRASENA` con una contraseña propia; se utiliza para crear la cuenta inicial del docente cuando todavía no hay docentes registrados.

El flujo de integración continua de GitHub Actions se ejecuta en las solicitudes de incorporación de cambios y en los cambios enviados a `main`. Con Python 3.13, instala las dependencias de desarrollo, ejecuta Ruff y pytest, y comprueba que la aplicación inicie y responda en `/salud`. Render realiza el despliegue cuando pasan las comprobaciones configuradas.

## Dirección pública

La aplicación publicada está en [https://plataforma-ludica-dpem.onrender.com](https://plataforma-ludica-dpem.onrender.com), valor definido por `URL_PUBLICA` en `app/proyecto.py`.

## Limitaciones conocidas

- En Render, la base de datos utiliza SQLite en el almacenamiento temporal del servicio; no se configura un disco persistente.
- En el plan gratuito, ese almacenamiento se borra con cada despliegue y cuando el servicio vuelve a activarse después de una suspensión por inactividad. Al borrarse la base de datos, se pierden los intentos registrados. Al iniciar de nuevo, se crean otra vez el contenido inicial y el docente, si `DOCENTE_CONTRASENA` está configurada.
- `GET /api/actividades` es público y expone las respuestas correctas de las preguntas.
- El navegador envía los aciertos registrados en cada intento; por tanto, esos resultados no constituyen una verificación independiente del servidor.
- Las actividades se limitan a preguntas de opción múltiple. No se incluyen evaluación de pronunciación ni una definición de cuándo se considera aprendida una palabra; el país y la versión de los estándares de referencia tampoco están definidos.
