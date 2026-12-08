from funciones import entrada, economia as economia_funciones
from .common import pedir_opcion


def menu():
    op = pedir_opcion("ECONOMÍA", ["Presupuesto y gastos", "Repartir cuenta"])
    if op == 1:
        presupuesto = entrada.leer_numero("Presupuesto: ", float, 0.01)
        gastos = entrada.leer_lista_numeros("Gastos separados por espacios: ")
        total, resto, porcentaje = economia_funciones.analizar_presupuesto(
            presupuesto, *gastos
        )
        print(f"Gastado: {total} € ({porcentaje}%) | Restante: {resto} €")
        if resto < 0:
            print("Te has pasado del presupuesto.")
    elif op == 2:
        total = entrada.leer_numero("Total de la cuenta: ", float, 0)
        personas = entrada.leer_numero("Número de personas: ", int, 1)
        propina = entrada.leer_numero("Propina % (0 si no hay): ", float, 0, 100)
        con_propina, por_persona = economia_funciones.repartir_cuenta(
            total, personas, propina
        )
        print(f"Total con propina: {con_propina} € | Cada persona paga: {por_persona} €")
