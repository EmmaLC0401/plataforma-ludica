const raizJuego = document.getElementById("juego");

if (raizJuego) {
  const actividadId = raizJuego.dataset.actividadId;
  const siguienteOrden = raizJuego.dataset.siguienteOrden
    ? Number(raizJuego.dataset.siguienteOrden)
    : null;
  const contenido = document.getElementById("contenido-juego");
  const inicio = performance.now();
  let preguntas = [];
  let indicePregunta = 0;
  let aciertos = 0;
  let nivelesAbiertosIniciales = [];

  function mostrarError(mensaje) {
    contenido.replaceChildren();
    const error = document.createElement("p");
    error.setAttribute("role", "alert");
    error.textContent = mensaje;
    contenido.append(error);
    raizJuego.setAttribute("aria-busy", "false");
  }

  function boton(texto, accion) {
    const elemento = document.createElement("button");
    elemento.className = "boton boton-principal";
    elemento.type = "button";
    elemento.textContent = texto;
    elemento.addEventListener("click", accion);
    return elemento;
  }

  async function obtenerProgreso() {
    const respuesta = await fetch("/api/progreso");
    if (!respuesta.ok) throw new Error("No se pudo consultar el progreso.");
    return respuesta.json();
  }

  function mostrarPregunta() {
    const pregunta = preguntas[indicePregunta];
    contenido.replaceChildren();

    const progreso = document.createElement("p");
    progreso.className = "progreso";
    progreso.textContent = `Pregunta ${indicePregunta + 1} de ${preguntas.length}`;
    const enunciado = document.createElement("h2");
    enunciado.textContent = pregunta.enunciado;
    const opciones = document.createElement("div");
    opciones.className = "opciones";

    for (const opcion of pregunta.opciones) {
      opciones.append(boton(opcion, () => enviarRespuesta(pregunta, opcion, opciones)));
    }

    contenido.append(progreso, enunciado, opciones);
    raizJuego.setAttribute("aria-busy", "false");
  }

  async function enviarRespuesta(pregunta, respuesta, opciones) {
    for (const elemento of opciones.querySelectorAll("button")) elemento.disabled = true;

    try {
      const resultado = await fetch(`/api/actividades/${actividadId}/respuestas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pregunta_id: pregunta.id, respuesta }),
      });
      if (!resultado.ok) throw new Error("No se pudo revisar la respuesta.");

      const datos = await resultado.json();
      if (datos.correcta) aciertos += 1;
      mostrarRetroalimentacion(datos);
    } catch (error) {
      mostrarError(error.message);
    }
  }

  function mostrarRetroalimentacion(datos) {
    contenido.replaceChildren();
    const mensaje = document.createElement("p");
    mensaje.className = datos.correcta ? "feedback feedback-correcta" : "feedback";
    mensaje.textContent = datos.correcta
      ? "¡Muy bien!"
      : `La respuesta correcta es: ${datos.respuesta_correcta}`;

    const esUltima = indicePregunta === preguntas.length - 1;
    contenido.append(
      mensaje,
      boton(esUltima ? "Ver resultado" : "Siguiente", esUltima ? guardarIntento : avanzar)
    );
  }

  function avanzar() {
    indicePregunta += 1;
    mostrarPregunta();
  }

  async function guardarIntento() {
    raizJuego.setAttribute("aria-busy", "true");
    try {
      const duracionSegundos = Math.floor((performance.now() - inicio) / 1000);
      const respuesta = await fetch("/api/intentos", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          actividad_id: Number(actividadId),
          aciertos,
          total: preguntas.length,
          duracion_segundos: duracionSegundos,
        }),
      });
      if (!respuesta.ok) throw new Error("No se pudo guardar el resultado.");

      contenido.replaceChildren();
      const resultado = document.createElement("h2");
      resultado.textContent = `Terminaste: ${aciertos} de ${preguntas.length} respuestas correctas.`;
      contenido.append(resultado);
      if (siguienteOrden === null) {
        const mensaje = document.createElement("p");
        mensaje.textContent = "¡Has completado todos los niveles!";
        contenido.append(mensaje);
      } else {
        try {
          const progreso = await obtenerProgreso();
          const siguienteAbierto = progreso.niveles_abiertos.includes(siguienteOrden);
          const estabaAbierto = nivelesAbiertosIniciales.includes(siguienteOrden);
          const mensaje = document.createElement("p");
          mensaje.textContent = siguienteAbierto
            ? estabaAbierto
              ? "El siguiente nivel ya estaba abierto."
              : "¡Abriste el siguiente nivel!"
            : "Aún no abriste el siguiente nivel; sigue practicando para desbloquearlo.";
          contenido.append(mensaje);
        } catch (error) {
          const aviso = document.createElement("p");
          aviso.setAttribute("role", "alert");
          aviso.textContent = `El resultado se guardó, pero ${error.message.toLowerCase()}`;
          contenido.append(aviso);
        }
      }
      raizJuego.setAttribute("aria-busy", "false");
    } catch (error) {
      mostrarError(error.message);
    }
  }

  async function iniciarJuego() {
    try {
      const progreso = await obtenerProgreso();
      nivelesAbiertosIniciales = progreso.niveles_abiertos;
      const respuesta = await fetch(`/api/actividades/${actividadId}/jugar`);
      if (!respuesta.ok) throw new Error("No se pudo cargar la actividad.");

      const datos = await respuesta.json();
      preguntas = datos.preguntas;
      if (preguntas.length === 0) throw new Error("Esta actividad no tiene preguntas.");
      mostrarPregunta();
    } catch (error) {
      mostrarError(error.message);
    }
  }

  iniciarJuego();
}
