"""Reglas de progreso para la mecánica de niveles."""

from sqlmodel import Session, select

from app.modelos import Actividad, Intento

UMBRAL_NIVELES = 80


def niveles_abiertos(sesion: Session, nino_id: int) -> list[int]:
    """Devuelve los niveles abiertos según el mejor intento del niño en cada nivel."""
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    if not actividades:
        return []

    intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino_id)).all()
    mejores: dict[int, tuple[int, int]] = {}
    for intento in intentos:
        if intento.total <= 0:
            continue
        mejor_actual = mejores.get(intento.actividad_id)
        if mejor_actual is None or intento.aciertos * mejor_actual[1] > (
            mejor_actual[0] * intento.total
        ):
            mejores[intento.actividad_id] = (intento.aciertos, intento.total)

    abiertos = [actividades[0].orden]
    for actividad, siguiente in zip(actividades, actividades[1:], strict=False):
        assert actividad.id is not None
        mejor = mejores.get(actividad.id)
        if mejor is None or mejor[0] * 100 < mejor[1] * UMBRAL_NIVELES:
            break
        abiertos.append(siguiente.orden)

    return abiertos


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Punto de extensión llamado después de guardar un intento."""


def progreso(sesion: Session, nino_id: int) -> dict[str, list[int]]:
    """Devuelve el estado de progreso que puede consultar el niño."""
    return {"niveles_abiertos": niveles_abiertos(sesion, nino_id)}
