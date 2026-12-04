"""Consultas agregadas para el reporte de progreso del docente."""

from sqlalchemy import func
from sqlmodel import Session, select

from app.modelos import Intento, Nino


def listar_progreso(sesion: Session, alias: str | None = None) -> list[dict[str, int | str]]:
    """Devuelve las métricas de cada niño, opcionalmente filtradas por alias."""
    resumen_intentos = (
        select(
            Intento.nino_id.label("nino_id"),
            func.count(Intento.id).label("intentos"),
            func.count(func.distinct(Intento.actividad_id)).label(
                "actividades_completadas"
            ),
            func.sum(Intento.duracion_segundos).label("tiempo_juego_segundos"),
        )
        .group_by(Intento.nino_id)
        .subquery()
    )
    consulta = (
        select(
            Nino.id.label("nino_id"),
            Nino.alias.label("alias"),
            Nino.avatar.label("avatar"),
            func.coalesce(resumen_intentos.c.intentos, 0).label("intentos"),
            func.coalesce(
                resumen_intentos.c.actividades_completadas, 0
            ).label("actividades_completadas"),
            func.coalesce(
                resumen_intentos.c.tiempo_juego_segundos, 0
            ).label("tiempo_juego_segundos"),
        )
        .outerjoin(resumen_intentos, resumen_intentos.c.nino_id == Nino.id)
        .order_by(func.lower(Nino.alias), Nino.id)
    )
    if alias:
        consulta = consulta.where(
            func.lower(Nino.alias).contains(alias.lower(), autoescape=True)
        )

    return [
        {
            "nino_id": nino_id,
            "alias": nombre_alias,
            "avatar": avatar,
            "intentos": intentos,
            "actividades_completadas": actividades_completadas,
            "tiempo_juego_segundos": tiempo_juego_segundos,
        }
        for (
            nino_id,
            nombre_alias,
            avatar,
            intentos,
            actividades_completadas,
            tiempo_juego_segundos,
        ) in sesion.exec(consulta).all()
    ]
