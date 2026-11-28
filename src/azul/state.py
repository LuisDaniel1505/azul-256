"""Operaciones de ronda sobre el estado de 16 bytes de AZUL-256.

El estado se representa como una lista de 16 bytes en orden column-major:
byte[r + 4c] corresponde a la fila r, columna c.
"""

from . import gf
from .sbox import SBOX, INV_SBOX

_MIX2 = 0x02
_MIX3 = 0x03
_INV9 = 0x09
_INV11 = 0x0B
_INV13 = 0x0D
_INV14 = 0x0E


def _to_matrix(state):
    return [[state[r + 4 * c] for c in range(4)] for r in range(4)]


def _from_matrix(matrix):
    return [matrix[r][c] for c in range(4) for r in range(4)]


def add_round_key(state, round_key):
    return [b ^ k for b, k in zip(state, round_key)]


def sub_bytes(state):
    return [SBOX[b] for b in state]


def inv_sub_bytes(state):
    return [INV_SBOX[b] for b in state]


def shift_rows(state):
    """Rota la fila r a la izquierda r posiciones."""
    m = _to_matrix(state)
    for r in range(4):
        m[r] = [m[r][(c + r) % 4] for c in range(4)]
    return _from_matrix(m)


def inv_shift_rows(state):
    """Rota la fila r a la derecha r posiciones."""
    m = _to_matrix(state)
    for r in range(4):
        m[r] = [m[r][(c - r) % 4] for c in range(4)]
    return _from_matrix(m)


def mix_columns(state):
    """Multiplica cada columna por la matriz MDS de coeficientes {2, 3, 1, 1}."""
    m = _to_matrix(state)
    for c in range(4):
        a0, a1, a2, a3 = m[0][c], m[1][c], m[2][c], m[3][c]
        m[0][c] = gf.mul(a0, _MIX2) ^ gf.mul(a1, _MIX3) ^ a2 ^ a3
        m[1][c] = a0 ^ gf.mul(a1, _MIX2) ^ gf.mul(a2, _MIX3) ^ a3
        m[2][c] = a0 ^ a1 ^ gf.mul(a2, _MIX2) ^ gf.mul(a3, _MIX3)
        m[3][c] = gf.mul(a0, _MIX3) ^ a1 ^ a2 ^ gf.mul(a3, _MIX2)
    return _from_matrix(m)


def inv_mix_columns(state):
    """Aplica la inversa de la matriz MDS (coeficientes {14, 11, 13, 9})."""
    m = _to_matrix(state)
    for c in range(4):
        a0, a1, a2, a3 = m[0][c], m[1][c], m[2][c], m[3][c]
        m[0][c] = gf.mul(a0, _INV14) ^ gf.mul(a1, _INV11) ^ gf.mul(a2, _INV13) ^ gf.mul(a3, _INV9)
        m[1][c] = gf.mul(a0, _INV9) ^ gf.mul(a1, _INV14) ^ gf.mul(a2, _INV11) ^ gf.mul(a3, _INV13)
        m[2][c] = gf.mul(a0, _INV13) ^ gf.mul(a1, _INV9) ^ gf.mul(a2, _INV14) ^ gf.mul(a3, _INV11)
        m[3][c] = gf.mul(a0, _INV11) ^ gf.mul(a1, _INV13) ^ gf.mul(a2, _INV9) ^ gf.mul(a3, _INV14)
    return _from_matrix(m)
