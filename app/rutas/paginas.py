"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated, Literal

from fastapi import APIRouter, Form, HTTPException, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep
from app.servicios import ninos as servicio_ninos

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/entrar", response_class=HTMLResponse)
def formulario_entrada(request: Request, error: str | None = None):
    return plantillas.TemplateResponse(
        request,
        "entrar.html",
        {"error": error},
    )


@router.post("/entrar")
def enviar_codigo(
    codigo: Annotated[str, Form()],
) -> RedirectResponse:
    """Normaliza el código y lleva al formulario de selección."""
    codigo_normalizado = codigo.strip().upper()
    if not codigo_normalizado:
        return RedirectResponse("/entrar", status_code=status.HTTP_303_SEE_OTHER)
    return RedirectResponse(
        f"/entrar/{codigo_normalizado}",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def elegir_nino(request: Request, codigo: str, sesion: SesionDep):
    codigo_normalizado = codigo.upper()
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo_normalizado)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {
                "error": "No encontramos esa clase. Revisa el código e inténtalo de nuevo.",
                "codigo": codigo_normalizado,
            },
        )

    return plantillas.TemplateResponse(
        request,
        "elegir_nino.html",
        {
            "codigo": codigo_normalizado,
            "ninos": ninos,
            "avatares": servicio_ninos.AVATARES,
        },
    )


@router.post("/entrar/{codigo}")
def confirmar_ingreso(
    request: Request,
    codigo: str,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[
        Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"],
        Form(),
    ],
) -> RedirectResponse:
    nino = servicio_ninos.ingresar_nino(sesion, codigo.upper(), nino_id, avatar)
    if nino is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    assert nino.id is not None
    request.session["nino_id"] = nino.id
    return RedirectResponse("/juego", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
