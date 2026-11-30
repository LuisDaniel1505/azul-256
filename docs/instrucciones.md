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

## Guía de uso en Visual Studio Code

Para probar el programa desde Visual Studio Code:

1. Abre la carpeta del proyecto: **File → Open Folder** y selecciona la raíz (donde está `main.py`).
2. Abre una terminal integrada: **Terminal → New Terminal**.
3. Ejecuta los comandos desde la raíz del proyecto, por ejemplo `python main.py init`.

### Experimentos sugeridos

- **Cifrar y descifrar**: crea un archivo dentro de `sandbox/` y usa `python main.py encrypt archivo.txt` y luego `python main.py decrypt archivo.txt.enc -o salida.txt`.
- **Verificar la integridad (HMAC)**: abre el archivo `.enc`, modifica un carácter y vuelve a descifrarlo; debe fallar con un error de MAC.
- **Probar el sandbox**: `python main.py encrypt ../archivo.txt` debe abortar con "error de sandbox".
- **Recuperar la clave**: borra `sandbox/master.key` y ejecuta `python main.py recover` con la passphrase de la demo.
- **Passphrase incorrecta**: `python main.py recover --passphrase "incorrecta" --force` debe fallar.

### Probar el núcleo criptográfico (interactivo)

Ejecuta `python` en la terminal y pega:

    import sys
    sys.path.insert(0, 'src')

    from azul.cipher import encrypt_block, decrypt_block
    from azul.keys import generate_key

    key = generate_key()
    bloque = b"hola mundo 12345"   # 16 bytes

    cifrado = encrypt_block(bloque, key)
    print("Cifrado:", cifrado.hex())
    print("Descifrado:", decrypt_block(cifrado, key))

    otro = b"hola mundo 12346"
    c2 = encrypt_block(otro, key)
    diffs = sum(bin(a ^ b).count("1") for a, b in zip(cifrado, c2))
    print("Bits cambiados al variar 1 bit:", diffs, "/ 128")

### Depurar paso a paso

1. Abre `src/azul/cipher.py` y coloca un punto de interrupción en la línea `state = list(block)`.
2. Crea un archivo `debug.py` en la raíz con:

    from azul.cipher import encrypt_block
    key = bytes(range(32))
    print(encrypt_block(b"hola mundo 12345", key).hex())

3. Presiona **F5** (Run and Debug) y elige "Python File".
4. Avanza con **F10** para ver cómo cambia `state` en cada ronda.
