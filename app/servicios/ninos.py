"""Operaciones de persistencia para la entrada de los niños."""

from sqlmodel import Session, select

from app.modelos import Clase, Nino

AVATARES = ("colibri", "tortuga", "delfin", "jaguar", "buho", "rana")


def obtener_nino(sesion: Session, nino_id: int) -> Nino | None:
    """Busca un niño por su identificador."""
    return sesion.get(Nino, nino_id)


def listar_ninos_de_clase(sesion: Session, codigo: str) -> list[Nino] | None:
    """Lista los niños de una clase por su id; None indica que no existe."""
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    return list(
        sesion.exec(
            select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
        ).all()
    )


def ingresar_nino(
    sesion: Session, codigo: str, nino_id: int, avatar: str
) -> Nino | None:
    """Guarda el avatar si el niño pertenece a la clase indicada."""
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    nino = sesion.exec(
        select(Nino).where(Nino.id == nino_id, Nino.clase_id == clase.id)
    ).first()
    if nino is None:
        return None

    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
