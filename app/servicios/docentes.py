"""Operaciones de persistencia y autenticación para docentes."""

from sqlmodel import Session, select

from app.modelos import Docente
from app.servicios.seguridad import generar_hash, verificar_contrasena


def obtener_docente(sesion: Session, docente_id: int) -> Docente | None:
    """Busca un docente por su identificador."""
    return sesion.get(Docente, docente_id)


def crear_docente(sesion: Session, usuario: str, contrasena: str) -> Docente:
    """Guarda un docente, almacenando únicamente el hash de su contraseña."""
    docente = Docente(
        usuario=usuario,
        hash_contrasena=generar_hash(contrasena),
    )
    sesion.add(docente)
    sesion.commit()
    sesion.refresh(docente)
    return docente


def autenticar(sesion: Session, usuario: str, contrasena: str) -> Docente | None:
    """Devuelve el docente si las credenciales son correctas."""
    docente = sesion.exec(
        select(Docente).where(Docente.usuario == usuario)
    ).first()
    if docente is None or not verificar_contrasena(
        contrasena, docente.hash_contrasena
    ):
        return None
    return docente
