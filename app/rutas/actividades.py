"""Endpoints HTTP para gestionar actividades del curso."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Actividad, Pregunta
from app.rutas.dependencias import DocenteDep
from app.servicios import actividades as servicio_actividades

router = APIRouter(tags=["Actividades"])

Titulo = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class PreguntaEntrada(BaseModel):
    enunciado: str
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @model_validator(mode="after")
    def validar_respuesta_correcta(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class ActividadEntrada(BaseModel):
    titulo: Titulo
    descripcion: str | None = ""
    orden: int
    preguntas: list[PreguntaEntrada] = Field(min_length=5)


class PreguntaRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descripcion: str | None
    orden: int
    preguntas: list[PreguntaRespuesta]


def _representar_actividad(
    actividad: Actividad, preguntas: list[Pregunta]
) -> ActividadRespuesta:
    assert actividad.id is not None
    respuestas = []
    for pregunta in preguntas:
        assert pregunta.id is not None
        respuestas.append(PreguntaRespuesta.model_validate(pregunta))
    return ActividadRespuesta(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=respuestas,
    )


def _modelo_actividad(datos: ActividadEntrada) -> Actividad:
    return Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )


@router.get("", response_model=list[ActividadRespuesta])
def listar_actividades(
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> list[ActividadRespuesta]:
    """Lista las actividades ordenadas, incluidas sus preguntas."""
    return [
        _representar_actividad(actividad, preguntas)
        for actividad, preguntas in servicio_actividades.listar_actividades(sesion)
    ]


@router.post("", response_model=ActividadRespuesta, status_code=status.HTTP_201_CREATED)
def crear_actividad(
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
    docente: DocenteDep,
) -> ActividadRespuesta:
    """Crea una actividad con sus preguntas."""
    actividad = _modelo_actividad(datos)
    creada, preguntas_creadas = servicio_actividades.crear_actividad(
        sesion, actividad, datos.preguntas
    )
    return _representar_actividad(creada, preguntas_creadas)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def obtener_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    """Devuelve una actividad con sus preguntas."""
    resultado = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    actividad, preguntas = resultado
    return _representar_actividad(actividad, preguntas)


@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
    docente: DocenteDep,
) -> ActividadRespuesta:
    """Reemplaza los datos y las preguntas de una actividad."""
    cambios = _modelo_actividad(datos)
    resultado = servicio_actividades.actualizar_actividad(
        sesion, actividad_id, cambios, datos.preguntas
    )
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    actividad, preguntas_actualizadas = resultado
    return _representar_actividad(actividad, preguntas_actualizadas)


@router.delete(
    "/{actividad_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def eliminar_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
    docente: DocenteDep,
) -> Response:
    """Elimina una actividad y sus preguntas."""
    if not servicio_actividades.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
