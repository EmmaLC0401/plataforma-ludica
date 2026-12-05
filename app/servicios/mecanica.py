"""Reglas de progreso para la mecánica de niveles."""

from collections.abc import Sequence

from sqlmodel import Session, select

from app.modelos import Actividad, Intento

UMBRAL_NIVELES = 80


def resumen_niveles(
    actividades: Sequence[Actividad], intentos: Sequence[Intento]
) -> tuple[list[int], dict[int, float]]:
    """Calcula los niveles abiertos y el mejor porcentaje de cada nivel."""
    if not actividades:
        return [], {}

    actividades_por_id = {
        actividad.id: actividad
        for actividad in actividades
        if actividad.id is not None
    }
    mejores_por_actividad: dict[int, tuple[int, int]] = {}
    mejores_por_nivel: dict[int, tuple[int, int]] = {}
    for intento in intentos:
        actividad = actividades_por_id.get(intento.actividad_id)
        if intento.total <= 0 or actividad is None or actividad.id is None:
            continue
        mejor_actividad = mejores_por_actividad.get(actividad.id)
        if mejor_actividad is None or intento.aciertos * mejor_actividad[1] > (
            mejor_actividad[0] * intento.total
        ):
            mejores_por_actividad[actividad.id] = (intento.aciertos, intento.total)
        mejor_nivel = mejores_por_nivel.get(actividad.orden)
        if mejor_nivel is None or intento.aciertos * mejor_nivel[1] > (
            mejor_nivel[0] * intento.total
        ):
            mejores_por_nivel[actividad.orden] = (intento.aciertos, intento.total)

    abiertos = [actividades[0].orden]
    for actividad, siguiente in zip(actividades, actividades[1:], strict=False):
        assert actividad.id is not None
        mejor = mejores_por_actividad.get(actividad.id)
        if mejor is None or mejor[0] * 100 < mejor[1] * UMBRAL_NIVELES:
            break
        abiertos.append(siguiente.orden)

    porcentajes = {
        nivel: aciertos * 100.0 / total
        for nivel, (aciertos, total) in mejores_por_nivel.items()
    }
    return abiertos, porcentajes


def niveles_abiertos(sesion: Session, nino_id: int) -> list[int]:
    """Devuelve los niveles abiertos según el mejor intento del niño en cada nivel."""
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino_id)).all()
    niveles, _ = resumen_niveles(actividades, intentos)
    return niveles


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Punto de extensión llamado después de guardar un intento."""


def progreso(sesion: Session, nino_id: int) -> dict[str, list[int]]:
    """Devuelve el estado de progreso que puede consultar el niño."""
    return {"niveles_abiertos": niveles_abiertos(sesion, nino_id)}
