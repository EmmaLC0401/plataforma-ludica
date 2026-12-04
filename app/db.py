"""Configuración y dependencias de la base de datos."""

import os
from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

from app.modelos import Actividad, Clase, Docente, Intento, Nino, Pregunta

URL_BASE_DATOS = os.environ.get("DATABASE_URL", "sqlite:///./plataforma.db")
ARGUMENTOS_CONEXION = {"check_same_thread": False} if URL_BASE_DATOS.startswith("sqlite") else {}

motor = create_engine(URL_BASE_DATOS, connect_args=ARGUMENTOS_CONEXION)


def crear_tablas() -> None:
    """Crea las tablas declaradas por los modelos."""
    SQLModel.metadata.create_all(
        motor,
        tables=[
            Clase.__table__,
            Nino.__table__,
            Docente.__table__,
            Actividad.__table__,
            Pregunta.__table__,
            Intento.__table__,
        ],
    )


def obtener_sesion() -> Generator[Session, None, None]:
    """Entrega una sesión y la cierra al finalizar la petición."""
    with Session(motor) as sesion:
        yield sesion
