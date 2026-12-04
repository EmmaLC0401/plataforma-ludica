"""Dependencias compartidas de las rutas."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Docente, Nino
from app.servicios import docentes as servicio_docentes
from app.servicios import ninos as servicio_ninos

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def docente_actual(request: Request, sesion: SesionDep) -> Docente:
    """Obtiene el docente de la sesión actual o responde 401."""
    docente_id = request.session.get("docente_id")
    if not isinstance(docente_id, int):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    docente = servicio_docentes.obtener_docente(sesion, docente_id)
    if docente is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return docente


DocenteDep = Annotated[Docente, Depends(docente_actual)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Obtiene el niño de la sesión actual o responde 401."""
    nino_id = request.session.get("nino_id")
    if not isinstance(nino_id, int):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    nino = servicio_ninos.obtener_nino(sesion, nino_id)
    if nino is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return nino
