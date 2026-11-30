"""Pruebas del enforcement de sandbox de AZUL-256."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from azul import sandbox  # noqa: E402


class TestSandbox(unittest.TestCase):
    def test_path_inside(self):
        root = sandbox.sandbox_dir().resolve()
        self.assertEqual(sandbox.resolve("archivo.txt"), root / "archivo.txt")

    def test_nested_inside(self):
        root = sandbox.sandbox_dir().resolve()
        self.assertEqual(sandbox.resolve("sub/carpeta/archivo.txt"), root / "sub" / "carpeta" / "archivo.txt")

    def test_parent_escape(self):
        with self.assertRaises(sandbox.SandboxError):
            sandbox.resolve("../fuera.txt")

    def test_absolute_outside(self):
        with self.assertRaises(sandbox.SandboxError):
            sandbox.resolve("C:/Windows/system32/notepad.exe")


if __name__ == "__main__":
    unittest.main()
