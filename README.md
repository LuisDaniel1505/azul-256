# AZUL-256

Cifrado simétrico por bloques de tipo SPN (red de sustitución-permutación): bloque de 128 bits, clave de 256 bits y 16 rondas. Incluye modo CBC con relleno PKCS#7, autenticación HMAC-SHA256 (encrypt-then-MAC) y un mecanismo de escrow de clave.

## Integrantes

- LuisDaniel1505
- DiegoCareaga946
- Axdiael

## Requisitos

- Python 3.9 o superior (probado en 3.11)
- Sin dependencias externas: solo biblioteca estándar

## Estructura

    src/azul/      implementación (SPN, CBC, HMAC, escrow, CLI)
    tests/         pruebas automatizadas
    lab_files/     archivos de texto de prueba
    sandbox/       directorio de trabajo de la aplicación
    escrow/        archivo de recuperación de la clave
    main.py        punto de entrada de la CLI

## Uso

Todas las operaciones con archivos ocurren dentro de `sandbox/`. Si una ruta intenta salir de ese directorio, el programa aborta con un error.

Inicializar (crea la clave maestra y el escrow):

    python main.py init

El comando pide una passphrase de recuperación y genera:

    sandbox/master.key     clave maestra (no se debe versionar)
    escrow/recovery.enc    clave maestra cifrada con la passphrase

Cifrar un archivo:

    python main.py encrypt mensaje.txt

Descifrar:

    python main.py decrypt mensaje.txt.enc -o mensaje.dec.txt

Recuperar la clave maestra desde el escrow:

    python main.py recover

Ejecutar las pruebas:

    python main.py test

o directamente:

    python -m unittest discover -s tests

## Escrow

La passphrase de recuperación se deriva con PBKDF2-HMAC-SHA256 (200 000 iteraciones). Con la clave derivada se cifra la clave maestra usando el propio AZUL-256 en CBC + HMAC, y el resultado se guarda en `escrow/recovery.enc`.

La recuperación se hace con `python main.py recover`, que pide la passphrase y escribe la clave en `sandbox/master.key`. Está cubierta por la prueba `tests/test_escrow.py`.

Passphrase usada en la demo: `El mejor equipo de mexico es cruz azul`

## Seguridad

- Confidencialidad: SPN de 16 rondas en modo CBC.
- Integridad y autenticación: HMAC-SHA256 en encrypt-then-MAC.
- La clave maestra no debe versionarse; `recovery.enc` puede publicarse porque está cifrado con la passphrase.
