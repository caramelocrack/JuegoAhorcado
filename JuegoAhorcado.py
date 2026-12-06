import random  # Importa funciones para generar resultados aleatorios.
from pathlib import Path  # Importa una clase para trabajar con rutas de archivos.

# Función para cargar palabras desde un archivo de texto.
def cargarDiccionario(rutaArchivo: str) -> list[str]:
    # Convierte la ruta recibida en un objeto de tipo Path.
    archivo = Path(rutaArchivo)

    # Comprueba que el archivo del diccionario exista.
    if not archivo.exists():
        raise FileNotFoundError(f"No se encontró el archivo '{rutaArchivo}'.")

    # Crea una lista para almacenar las palabras válidas del diccionario.
    palabras: list[str] = []

    # Abre el archivo en modo lectura usando la codificación UTF-8.
    with archivo.open("r", encoding="utf-8") as f:
        # Lee el archivo una línea a la vez y procesa cada palabra.
        for linea in f:
            palabra = linea.strip().upper()

            # Ignora palabras vacías y líneas que contienen únicamente números.
            if palabra and not palabra.isdigit():
                palabras.append(palabra)

    # Comprueba que se haya cargado al menos una palabra válida.
    if not palabras:
        raise ValueError(f"El archivo '{rutaArchivo}' no contiene palabras válidas.")

    # Devuelve todas las palabras válidas cargadas desde el archivo.
    return palabras

# Función principal que ejecuta el juego del ahorcado.
def main() -> None:
    # Construye la ruta del diccionario dentro de la carpeta del programa.
    rutaDiccionario = Path(__file__).resolve().parent / "diccionario.txt"

    # Intenta cargar las palabras y muestra un error si no es posible.
    try:
        palabras = cargarDiccionario(str(rutaDiccionario))
    except (FileNotFoundError, ValueError) as e:
        print(f"Error al cargar el diccionario: {e}")
        return

    # Selecciona una palabra secreta y configura el estado inicial del juego.
    secreta = random.choice(palabras)
    vidas = 6
    oculta = ["_"] * len(secreta)
    letrasProbadas: set[str] = set()

    # Repite el turno mientras queden vidas y falten letras por descubrir.
    while vidas > 0 and "".join(oculta) != secreta:
        # Muestra el progreso de la palabra y las vidas disponibles.
        print(f"\nPalabra= {' '.join(oculta)} | Vidas restantes= {vidas}")

        # Muestra las letras probadas si el jugador ya ingresó alguna.
        if letrasProbadas:
            print("Letras Usadas= ", ", ".join(sorted(letrasProbadas)))

        # Solicita una letra y elimina espacios adicionales antes de procesarla.
        entrada = input("Ingresa una letra= ").strip().upper()

        # Comprueba que la entrada sea exactamente una letra.
        if len(entrada) != 1 or not entrada.isalpha():
            print("Por favor, ingresa solo una letra.")
            continue

        # Comprueba que la letra no haya sido usada anteriormente.
        if entrada in letrasProbadas:
            print(f"Ya probaste la letra '{entrada}'. Intenta con otra.")
            continue

        # Registra la letra y establece que todavía no se ha confirmado un acierto.
        letrasProbadas.add(entrada)
        acierto = False

        # Busca la letra ingresada en todas las posiciones de la palabra secreta.
        for i, caracter in enumerate(secreta):
            if caracter == entrada:
                oculta[i] = entrada
                acierto = True

        # Informa si la letra apareció o resta una vida si fue incorrecta.
        if acierto:
            print("¡Muy Bien!")
        else:
            vidas -= 1
            print(f"¡La letra '{entrada}' es incorrecta!")

    # Determina si el jugador ganó o perdió al finalizar el ciclo.
    if "".join(oculta) == secreta:
        print(f"¡Has ganado :D! La palabra era {secreta}")
    else:
        print(f"¡Has perdido :c! La palabra era {secreta}")

# Ejecuta el juego solo cuando este archivo se inicia directamente.
if __name__ == "__main__":
    # Permite que el usuario decida si desea comenzar otra partida.
    jugarNuevamente = "S"

    # Repite el juego mientras la respuesta sea S o SI.
    while jugarNuevamente.upper() in ("S", "SI"):
        main()

        # Solicita al usuario si quiere jugar otra vez.
        jugarNuevamente = input("\n¿Jugar nuevamente? (S/N): ").strip().upper()

    # Termina el programa y muestra un mensaje de despedida.
    print("¡Gracias por jugar!")