"""Cifrado y descifrado de un bloque de AZUL-256."""

from .keyschedule import key_schedule
from .state import (
    add_round_key,
    inv_mix_columns,
    inv_shift_rows,
    inv_sub_bytes,
    mix_columns,
    shift_rows,
    sub_bytes,
)

NR = 16
BLOCK_SIZE = 16


def encrypt_block(block, key):
    """Cifra un bloque de 16 bytes con una clave de 32 bytes."""
    if len(block) != BLOCK_SIZE:
        raise ValueError("el bloque debe tener 128 bits (16 bytes)")

    rk = key_schedule(key)
    state = list(block)
    state = add_round_key(state, rk[0])
    for rnd in range(1, NR):
        state = sub_bytes(state)
        state = shift_rows(state)
        state = mix_columns(state)
        state = add_round_key(state, rk[rnd])
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, rk[NR])
    return bytes(state)


def decrypt_block(block, key):
    """Descifra un bloque de 16 bytes con una clave de 32 bytes."""
    if len(block) != BLOCK_SIZE:
        raise ValueError("el bloque debe tener 128 bits (16 bytes)")

    rk = key_schedule(key)
    state = list(block)
    state = add_round_key(state, rk[NR])
    for rnd in range(NR - 1, 0, -1):
        state = inv_shift_rows(state)
        state = inv_sub_bytes(state)
        state = add_round_key(state, rk[rnd])
        state = inv_mix_columns(state)
    state = inv_shift_rows(state)
    state = inv_sub_bytes(state)
    state = add_round_key(state, rk[0])
    return bytes(state)
