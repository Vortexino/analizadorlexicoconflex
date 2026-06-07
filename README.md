# Analizador Léxico - MiniLang

Este proyecto es un analizador léxico desarrollado con FLEX y una interfaz gráfica en Python (Tkinter).

## Lenguaje de Pruebas Soportado
El analizador reconoce los siguientes componentes léxicos:
* **Palabras Reservadas:** `int`, `if`, `else`
* **Identificadores:** Cadenas que inician con letras seguidas de letras, números o guiones bajos.
* **Números:** Secuencias de dígitos (enteros).
* **Operadores:** `+`, `-`, `=`
* **Símbolos:** `{`, `}`, `(`, `)`, `;`

## Cómo ejecutar
1. Ejecutar el archivo `app.py` (requiere Python).
2. Escribir el código fuente en la caja superior.
3. El programa se comunicará automáticamente con `lexer.exe` para mostrar los tokens.