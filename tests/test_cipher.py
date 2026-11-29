"""Pruebas del núcleo de AZUL-256: vectores conocidos y round-trip."""

import os
import secrets
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from azul.cipher import decrypt_block, encrypt_block  # noqa: E402


class TestKnownAnswer(unittest.TestCase):
    def test_kat_encrypt(self):
        key = bytes(range(32))
        block = bytes(range(16))
        expected = bytes.fromhex("0263cc8e01a2d8767a267530845add5c")
        self.assertEqual(encrypt_block(block, key), expected)

    def test_kat_decrypt(self):
        key = bytes(range(32))
        block = bytes(range(16))
        ciphertext = encrypt_block(block, key)
        self.assertEqual(decrypt_block(ciphertext, key), block)


class TestRoundTrip(unittest.TestCase):
    def test_random_round_trip(self):
        for _ in range(500):
            key = secrets.token_bytes(32)
            block = secrets.token_bytes(16)
            self.assertEqual(decrypt_block(encrypt_block(block, key), key), block)


class TestValidation(unittest.TestCase):
    def test_invalid_block_size(self):
        key = secrets.token_bytes(32)
        with self.assertRaises(ValueError):
            encrypt_block(b"corto", key)

    def test_invalid_key_size(self):
        with self.assertRaises(ValueError):
            encrypt_block(bytes(16), b"clave-corta")


if __name__ == "__main__":
    unittest.main()
