"""Endpoints de ingreso y salida del docente."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios import docentes as servicio_docentes

router = APIRouter(tags=["Docente"])
plantillas = Jinja2Templates(directory=Path(__file__).resolve().parent.parent / "templates")


class CredencialesDocente(BaseModel):
    usuario: str
    contrasena: str


@router.post("/api/docente/ingreso")
def ingreso_api(
    credenciales: CredencialesDocente,
    request: Request,
    sesion: SesionDep,
) -> dict[str, str]:
    """Autentica al docente y crea su sesión."""
    docente = servicio_docentes.autenticar(
        sesion, credenciales.usuario, credenciales.contrasena
    )
    if docente is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    assert docente.id is not None
    request.session["docente_id"] = docente.id
    return {"usuario": docente.usuario}


@router.post(
    "/api/docente/salida",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def salida_api(request: Request) -> Response:
    """Elimina la sesión autenticada del docente."""
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_ingreso(request: Request) -> HTMLResponse:
    """Muestra el formulario de ingreso del docente."""
    return plantillas.TemplateResponse(
        request,
        "docente_ingreso.html",
        {"error": None},
    )


@router.post("/docente/ingreso")
def enviar_ingreso(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
) -> Response:
    """Autentica el formulario y muestra un aviso cuando falla."""
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"error": "Usuario o contraseña incorrectos."},
        )

    assert docente.id is not None
    request.session["docente_id"] = docente.id
    return RedirectResponse("/docente/reporte", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_reporte(docente: DocenteDep) -> HTMLResponse:
    """Proporciona el destino protegido del ingreso del docente."""
    return HTMLResponse("<main><h1>Reporte del docente</h1></main>")
