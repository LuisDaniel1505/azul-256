"""Pruebas de modo de operación, integridad y formato de AZUL-256."""

import os
import secrets
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from azul.format import HEADER_SIZE, decrypt, encrypt  # noqa: E402


class TestRoundTrip(unittest.TestCase):
    def test_various_sizes(self):
        key = secrets.token_bytes(32)
        for size in (0, 1, 15, 16, 17, 31, 64, 1000):
            plaintext = secrets.token_bytes(size)
            self.assertEqual(decrypt(encrypt(plaintext, key), key), plaintext)


class TestIntegrity(unittest.TestCase):
    def test_tamper_detection(self):
        key = secrets.token_bytes(32)
        payload = bytearray(encrypt(b"mensaje secreto", key))
        payload[HEADER_SIZE] ^= 0x01
        with self.assertRaises(ValueError):
            decrypt(bytes(payload), key)

    def test_wrong_key(self):
        key = secrets.token_bytes(32)
        other = secrets.token_bytes(32)
        payload = encrypt(b"mensaje secreto", key)
        with self.assertRaises(ValueError):
            decrypt(payload, other)


class TestValidation(unittest.TestCase):
    def test_invalid_magic(self):
        key = secrets.token_bytes(32)
        payload = encrypt(b"hola", key)
        payload = b"XXXX" + payload[4:]
        with self.assertRaises(ValueError):
            decrypt(payload, key)


if __name__ == "__main__":
    unittest.main()
