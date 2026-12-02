"""
Juego del Ahorcado - Consola
Autora: Emily Vásconez | UIDE | Lógica de programación

Arquitectura en capas (según el diseño del documento):
  - Datos:        BANCO_PALABRAS, MAX_ERRORES, DIBUJOS
  - Lógica:       elegir_palabra, validar_letra, procesar_letra, verificar_resultado
  - Presentación: mostrar_estado, pedir_letra, main
"""

import random

# ===================== CAPA DE DATOS =====================
BANCO_PALABRAS = ["python", "programa", "variable", "ciclo", "funcion",
                  "teclado", "algoritmo", "repositorio", "condicion", "pantalla"]
MAX_ERRORES = 6

# Un dibujo por cada número de errores (0 a 6)
DIBUJOS = [
    "\n  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


# ===================== CAPA DE LÓGICA =====================
def elegir_palabra():
    """RF2: elige al azar una palabra secreta del banco."""
    return random.choice(BANCO_PALABRAS)


def validar_letra(entrada, letras_usadas):
    """RF4: devuelve (es_valida, mensaje). No descuenta intentos si falla."""
    entrada = entrada.strip().lower()
    if len(entrada) != 1:
        return False, "Escribe solo UNA letra."
    elif not entrada.isalpha():
        return False, "Eso no es una letra. Intenta de nuevo."
    elif entrada in letras_usadas:
        return False, "Ya usaste esa letra. Prueba con otra."
    return True, ""


def procesar_letra(letra, palabra, letras_usadas, errores):
    """RF3/RF6: registra la letra y devuelve el nuevo número de errores."""
    letras_usadas.append(letra)
    if letra in palabra:
        print(f"¡Bien! La letra '{letra}' está en la palabra.")
    else:
        errores += 1
        print(f"La letra '{letra}' NO está en la palabra.")
    return errores


def palabra_completa(palabra, letras_usadas):
    """Revisa con un bucle si todas las letras de la palabra ya fueron halladas."""
    for letra in palabra:
        if letra not in letras_usadas:
            return False
    return True


def verificar_resultado(palabra, letras_usadas, errores):
    """RF7: devuelve 'victoria', 'derrota' o 'continua'."""
    if palabra_completa(palabra, letras_usadas):
        return "victoria"
    elif errores >= MAX_ERRORES:
        return "derrota"
    return "continua"


# ===================== CAPA DE PRESENTACIÓN =====================
def mostrar_estado(palabra, letras_usadas, errores):
    """RF5/RF6: muestra el dibujo, la palabra parcial y las letras usadas."""
    print(DIBUJOS[errores])
    progreso = ""
    for letra in palabra:                      # bucle: arma la palabra parcial
        progreso += letra + " " if letra in letras_usadas else "_ "
    print(f"\nPalabra: {progreso}")
    print(f"Letras usadas: {', '.join(sorted(letras_usadas)) or 'ninguna'}")
    print(f"Errores: {errores}/{MAX_ERRORES}")


def pedir_letra(letras_usadas):
    """RF3: repite la petición hasta que la letra sea válida."""
    while True:
        entrada = input("\nIngresa una letra: ")
        es_valida, mensaje = validar_letra(entrada, letras_usadas)
        if es_valida:
            return entrada.strip().lower()
        print(mensaje)                         # CU5: mensaje sin descontar intentos


def jugar_partida():
    """RF1: controla una partida completa (controlador del juego)."""
    palabra = elegir_palabra()
    letras_usadas = []
    errores = 0
    resultado = "continua"

    print("\n=== NUEVA PARTIDA ===")
    while resultado == "continua":             # bucle principal: un turno por vuelta
        mostrar_estado(palabra, letras_usadas, errores)
        letra = pedir_letra(letras_usadas)
        errores = procesar_letra(letra, palabra, letras_usadas, errores)
        resultado = verificar_resultado(palabra, letras_usadas, errores)

    mostrar_estado(palabra, letras_usadas, errores)
    if resultado == "victoria":
        print(f"\n¡FELICITACIONES! Adivinaste la palabra: {palabra.upper()}")
    else:
        print(f"\nPerdiste. La palabra era: {palabra.upper()}")


def main():
    """RF8: menú para jugar, reiniciar o salir."""
    print("***** JUEGO DEL AHORCADO *****")
    seguir = True
    while seguir:
        jugar_partida()
        opcion = ""
        while opcion not in ("si", "no"):        # valida la respuesta del menú
            opcion = input("\n¿Jugar otra vez? (si/no): ").strip().lower()
        if opcion == "no":
            seguir = False
    print("¡Gracias por jugar! Hasta pronto.")


if __name__ == "__main__":
    main()

