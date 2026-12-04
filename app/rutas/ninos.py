"""Endpoints HTTP para la entrada y sesión del niño."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from pydantic import BaseModel, ConfigDict

from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import ninos as servicio_ninos

router = APIRouter(tags=["Niños"])

Avatar = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class IngresoNino(BaseModel):
    codigo: str
    nino_id: int
    avatar: Avatar


class NinoRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str


@router.get(
    "/api/clases/{codigo}/ninos",
    response_model=list[NinoRespuesta],
)
def listar_ninos(codigo: str, sesion: SesionDep) -> list[NinoRespuesta]:
    """Lista los niños de la clase ordenados por id."""
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return ninos


@router.post("/api/ingreso", response_model=NinoRespuesta)
def ingresar(
    datos: IngresoNino,
    request: Request,
    sesion: SesionDep,
) -> NinoRespuesta:
    """Guarda el avatar y registra al niño en la sesión."""
    nino = servicio_ninos.ingresar_nino(
        sesion, datos.codigo, datos.nino_id, datos.avatar
    )
    if nino is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    assert nino.id is not None
    request.session["nino_id"] = nino.id
    return NinoRespuesta.model_validate(nino)


@router.get("/api/yo", response_model=NinoRespuesta)
def obtener_nino_actual(
    nino: Annotated[Nino, Depends(nino_actual)],
) -> NinoRespuesta:
    """Devuelve los datos del niño de la sesión."""
    return NinoRespuesta.model_validate(nino)


@router.post(
    "/api/salida",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def salir(request: Request) -> Response:
    """Elimina la identidad del niño de la sesión."""
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
