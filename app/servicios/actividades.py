"""Operaciones de persistencia para las actividades y sus preguntas."""

from collections.abc import Sequence
from typing import Protocol

from sqlmodel import Session, select

from app.modelos import Actividad, Pregunta


class DatosPregunta(Protocol):
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


def _preguntas_de_actividad(sesion: Session, actividad_id: int) -> list[Pregunta]:
    return list(
        sesion.exec(
            select(Pregunta)
            .where(Pregunta.actividad_id == actividad_id)
            .order_by(Pregunta.id)
        ).all()
    )


def listar_actividades(sesion: Session) -> list[tuple[Actividad, list[Pregunta]]]:
    """Devuelve las actividades ordenadas y sus preguntas."""
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    return [
        (actividad, _preguntas_de_actividad(sesion, actividad.id))
        for actividad in actividades
        if actividad.id is not None
    ]


def crear_actividad(
    sesion: Session, actividad: Actividad, preguntas: Sequence[DatosPregunta]
) -> tuple[Actividad, list[Pregunta]]:
    """Guarda una actividad nueva junto con sus preguntas."""
    sesion.add(actividad)
    sesion.flush()
    assert actividad.id is not None

    sesion.add_all(
        [
            Pregunta(
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
                actividad_id=actividad.id,
            )
            for pregunta in preguntas
        ]
    )
    sesion.commit()
    sesion.refresh(actividad)
    return actividad, _preguntas_de_actividad(sesion, actividad.id)


def obtener_actividad(
    sesion: Session, actividad_id: int
) -> tuple[Actividad, list[Pregunta]] | None:
    """Busca una actividad y sus preguntas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    assert actividad.id is not None
    return actividad, _preguntas_de_actividad(sesion, actividad.id)


def actualizar_actividad(
    sesion: Session,
    actividad_id: int,
    cambios: Actividad,
    preguntas: Sequence[DatosPregunta],
) -> tuple[Actividad, list[Pregunta]] | None:
    """Reemplaza los datos de una actividad y todas sus preguntas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    preguntas_anteriores = _preguntas_de_actividad(sesion, actividad_id)
    for pregunta in preguntas_anteriores:
        sesion.delete(pregunta)

    actividad.titulo = cambios.titulo
    actividad.descripcion = cambios.descripcion
    actividad.orden = cambios.orden
    sesion.add_all(
        [
            Pregunta(
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
                actividad_id=actividad_id,
            )
            for pregunta in preguntas
        ]
    )
    sesion.commit()
    sesion.refresh(actividad)
    return actividad, _preguntas_de_actividad(sesion, actividad_id)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    """Elimina una actividad y sus preguntas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    for pregunta in _preguntas_de_actividad(sesion, actividad_id):
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
