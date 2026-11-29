"""Modo de operación CBC para AZUL-256."""

from .cipher import BLOCK_SIZE, decrypt_block, encrypt_block


def cbc_encrypt(plaintext, key, iv):
    """Cifra en modo CBC; `plaintext` debe ser múltiplo del tamaño de bloque."""
    if len(iv) != BLOCK_SIZE:
        raise ValueError("el IV debe tener 16 bytes")
    if len(plaintext) % BLOCK_SIZE != 0:
        raise ValueError("el texto debe ser múltiplo del bloque")

    previous = iv
    output = bytearray()
    for i in range(0, len(plaintext), BLOCK_SIZE):
        block = plaintext[i:i + BLOCK_SIZE]
        xored = bytes(b ^ p for b, p in zip(block, previous))
        encrypted = encrypt_block(xored, key)
        output.extend(encrypted)
        previous = encrypted
    return bytes(output)


def cbc_decrypt(ciphertext, key, iv):
    """Descifra en modo CBC; `ciphertext` debe ser múltiplo del tamaño de bloque."""
    if len(iv) != BLOCK_SIZE:
        raise ValueError("el IV debe tener 16 bytes")
    if len(ciphertext) % BLOCK_SIZE != 0:
        raise ValueError("el texto cifrado debe ser múltiplo del bloque")

    previous = iv
    output = bytearray()
    for i in range(0, len(ciphertext), BLOCK_SIZE):
        block = ciphertext[i:i + BLOCK_SIZE]
        decrypted = decrypt_block(block, key)
        output.extend(bytes(d ^ p for d, p in zip(decrypted, previous)))
        previous = block
    return bytes(output)
