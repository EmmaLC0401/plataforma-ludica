"""Utilidades para almacenar y verificar contraseñas de forma segura."""

import hashlib
import hmac
import secrets

ITERACIONES_PBKDF2 = 600_000
LONGITUD_SAL = 16


def generar_hash(contrasena: str) -> str:
    """Genera un hash PBKDF2-SHA256 con una sal aleatoria."""
    sal = secrets.token_bytes(LONGITUD_SAL)
    hash_contrasena = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, ITERACIONES_PBKDF2
    )
    return f"pbkdf2_sha256${ITERACIONES_PBKDF2}${sal.hex()}${hash_contrasena.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Compara una contraseña con el hash almacenado."""
    try:
        algoritmo, iteraciones_texto, sal_texto, hash_texto = hash_guardado.split("$")
        iteraciones = int(iteraciones_texto)
        sal = bytes.fromhex(sal_texto)
        hash_esperado = bytes.fromhex(hash_texto)
    except ValueError:
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or iteraciones != ITERACIONES_PBKDF2
        or len(sal) != LONGITUD_SAL
        or len(hash_esperado) != hashlib.sha256().digest_size
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, iteraciones
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)
