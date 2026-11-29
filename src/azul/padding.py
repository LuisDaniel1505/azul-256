"""Relleno PKCS#7 para AZUL-256."""

BLOCK_SIZE = 16


def pkcs7_pad(data, block_size=BLOCK_SIZE):
    """Añade relleno PKCS#7 hasta completar un múltiplo del tamaño de bloque."""
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len]) * pad_len


def pkcs7_unpad(data, block_size=BLOCK_SIZE):
    """Elimina y valida el relleno PKCS#7."""
    if not data or len(data) % block_size != 0:
        raise ValueError("longitud inválida para PKCS#7")
    pad_len = data[-1]
    if pad_len < 1 or pad_len > block_size:
        raise ValueError("relleno PKCS#7 inválido")
    if data[-pad_len:] != bytes([pad_len]) * pad_len:
        raise ValueError("relleno PKCS#7 inválido")
    return data[:-pad_len]
