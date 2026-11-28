"""S-box de AZUL-256.

Construida desde primeros principios como el inverso multiplicativo en GF(2^8)
seguido de una transformación afín propia:

    S(x) = L(x^-1) xor 0x0A
    L(b) = b xor rotl(b,1) xor rotl(b,3) xor rotl(b,4) xor rotl(b,6)

La parte lineal L es una suma XOR de rotaciones a la izquierda; la constante
0x0A garantiza que no existan puntos fijos.
"""

from . import gf

AFFINE_OFFSETS = (0, 1, 3, 4, 6)
AFFINE_CONST = 0x0A


def _rotl(b: int, k: int) -> int:
    """Rota un byte k bits a la izquierda (bit 0 = menos significativo)."""
    k &= 7
    if k == 0:
        return b
    return ((b << k) | (b >> (8 - k))) & 0xFF


def _linear(b: int) -> int:
    """Parte lineal de la transformación afín: suma XOR de rotaciones."""
    result = 0
    for offset in AFFINE_OFFSETS:
        result ^= _rotl(b, offset)
    return result


def _build_sbox() -> list[int]:
    return [_linear(gf.inv(x)) ^ AFFINE_CONST for x in range(256)]


def _build_inv_sbox(sbox: list[int]) -> list[int]:
    inv = [0] * 256
    for x in range(256):
        inv[sbox[x]] = x
    return inv


SBOX = _build_sbox()
INV_SBOX = _build_inv_sbox(SBOX)


def sub_byte(x: int) -> int:
    """Aplica la S-box a un byte."""
    return SBOX[x]


def inv_sub_byte(x: int) -> int:
    """Aplica la S-box inversa a un byte."""
    return INV_SBOX[x]
