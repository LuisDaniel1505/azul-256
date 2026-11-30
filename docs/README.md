# Documentación — AZUL-256

Este directorio contiene la documentación del proyecto AZUL-256, un cifrado simétrico por bloques de tipo SPN (red de sustitución-permutación) con bloque de 128 bits y clave de 256 bits.

## Contenido

- `README.md` — este documento (índice de la documentación).
- `instrucciones.md` — instrucciones de instalación, uso y recuperación de la clave.

## Resumen del proyecto

AZUL-256 cifra y descifra archivos de texto dentro de un directorio sandbox. Incluye:

- Cifrado por bloques SPN de 16 rondas.
- Modo CBC con relleno PKCS#7.
- Autenticación HMAC-SHA256 (encrypt-then-MAC).
- Escrow de clave protegido con passphrase (PBKDF2).

El código fuente está en `src/azul/`, las pruebas en `tests/` y los datos de prueba en `lab_files/`.
