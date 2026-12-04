"""Operaciones de persistencia para jugar actividades y registrar intentos."""

from typing import TypedDict

from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Nino, Pregunta
from app.servicios.fechas import ahora_colombia


class PreguntaParaJugar(TypedDict):
    id: int
    enunciado: str
    opciones: list[str]


def obtener_actividad(
    sesion: Session, actividad_id: int
) -> tuple[Actividad, list[PreguntaParaJugar]] | None:
    """Devuelve una actividad y sus preguntas públicas en orden."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    registros = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    ).all()
    preguntas: list[PreguntaParaJugar] = []
    for pregunta in registros:
        assert pregunta.id is not None
        preguntas.append(
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
            }
        )
    return actividad, preguntas


def revisar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> tuple[bool, str] | None:
    """Comprueba una respuesta; devuelve None si no pertenece a la actividad."""
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id,
            Pregunta.actividad_id == actividad_id,
        )
    ).first()
    if pregunta is None:
        return None
    return respuesta == pregunta.respuesta_correcta, pregunta.respuesta_correcta


def registrar_intento(
    sesion: Session,
    nino: Nino,
    actividad_id: int,
    aciertos: int,
    total: int,
    duracion_segundos: int,
) -> Intento | None:
    """Guarda el intento del niño, o devuelve None si la actividad no existe."""
    if sesion.get(Actividad, actividad_id) is None:
        return None

    assert nino.id is not None
    intento = Intento(
        nino_id=nino.id,
        actividad_id=actividad_id,
        aciertos=aciertos,
        total=total,
        duracion_segundos=duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return intento
