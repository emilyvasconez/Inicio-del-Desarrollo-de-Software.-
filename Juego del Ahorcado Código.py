"""
Juego del Ahorcado - Lógica de programación
Autora: Emily Vásconez  |  Universidad Internacional del Ecuador (UIDE)

Arquitectura en capas (según el diseño entregado):
    1. Capa de DATOS         -> banco de palabras y estado de la partida
    2. Capa de LÓGICA        -> validador de letras, gestor de estado y controlador
    3. Capa de PRESENTACIÓN  -> interfaz de consola (entrada y salida de datos)

Requisitos funcionales cubiertos (RF1 a RF8) y casos de uso (CU1 a CU9).
"""

import os
import random
import unicodedata

# =====================================================================
# CONFIGURACIÓN GENERAL
# =====================================================================
MAX_ERRORES = 6                       # intentos permitidos (RF7)
ARCHIVO_PALABRAS = "palabras.txt"     # banco de palabras externo (extensibilidad)
PALABRAS_RESPALDO = ["python", "programa", "variable", "bucle", "teclado"]

# Dibujos del ahorcado: uno por cada cantidad de errores (0 a 6) (RF6)
DIBUJOS = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========""",
]


# =====================================================================
# CAPA DE DATOS
# =====================================================================
def cargar_banco_palabras():
    """Lee las palabras del archivo de texto (una por línea).
    Si el archivo no existe o está vacío, usa una lista de respaldo."""
    palabras = []
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_PALABRAS)

    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8") as archivo:
            # BUCLE: recorre cada línea del archivo
            for linea in archivo:
                palabra = linea.strip().lower()
                if palabra.isalpha():          # solo se aceptan palabras con letras
                    palabras.append(palabra)

    if not palabras:                           # CONDICIONAL: archivo ausente o vacío
        palabras = PALABRAS_RESPALDO
    return palabras


def crear_estado(palabra_secreta):
    """Crea el estado de una partida nueva (CU1): cero errores y sin letras usadas."""
    return {
        "palabra": palabra_secreta,
        "letras_usadas": [],
        "errores": 0,
    }


# =====================================================================
# CAPA DE LÓGICA
# =====================================================================
def seleccionar_palabra(banco):
    """CU2 / RF2: elige al azar una palabra del banco."""
    return random.choice(banco)


def normalizar_letra(texto):
    """Convierte la entrada a minúscula y le quita la tilde (á -> a),
    pero conserva la ñ."""
    texto = texto.strip().lower()
    resultado = ""
    for caracter in unicodedata.normalize("NFD", texto):
        if unicodedata.category(caracter) != "Mn" or caracter == "\u0303":
            resultado += caracter
    resultado = unicodedata.normalize("NFC", resultado)
    return resultado


def validar_letra(entrada, letras_usadas):
    """CU4 / RF4: valida la entrada del jugador.
    Devuelve una tupla (es_valida, mensaje, letra)."""
    letra = normalizar_letra(entrada)

    if len(letra) != 1:                        # debe escribir exactamente un carácter
        return False, "Escribe solo UNA letra.", letra
    if not letra.isalpha():                    # debe ser una letra, no número ni símbolo
        return False, "Eso no es una letra. Intenta de nuevo.", letra
    if letra in letras_usadas:                 # no puede repetirse
        return False, f"Ya usaste la letra '{letra}'. Prueba con otra.", letra
    return True, "", letra


def procesar_letra(estado, letra):
    """CU3 / RF3: aplica la letra al juego.
    Devuelve True si fue acierto y False si fue error."""
    estado["letras_usadas"].append(letra)

    if letra in estado["palabra"]:             # CONDICIONAL: acierto
        return True
    estado["errores"] += 1                     # error: se suma un intento fallido
    return False


def palabra_parcial(estado):
    """RF5: arma la palabra con letras acertadas y guiones bajos."""
    resultado = []
    # BUCLE: revisa cada letra de la palabra secreta
    for letra in estado["palabra"]:
        if letra in estado["letras_usadas"]:
            resultado.append(letra)
        else:
            resultado.append("_")
    return " ".join(resultado)


def hay_victoria(estado):
    """CU7: el jugador gana si todas las letras de la palabra ya fueron usadas."""
    for letra in estado["palabra"]:
        if letra not in estado["letras_usadas"]:
            return False
    return True


def hay_derrota(estado):
    """CU7: el jugador pierde si agota los intentos."""
    return estado["errores"] >= MAX_ERRORES


# =====================================================================
# CAPA DE PRESENTACIÓN
# =====================================================================
def mostrar_bienvenida():
    print("=" * 44)
    print("          JUEGO DEL AHORCADO")
    print("=" * 44)
    print(f"Adivina la palabra secreta letra por letra.")
    print(f"Tienes {MAX_ERRORES} errores permitidos.\n")


def mostrar_estado(estado):
    """CU6 / RF5 y RF6: muestra el dibujo, la palabra parcial y las letras usadas."""
    print(DIBUJOS[estado["errores"]])
    print(f"\nPalabra: {palabra_parcial(estado)}")
    usadas = ", ".join(sorted(estado["letras_usadas"])) or "ninguna"
    print(f"Letras usadas: {usadas}")
    print(f"Errores: {estado['errores']}/{MAX_ERRORES}\n")


def mostrar_resultado(estado):
    """CU7 / RF7: informa si el jugador ganó o perdió."""
    print(DIBUJOS[estado["errores"]])
    if hay_victoria(estado):
        print(f"\n¡FELICITACIONES! Adivinaste la palabra: {estado['palabra'].upper()}")
    else:
        print(f"\nPerdiste. La palabra secreta era: {estado['palabra'].upper()}")


def preguntar_si_no(pregunta):
    """Pregunta de sí/no; repite hasta recibir una respuesta válida (BUCLE)."""
    while True:
        respuesta = input(pregunta).strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Responde con 's' (sí) o 'n' (no).")


# =====================================================================
# CONTROLADOR DEL JUEGO
# =====================================================================
def jugar_partida(banco):
    """Controla una partida completa: inicia (CU1), repite turnos (CU3) hasta
    que haya victoria o derrota (CU7) y muestra el resultado."""
    estado = crear_estado(seleccionar_palabra(banco))     # RF1 y RF2

    # BUCLE PRINCIPAL: cada vuelta es un turno del diagrama de flujo
    while not hay_victoria(estado) and not hay_derrota(estado):
        mostrar_estado(estado)

        # BUCLE DE VALIDACIÓN: repite hasta que la letra sea válida (CU5)
        while True:
            entrada = input("Ingresa una letra: ")
            es_valida, mensaje, letra = validar_letra(entrada, estado["letras_usadas"])
            if es_valida:
                break
            print(f"  -> {mensaje}")                      # no descuenta intentos

        if procesar_letra(estado, letra):
            print(f"\n¡Bien! La letra '{letra}' está en la palabra.")
        else:
            print(f"\nLa letra '{letra}' NO está en la palabra.")

    mostrar_resultado(estado)


def main():
    """Función principal: bucle de partidas con opción de reiniciar o salir (RF8)."""
    banco = cargar_banco_palabras()
    mostrar_bienvenida()

    seguir = True
    while seguir:
        jugar_partida(banco)
        seguir = preguntar_si_no("\n¿Quieres jugar otra vez? (s/n): ")  # CU8 / CU9
        print()

    print("Gracias por jugar. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
