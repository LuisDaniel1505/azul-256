"""Integridad y autenticación (HMAC-SHA256) para AZUL-256."""

import hashlib
import hmac

MAC_SIZE = 32


def derive_mac_key(key):
    """Deriva la subclave de MAC por separación de dominios: SHA256(K || 0x01)."""
    return hashlib.sha256(key + b"\x01").digest()


def compute_mac(mac_key, data):
    """Calcula HMAC-SHA256 de `data` con la subclave de MAC."""
    return hmac.new(mac_key, data, hashlib.sha256).digest()
