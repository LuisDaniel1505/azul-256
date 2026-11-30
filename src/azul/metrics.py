"""Métricas de AZUL-256: avalancha, entropía, histograma y rendimiento."""

import math
import secrets
import time

from .cipher import decrypt_block, encrypt_block


def _bits_changed(a, b):
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))


def avalanche_plaintext(key=None, trials=200):
    """Porcentaje promedio de bits cambiados al voltear 1 bit del texto claro."""
    key = key or secrets.token_bytes(32)
    total = 0.0
    for _ in range(trials):
        block = secrets.token_bytes(16)
        base = encrypt_block(block, key)
        idx = secrets.randbelow(16)
        bit = 1 << secrets.randbelow(8)
        modified = bytearray(block)
        modified[idx] ^= bit
        total += _bits_changed(base, encrypt_block(bytes(modified), key)) / 128.0 * 100.0
    return total / trials


def avalanche_key(block=None, trials=200):
    """Porcentaje promedio de bits cambiados al voltear 1 bit de la clave."""
    block = block or secrets.token_bytes(16)
    total = 0.0
    for _ in range(trials):
        key = secrets.token_bytes(32)
        base = encrypt_block(block, key)
        idx = secrets.randbelow(32)
        bit = 1 << secrets.randbelow(8)
        modified = bytearray(key)
        modified[idx] ^= bit
        total += _bits_changed(base, encrypt_block(block, bytes(modified))) / 128.0 * 100.0
    return total / trials


def shannon_entropy(data):
    """Entropía de Shannon en bits por byte."""
    if not data:
        return 0.0
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts if c)


def byte_histogram(data):
    """Frecuencia de cada byte (lista de 256 valores)."""
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    return counts


def chi_square(counts, total):
    """Estadístico chi-cuadrado frente a una distribución uniforme."""
    expected = total / 256.0
    return sum((c - expected) ** 2 / expected for c in counts)


def measure_performance(blocks=2000):
    """Mide el rendimiento de cifrado y descifrado por bloque."""
    key = secrets.token_bytes(32)
    block = secrets.token_bytes(16)

    start = time.perf_counter()
    ciphertext = block
    for _ in range(blocks):
        ciphertext = encrypt_block(block, key)
    encrypt_s = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(blocks):
        decrypt_block(ciphertext, key)
    decrypt_s = time.perf_counter() - start

    return {
        "blocks": blocks,
        "encrypt_s": encrypt_s,
        "decrypt_s": decrypt_s,
        "encrypt_blocks_per_s": blocks / encrypt_s,
        "decrypt_blocks_per_s": blocks / decrypt_s,
    }
