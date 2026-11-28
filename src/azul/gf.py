"""Aritmética en GF(2^8) para AZUL-256.

Polinomio irreducible: m(x) = x^8 + x^4 + x^3 + x + 1 (0x11B).
Tras cada desplazamiento la reducción usa los 8 bits bajos de m(x), 0x1B.
"""

GF_MOD = 0x1B


def mul(a: int, b: int) -> int:
    """Multiplica dos bytes en GF(2^8)."""
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        carry = a & 0x80
        a = (a << 1) & 0xFF
        if carry:
            a ^= GF_MOD
        b >>= 1
    return result


def gf_pow(base: int, exp: int) -> int:
    """Exponenciación en GF(2^8) por cuadrados repetidos."""
    result = 1
    while exp:
        if exp & 1:
            result = mul(result, base)
        base = mul(base, base)
        exp >>= 1
    return result


def inv(a: int) -> int:
    """Inverso multiplicativo en GF(2^8); por convención inv(0) = 0."""
    if a == 0:
        return 0
    return gf_pow(a, 254)
