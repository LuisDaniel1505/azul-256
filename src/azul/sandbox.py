"""Enforcement de sandbox para AZUL-256.

Todas las rutas de archivo deben quedar dentro de sandbox/; cualquier intento
de salir de ese directorio aborta la operación.
"""

from pathlib import Path


class SandboxError(Exception):
    """Operación rechazada por intentar acceder fuera del sandbox."""


def project_root():
    """Directorio raíz del proyecto (contiene src/, sandbox/, escrow/)."""
    return Path(__file__).resolve().parents[2]


def sandbox_dir():
    """Directorio sandbox/ donde opera la aplicación."""
    return project_root() / "sandbox"


def resolve(path):
    """Resuelve `path` y verifica que quede dentro de sandbox/.

    Las rutas relativas se interpretan respecto a sandbox/. Si la ruta
    resultante queda fuera, lanza SandboxError.
    """
    root = sandbox_dir().resolve()
    target = Path(path)
    if not target.is_absolute():
        target = root / target
    target = target.resolve()
    if not target.is_relative_to(root):
        raise SandboxError(f"la ruta queda fuera del sandbox: {path}")
    return target
