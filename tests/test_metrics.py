"""Pruebas de métricas de AZUL-256: avalancha, entropía, histograma y rendimiento."""

import os
import secrets
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from azul.cipher import encrypt_block  # noqa: E402
from azul.metrics import (  # noqa: E402
    avalanche_key,
    avalanche_plaintext,
    byte_histogram,
    chi_square,
    measure_performance,
    shannon_entropy,
)


class TestAvalanche(unittest.TestCase):
    def test_plaintext_avalanche(self):
        rate = avalanche_plaintext(trials=200)
        self.assertGreater(rate, 45.0)
        self.assertLess(rate, 55.0)

    def test_key_avalanche(self):
        rate = avalanche_key(trials=200)
        self.assertGreater(rate, 45.0)
        self.assertLess(rate, 55.0)


class TestEntropy(unittest.TestCase):
    def test_ciphertext_entropy(self):
        key = secrets.token_bytes(32)
        data = b"".join(encrypt_block(secrets.token_bytes(16), key) for _ in range(512))
        self.assertGreater(shannon_entropy(data), 7.9)


class TestHistogram(unittest.TestCase):
    def test_uniform_distribution(self):
        key = secrets.token_bytes(32)
        data = b"".join(encrypt_block(secrets.token_bytes(16), key) for _ in range(512))
        counts = byte_histogram(data)
        self.assertLess(chi_square(counts, len(data)), 400.0)


class TestPerformance(unittest.TestCase):
    def test_throughput(self):
        stats = measure_performance(blocks=1000)
        self.assertGreater(stats["encrypt_blocks_per_s"], 500.0)
        self.assertGreater(stats["decrypt_blocks_per_s"], 300.0)


if __name__ == "__main__":
    unittest.main()
