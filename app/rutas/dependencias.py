"""Dependencias compartidas de las rutas."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Nino
from app.servicios import ninos as servicio_ninos

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Obtiene el niño de la sesión actual o responde 401."""
    nino_id = request.session.get("nino_id")
    if not isinstance(nino_id, int):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    nino = servicio_ninos.obtener_nino(sesion, nino_id)
    if nino is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return nino
