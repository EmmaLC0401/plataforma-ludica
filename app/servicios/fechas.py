"""Funciones para manejar fechas del proyecto."""

from datetime import datetime, timedelta, timezone


def ahora_colombia() -> datetime:
    """Devuelve la hora actual de Colombia sin información de zona horaria."""
    return datetime.now(timezone(timedelta(hours=-5))).replace(tzinfo=None)
