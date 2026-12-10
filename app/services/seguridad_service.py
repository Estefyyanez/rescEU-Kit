"""Servicio de cifrado en reposo compatible con RGPD (RNF-04)."""

import base64
import hashlib

from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings


def _construir_clave_fernet() -> bytes:
    """Obtiene la clave Fernet desde la configuración o la deriva de forma segura."""
    clave_configurada = getattr(settings, "RESCEU_ENCRYPTION_KEY", "").strip()
    fuente = clave_configurada or settings.SECRET_KEY

    # Si ya es una clave Fernet válida en base64 URL-safe de 32 bytes, se usa tal cual.
    if clave_configurada:
        try:
            decodificada = base64.urlsafe_b64decode(clave_configurada.encode("utf-8"))
            if len(decodificada) == 32:
                return clave_configurada.encode("utf-8")
        except Exception:
            pass

    digest = hashlib.sha256(fuente.encode("utf-8")).digest()
    return base64.urlsafe_b64encode(digest)


def obtener_cifrador() -> Fernet:
    """Devuelve una instancia Fernet lista para cifrar y descifrar."""
    return Fernet(_construir_clave_fernet())


def cifrar_dato(texto_plano: str) -> str:
    """Cifra un texto personal en reposo devolviendo el token cifrado."""
    limpio = (texto_plano or "").strip()
    if not limpio:
        return ""
    token = obtener_cifrador().encrypt(limpio.encode("utf-8"))
    return token.decode("utf-8")


def descifrar_dato(token_cifrado: str) -> str:
    """Descifra un token previamente cifrado con Fernet."""
    if not token_cifrado:
        return ""
    try:
        plano = obtener_cifrador().decrypt(token_cifrado.encode("utf-8"))
        return plano.decode("utf-8")
    except InvalidToken:
        return "[Dato no descifrable con la clave actual]"
