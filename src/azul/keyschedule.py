"""Expansión de clave de AZUL-256.

Deriva 17 subclaves de 16 bytes a partir de la clave maestra de 32 bytes,
con una estructura tipo Rijndael de Nk = 8 palabras.
"""

from . import gf
from .sbox import sub_byte

NR = 16
NK = 8  # palabras de 32 bits en la clave maestra
TOTAL_WORDS = 4 * (NR + 1)  # 68


def _rot_word(word):
    return word[1:] + word[:1]


def _sub_word(word):
    return [sub_byte(b) for b in word]


def _xor_words(a, b):
    return [x ^ y for x, y in zip(a, b)]


def _rcon(j):
    return [gf.gf_pow(0x02, j - 1), 0, 0, 0]


def key_schedule(key):
    """Expande la clave de 32 bytes en una lista de 17 subclaves de 16 bytes."""
    if len(key) != 32:
        raise ValueError("la clave maestra debe tener 256 bits (32 bytes)")

    words = [[key[4 * i + b] for b in range(4)] for i in range(NK)]
    for i in range(NK, TOTAL_WORDS):
        temp = words[i - 1]
        if i % NK == 0:
            temp = _xor_words(_sub_word(_rot_word(temp)), _rcon(i // NK))
        elif i % NK == 4:
            temp = _sub_word(temp)
        words.append(_xor_words(words[i - NK], temp))

    round_keys = []
    for i in range(0, TOTAL_WORDS, 4):
        rk = []
        for word in words[i:i + 4]:
            rk.extend(word)
        round_keys.append(rk)
    return round_keys
