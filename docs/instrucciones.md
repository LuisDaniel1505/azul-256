# Instrucciones — AZUL-256

## Requisitos

- Python 3.9 o superior (probado en 3.11).
- Sin dependencias externas: solo se usa la biblioteca estándar.

## Estructura

- `src/azul/` — implementación del algoritmo.
- `tests/` — pruebas automatizadas.
- `lab_files/` — archivos de texto de prueba.
- `sandbox/` — directorio de trabajo (la aplicación solo opera aquí).
- `escrow/` — archivo de recuperación de la clave.
- `main.py` — punto de entrada de la interfaz de línea de comandos.

## Inicialización

El primer paso es generar la clave maestra y el escrow:

    python main.py init

El comando pide una passphrase de recuperación y genera dos archivos:

- `sandbox/master.key` — clave maestra de 256 bits (no debe versionarse).
- `escrow/recovery.enc` — la clave maestra cifrada con la passphrase.

## Cifrar un archivo

El archivo debe estar dentro de `sandbox/`:

    python main.py encrypt mensaje.txt

Genera `sandbox/mensaje.txt.enc`.

## Descifrar un archivo

    python main.py decrypt mensaje.txt.enc -o mensaje.dec.txt

## Ejecutar las pruebas

    python main.py test

o directamente:

    python -m unittest discover -s tests

## Sandbox

La aplicación solo opera dentro de `sandbox/`. Si una ruta intenta salir de ese directorio, el programa aborta con un error y un código de salida distinto de cero.

## Escrow (recuperación de la clave)

El escrow cifra la clave maestra con una passphrase de recuperación derivada con PBKDF2-HMAC-SHA256 (200 000 iteraciones). Para recuperar la clave maestra a partir de `escrow/recovery.enc`:

    python main.py recover

El comando pide la passphrase de recuperación y escribe la clave en `sandbox/master.key`. Si ya existe una clave, se usa `--force` para sobrescribirla.

Passphrase usada en la demo: `El mejor equipo de mexico es cruz azul`

## Comandos disponibles

- `init` — genera la clave maestra y el escrow.
- `encrypt` — cifra un archivo dentro de `sandbox/`.
- `decrypt` — descifra un archivo dentro de `sandbox/`.
- `recover` — recupera la clave maestra desde el escrow.
- `test` — ejecuta la suite de pruebas.
