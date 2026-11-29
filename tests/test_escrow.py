"""Pruebas del escrow de clave de AZUL-256."""

import os
import secrets
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from azul.escrow import create_escrow, recover_key  # noqa: E402


class TestEscrow(unittest.TestCase):
    def test_round_trip(self):
        master = secrets.token_bytes(32)
        escrow = create_escrow(master, "passphrase-de-prueba")
        self.assertEqual(recover_key(escrow, "passphrase-de-prueba"), master)

    def test_wrong_passphrase(self):
        master = secrets.token_bytes(32)
        escrow = create_escrow(master, "correcta")
        with self.assertRaises(ValueError):
            recover_key(escrow, "incorrecta")


if __name__ == "__main__":
    unittest.main()
