# Especificación

## Contexto

El cliente es un instituto de inglés que ofrece una plataforma de vocabulario a colegios
cuyos docentes no siempre dominan el idioma. El producto está dirigido a niños de primaria
y a los docentes que acompañan su aprendizaje. El vocabulario previsto cubre animales,
colores, números, comida, la familia, partes de la casa y objetos del salón, con referencia
a estándares de inglés para primaria del Ministerio de Educación, todavía sin país ni
versión especificados.

El docente elige los temas y consulta el avance de cada niño. El niño practica mediante
actividades compuestas únicamente por preguntas de opción múltiple. La mecánica del MVP es
Niveles: cada actividad corresponde a un nivel y los aciertos determinan si se desbloquea
el siguiente.

## Historias de usuario

### H1. El docente gestiona las actividades del curso.

Como docente, quiero elegir los temas y disponer de actividades del curso con una estructura
definida, para ofrecer a los niños el vocabulario que van a practicar.

**Criterios de aceptación**

- Dado el catálogo de vocabulario del curso, cuando el docente elige temas, entonces puede
  elegir entre animales, colores, números, comida, la familia, partes de la casa y objetos
  del salón.
- Dada una actividad del curso, cuando se consulta su contenido, entonces contiene al menos
  5 preguntas; cada pregunta tiene un enunciado, de 3 a 4 opciones y una sola respuesta
  correcta.

### H2. La plataforma inicia con contenido del curso.

Como docente, quiero que la plataforma cargue contenido de ejemplo cuando todavía no hay
datos, para disponer de una clase y actividades iniciales.

**Criterios de aceptación**

- Dada una base de datos vacía, cuando se inicia la aplicación, entonces carga una clase de
  ejemplo, 3 actividades con 5 preguntas cada una y 3 niños ficticios.
- Dada una base de datos que contiene datos, cuando se inicia la aplicación, entonces no
  vuelve a cargar el contenido inicial.

### H3. El niño entra con el código de la clase, su alias y un avatar.

Como niño, quiero entrar con el código de mi clase, mi alias y un avatar, para identificarme
en la plataforma sin usar correo electrónico.

**Criterios de aceptación**

- Dado el niño en la entrada, cuando escribe el código de la clase, entonces puede elegir su
  alias entre los niños de esa clase.
- Dada la selección de avatar, cuando el niño elige uno, entonces se guarda el valor
  correspondiente a uno de estos seis avatares: `colibri`, `tortuga`, `delfin`, `jaguar`,
  `buho` o `rana`.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó.

Como niño, quiero responder las preguntas de una actividad y ver el resultado de cada
respuesta antes de pasar a la siguiente pregunta, para saber si acerté.

**Criterios de aceptación**

- Dada una pregunta, cuando el niño selecciona una opción, entonces la plataforma indica si
  acertó antes de mostrar la siguiente pregunta; cada pregunta tiene de 3 a 4 opciones y
  una sola respuesta correcta.
- Dada una actividad completa, cuando el niño termina sus preguntas, entonces se registra
  un intento con los aciertos, el total de preguntas, la duración en segundos y la fecha.

### H5. La plataforma aplica la regla de la mecánica.

Como niño, quiero avanzar por niveles según mis aciertos, para desbloquear el nivel siguiente
al alcanzar la meta.

**Criterios de aceptación**

- Dado el recorrido de niveles, cuando el niño comienza, entonces el nivel 1 está abierto y
  cada actividad corresponde a un nivel según su campo `orden`.
- Dado un nivel anterior, cuando el niño obtiene al menos 80 % en un intento, entonces se
  abre el siguiente nivel; con 5 preguntas, 4 aciertos lo abren y 3 aciertos no.
- Dado un nivel que ya está abierto, cuando un intento posterior obtiene un porcentaje menor,
  entonces el nivel permanece abierto.

### H6. El docente consulta el progreso de cada niño.

Como docente, quiero consultar el progreso y las métricas de cada niño, para conocer su
avance en los niveles y el tiempo que practica.

**Criterios de aceptación**

- Dado un niño con intentos registrados, cuando el docente consulta su progreso, entonces
  ve en qué nivel está y el mejor porcentaje obtenido en cada nivel; el porcentaje se calcula
  como aciertos dividido por el total de preguntas y multiplicado por 100.
- Dados los intentos de un niño, cuando el docente consulta sus métricas, entonces el tiempo
  de juego es la suma de las duraciones de sus intentos y las actividades completadas se
  cuentan sin repetir.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | Permitir que el docente elija temas del curso: animales, colores, números, comida, la familia, partes de la casa y objetos del salón. | H1 |
| RF2 | Definir cada actividad como un grupo de al menos 5 preguntas; cada pregunta tiene enunciado, de 3 a 4 opciones y una sola respuesta correcta. | H1 |
| RF3 | Si la base de datos está vacía al iniciar, cargar una clase de ejemplo, 3 actividades con 5 preguntas cada una y 3 niños ficticios. | H2 |
| RF4 | Permitir que el niño escriba el código de clase, elija su alias entre los niños de esa clase y seleccione uno de los 6 avatares identificados por `colibri`, `tortuga`, `delfin`, `jaguar`, `buho` y `rana`. | H3 |
| RF5 | Indicar el resultado de la respuesta del niño antes de mostrar la siguiente pregunta. | H4 |
| RF6 | Al completar una actividad, registrar un intento con aciertos, total de preguntas, duración en segundos y fecha. | H4 |
| RF7 | Tratar cada actividad como un nivel según su campo `orden`; mantener abierto el nivel 1 y abrir el siguiente cuando un intento del nivel anterior alcanza al menos 80 %. | H5 |
| RF8 | Mantener abierto un nivel una vez desbloqueado, aunque un intento posterior obtenga un porcentaje menor. | H5 |
| RF9 | Mostrar al docente el nivel actual de cada niño, su mejor porcentaje en cada nivel (aciertos dividido por el total de preguntas y multiplicado por 100), el tiempo de juego como suma de la duración de sus intentos y el número de actividades completadas sin repetir. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | Los requisitos no funcionales medibles no están definidos en los documentos del encargo. | Revisar las respuestas del cliente y actualizar esta especificación si se acuerdan valores verificables. |

## Casos límite

- Si la base de datos ya contiene datos, el inicio no vuelve a insertar el contenido inicial.
- Si un intento de un nivel con 5 preguntas obtiene 3 aciertos, no se abre el siguiente nivel; con 4 aciertos sí se abre.
- Si un nivel ya se abrió, un resultado inferior en un intento posterior no lo cierra.
- Solo se registra un intento cuando el niño completa la actividad.
- Si el niño no completa una actividad, no existe un intento completado que contribuya a las métricas definidas.

## Fuera de alcance

- Actividades que no sean preguntas de opción múltiple, incluidas las de arrastrar y soltar.
- Evaluación automática de la pronunciación del niño.
- Determinar cuántas palabras ha aprendido un niño; no se definió cuándo una palabra cuenta como aprendida.
- Autenticación o acceso del niño mediante correo electrónico.
- Definir país y versión de los estándares, así como los grados o edades concretos de primaria, hasta que el cliente los precise.

## Criterios de terminado

- Las seis historias de usuario tienen al menos dos criterios de aceptación comprobables.
- Todas las actividades del MVP respetan la estructura de preguntas, opciones y respuesta correcta definida en RF2.
- Los requisitos funcionales y los criterios de aceptación no contradicen las respuestas del cliente sobre contenido inicial, entrada del niño, intentos, métricas y desbloqueo de niveles.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿A qué país y versión de los estándares del Ministerio de Educación debe ajustarse el vocabulario? | Por definir |
| ¿A qué grados o edades de primaria se dirige la plataforma? | Por definir |
| ¿Qué condición determina que una palabra se considere aprendida y se cuente para cada niño? | Por definir |
| ¿Cómo se determina si el niño pronuncia bien una palabra? | Por definir |
| ¿Qué eventos delimitan la duración que se registra para un intento? | Por definir |
| ¿Cómo se relacionan los temas que elige el docente con las actividades y niveles que recorre el niño? | Por definir |
| ¿Qué ocurre si el niño abandona un nivel antes de terminarlo? | Por definir |
