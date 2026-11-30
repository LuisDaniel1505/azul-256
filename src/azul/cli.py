"""Interfaz de línea de comandos de AZUL-256.

Comandos: init, encrypt, decrypt, recover, test.
Todas las operaciones con archivos están restringidas al directorio sandbox/.
"""

import argparse
import getpass
import subprocess
import sys

from . import sandbox
from .escrow import create_escrow, recover_key
from .format import decrypt, encrypt
from .keys import generate_key

KEY_FILENAME = "master.key"
RECOVERY_FILENAME = "recovery.enc"
KEY_SIZE = 32


def _load_key():
    path = sandbox.sandbox_dir() / KEY_FILENAME
    if not path.is_file():
        raise ValueError("no existe la clave maestra; ejecuta primero 'init'")
    data = path.read_bytes()
    if len(data) != KEY_SIZE:
        raise ValueError("clave maestra inválida")
    return data


def _cmd_init(args):
    root = sandbox.project_root()
    sb = sandbox.sandbox_dir()
    sb.mkdir(parents=True, exist_ok=True)

    key_path = sb / KEY_FILENAME
    if key_path.exists() and not args.force:
        raise ValueError("ya existe una clave maestra; usa --force para sobrescribir")

    key = generate_key()
    key_path.write_bytes(key)

    passphrase = args.passphrase
    if passphrase is None:
        passphrase = getpass.getpass("Passphrase de recuperación: ")

    escrow_dir = root / "escrow"
    escrow_dir.mkdir(parents=True, exist_ok=True)
    (escrow_dir / RECOVERY_FILENAME).write_bytes(create_escrow(key, passphrase))

    print(f"clave maestra: {key_path}")
    print(f"escrow: {escrow_dir / RECOVERY_FILENAME}")
    return 0


def _cmd_encrypt(args):
    src = sandbox.resolve(args.input)
    if not src.is_file():
        raise ValueError(f"no existe: {args.input}")
    key = _load_key()
    dst = sandbox.resolve(args.output) if args.output else src.with_suffix(src.suffix + ".enc")
    dst.write_bytes(encrypt(src.read_bytes(), key))
    print(f"cifrado: {src.name} -> {dst.name}")
    return 0


def _cmd_decrypt(args):
    src = sandbox.resolve(args.input)
    if not src.is_file():
        raise ValueError(f"no existe: {args.input}")
    key = _load_key()
    dst = sandbox.resolve(args.output) if args.output else src.with_suffix("")
    plaintext = decrypt(src.read_bytes(), key)
    dst.write_bytes(plaintext)
    print(f"descifrado: {src.name} -> {dst.name}")
    return 0


def _cmd_recover(args):
    escrow_path = sandbox.project_root() / "escrow" / RECOVERY_FILENAME
    if not escrow_path.is_file():
        raise ValueError("no existe el escrow; ejecuta primero 'init'")

    key_path = sandbox.sandbox_dir() / KEY_FILENAME
    if key_path.exists() and not args.force:
        raise ValueError("ya existe una clave maestra; usa --force para sobrescribir")

    passphrase = args.passphrase
    if passphrase is None:
        passphrase = getpass.getpass("Passphrase de recuperación: ")

    try:
        key = recover_key(escrow_path.read_bytes(), passphrase)
    except ValueError:
        raise ValueError("no se pudo recuperar la clave (passphrase incorrecta o escrow inválido)")

    sandbox.sandbox_dir().mkdir(parents=True, exist_ok=True)
    key_path.write_bytes(key)
    print(f"clave maestra recuperada en {key_path}")
    return 0


def _cmd_test(args):
    return subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=sandbox.project_root(),
    ).returncode


def _build_parser():
    parser = argparse.ArgumentParser(
        prog="azul", description="AZUL-256: cifrado SPN de bloque 128 bits y clave 256 bits"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="genera la clave maestra y el escrow")
    p_init.add_argument("--force", action="store_true", help="sobrescribe la clave existente")
    p_init.add_argument("--passphrase", help="passphrase de recuperación (uso no interactivo)")
    p_init.set_defaults(func=_cmd_init)

    p_enc = sub.add_parser("encrypt", help="cifra un archivo dentro de sandbox/")
    p_enc.add_argument("input", help="archivo dentro de sandbox/")
    p_enc.add_argument("-o", "--output", help="archivo de salida dentro de sandbox/")
    p_enc.set_defaults(func=_cmd_encrypt)

    p_dec = sub.add_parser("decrypt", help="descifra un archivo dentro de sandbox/")
    p_dec.add_argument("input", help="archivo dentro de sandbox/")
    p_dec.add_argument("-o", "--output", help="archivo de salida dentro de sandbox/")
    p_dec.set_defaults(func=_cmd_decrypt)

    p_rec = sub.add_parser("recover", help="recupera la clave maestra desde el escrow")
    p_rec.add_argument("--force", action="store_true", help="sobrescribe la clave existente")
    p_rec.add_argument("--passphrase", help="passphrase de recuperación (uso no interactivo)")
    p_rec.set_defaults(func=_cmd_recover)

    p_test = sub.add_parser("test", help="ejecuta la suite de pruebas")
    p_test.set_defaults(func=_cmd_test)

    return parser


def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except sandbox.SandboxError as exc:
        print(f"error de sandbox: {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
