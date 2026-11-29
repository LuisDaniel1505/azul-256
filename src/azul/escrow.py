"""Escrow de clave de AZUL-256.

La clave maestra se cifra con una passphrase de recuperación derivada vía
PBKDF2, usando el propio AZUL-256 en CBC + HMAC. El salt queda en el encabezado
del archivo de escrow.
"""

import secrets

from .format import IV_SIZE, MAGIC, SALT_SIZE, decrypt, encrypt
from .keys import derive_key


def create_escrow(master_key, passphrase):
    """Cifra la clave maestra con una passphrase y devuelve el contenido de escrow."""
    salt = secrets.token_bytes(SALT_SIZE)
    derived = derive_key(passphrase, salt)
    return encrypt(master_key, derived, salt=salt)


def recover_key(escrow_payload, passphrase):
    """Recupera la clave maestra desde el contenido de escrow y la passphrase."""
    salt_start = len(MAGIC) + 1 + IV_SIZE
    salt = escrow_payload[salt_start:salt_start + SALT_SIZE]
    derived = derive_key(passphrase, salt)
    return decrypt(escrow_payload, derived)
