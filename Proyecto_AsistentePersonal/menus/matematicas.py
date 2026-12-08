from funciones import entrada, matematicas as matematicas_funciones
from .common import pedir_opcion


def menu():
    op = pedir_opcion("MATEMÁTICAS", ["Factorial", "Fibonacci", "MCD"])
    if op == 1:
        numero = entrada.leer_numero("n (0-900): ", int, 0, 900)
        print(f"{numero}! = {matematicas_funciones.factorial(numero)}")
    elif op == 2:
        cantidad = entrada.leer_numero("¿Cuántos términos? (1-90): ", int, 1, 90)
        print([
            matematicas_funciones.fibonacci(i)
            for i in range(cantidad)
        ])
    elif op == 3:
        primero = entrada.leer_numero("Primer entero: ", int)
        segundo = entrada.leer_numero("Segundo entero: ", int)
        print(
            f"MCD({primero}, {segundo}) = "
            f"{matematicas_funciones.mcd(primero, segundo)}"
        )
