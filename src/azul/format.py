"""Formato de archivo cifrado y API de cifrado/descifrado de AZUL-256.

El archivo se compone de: magic | versión | IV | salt | texto cifrado | MAC.
El esquema es encrypt-then-MAC (primero se cifra, luego se autentica).
"""

import hmac
import secrets

from .mac import MAC_SIZE, compute_mac, derive_mac_key
from .mode import cbc_decrypt, cbc_encrypt
from .padding import BLOCK_SIZE, pkcs7_pad, pkcs7_unpad

MAGIC = b"AZUL"
VERSION = 1
IV_SIZE = BLOCK_SIZE
SALT_SIZE = 16
HEADER_SIZE = len(MAGIC) + 1 + IV_SIZE + SALT_SIZE  # 37


def encrypt(plaintext, key, salt=None):
    """Cifra un mensaje con el formato completo (encrypt-then-MAC)."""
    if salt is None:
        salt = secrets.token_bytes(SALT_SIZE)
    if len(salt) != SALT_SIZE:
        raise ValueError("el salt debe tener 16 bytes")

    iv = secrets.token_bytes(IV_SIZE)
    ciphertext = cbc_encrypt(pkcs7_pad(plaintext), key, iv)
    header = MAGIC + bytes([VERSION]) + iv + salt
    tag = compute_mac(derive_mac_key(key), header + ciphertext)
    return header + ciphertext + tag


def decrypt(payload, key):
    """Descifra y verifica la integridad de un mensaje con el formato completo."""
    if len(payload) < HEADER_SIZE + MAC_SIZE:
        raise ValueError("archivo cifrado inválido o truncado")

    header = payload[:HEADER_SIZE]
    if header[:len(MAGIC)] != MAGIC:
        raise ValueError("magic inválido: no es un archivo de AZUL-256")
    if header[len(MAGIC)] != VERSION:
        raise ValueError("versión de formato no soportada")

    iv = header[len(MAGIC) + 1:len(MAGIC) + 1 + IV_SIZE]
    ciphertext = payload[HEADER_SIZE:-MAC_SIZE]
    tag = payload[-MAC_SIZE:]

    expected = compute_mac(derive_mac_key(key), header + ciphertext)
    if not hmac.compare_digest(tag, expected):
        raise ValueError("verificación de integridad fallida (MAC inválido)")

    return pkcs7_unpad(cbc_decrypt(ciphertext, key, iv))
