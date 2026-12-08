"""Funciones de entrada y presentación del menú principal."""


def leer_numero(mensaje, tipo=float, minimo=None, maximo=None):
    """Pide un número (int o float) y repite hasta que sea válido y esté en rango."""
    while True:
        try:
            valor = tipo(input(mensaje).strip().replace(",", "."))
        except ValueError:
            print("Introduce un número válido.")
            continue
        if minimo is not None and valor < minimo:
            print(f"El valor debe ser como mínimo {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"El valor debe ser como máximo {maximo}.")
        else:
            return valor


def leer_texto(mensaje):
    """Pide un texto no vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El campo no puede estar vacío.")


def leer_lista_numeros(mensaje):
    """Pide números separados por espacios o comas y devuelve una lista de floats."""
    while True:
        partes = input(mensaje).replace(",", " ").split()
        try:
            numeros = [float(p) for p in partes]
        except ValueError:
            print("Solo se admiten números separados por espacios.")
            continue
        if numeros:
            return numeros
        print("Introduce al menos un número.")


def mostrar_menu_principal():
    """Imprime el menú principal."""
    print("MI ASISTENTE PERSONAL")
    print("1. Gestión de compras")
    print("2. Gestión económica")
    print("3. Conversores")
    print("4. Agenda de contactos")
    print("5. Gestión de productos")
    print("6. Utilidades matemáticas")
    print("7. Análisis de información")
    print("8. Salir")
