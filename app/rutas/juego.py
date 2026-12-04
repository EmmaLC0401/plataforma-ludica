"""Endpoints HTTP para la experiencia de juego del niño."""

from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import juego as servicio_juego
from app.servicios import mecanica as servicio_mecanica

router = APIRouter(tags=["Juego"])


class PreguntaJuego(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuego(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    preguntas: list[PreguntaJuego]


class RespuestaEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class RespuestaSalida(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos(self) -> "IntentoEntrada":
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas")
        return self


class IntentoSalida(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: float
    fecha: datetime


@router.get(
    "/api/actividades/{actividad_id}/jugar",
    response_model=ActividadJuego,
)
def obtener_actividad_para_jugar(
    actividad_id: int,
    sesion: SesionDep,
    _: Annotated[Nino, Depends(nino_actual)],
) -> ActividadJuego:
    """Entrega las preguntas sin exponer sus respuestas correctas."""
    resultado = servicio_juego.obtener_actividad(sesion, actividad_id)
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    actividad, preguntas = resultado
    assert actividad.id is not None
    return ActividadJuego(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuego.model_validate(pregunta)
            for pregunta in preguntas
        ],
    )


@router.post(
    "/api/actividades/{actividad_id}/respuestas",
    response_model=RespuestaSalida,
)
def revisar_respuesta(
    actividad_id: int,
    datos: RespuestaEntrada,
    sesion: SesionDep,
    _: Annotated[Nino, Depends(nino_actual)],
) -> RespuestaSalida:
    """Revisa una respuesta y devuelve la solución solo después del intento."""
    resultado = servicio_juego.revisar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    correcta, respuesta_correcta = resultado
    return RespuestaSalida(
        correcta=correcta,
        respuesta_correcta=respuesta_correcta,
    )


@router.post(
    "/api/intentos",
    response_model=IntentoSalida,
    status_code=status.HTTP_201_CREATED,
)
def crear_intento(
    datos: IntentoEntrada,
    sesion: SesionDep,
    nino: Annotated[Nino, Depends(nino_actual)],
) -> IntentoSalida:
    """Registra el intento del niño actualmente autenticado."""
    intento = servicio_juego.registrar_intento(
        sesion,
        nino,
        datos.actividad_id,
        datos.aciertos,
        datos.total,
        datos.duracion_segundos,
    )
    if intento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    assert nino.id is not None
    servicio_mecanica.al_registrar_intento(sesion, nino.id)
    assert intento.id is not None
    return IntentoSalida(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=intento.aciertos / intento.total * 100,
        fecha=intento.fecha,
    )


@router.get("/api/progreso")
def consultar_progreso(
    sesion: SesionDep,
    nino: Annotated[Nino, Depends(nino_actual)],
) -> dict[str, list[int]]:
    """Devuelve el progreso del niño autenticado."""
    assert nino.id is not None
    return servicio_mecanica.progreso(sesion, nino.id)
