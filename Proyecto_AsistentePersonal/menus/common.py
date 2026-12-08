from funciones import entrada


def pedir_opcion(titulo, opciones):
    """Muestra un submenú y devuelve la opción elegida (0 = volver)."""
    print(f"\n{titulo}")
    for i, texto in enumerate(opciones, 1):
        print(f"{i}. {texto}")
    print("0. Volver")
    return entrada.leer_numero("Opción: ", int, 0, len(opciones))
