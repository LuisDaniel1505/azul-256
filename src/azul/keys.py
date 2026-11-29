"""Gestión de claves de AZUL-256: generación y derivación por passphrase."""

import hashlib
import secrets

KEY_SIZE = 32
PBKDF2_ITERATIONS = 200_000


def generate_key():
    """Genera una clave maestra de 256 bits con el CSPRNG del sistema."""
    return secrets.token_bytes(KEY_SIZE)


def derive_key(passphrase, salt, iterations=PBKDF2_ITERATIONS):
    """Deriva una clave de 256 bits desde una passphrase con PBKDF2-HMAC-SHA256."""
    if isinstance(passphrase, str):
        passphrase = passphrase.encode("utf-8")
    return hashlib.pbkdf2_hmac("sha256", passphrase, salt, iterations, dklen=KEY_SIZE)
