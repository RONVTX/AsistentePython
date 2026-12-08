from funciones import conversores as conversores_funciones, entrada
from .common import pedir_opcion


def menu():
    op = pedir_opcion("CONVERSORES", ["Temperatura", "Tiempo", "Distancia"])
    if op in (1, 3):
        tabla = (
            conversores_funciones.TEMPERATURAS
            if op == 1
            else conversores_funciones.DISTANCIAS
        )
        for clave, (nombre, _) in tabla.items():
            print(f"  {clave}. {nombre}")
        eleccion = entrada.leer_numero("Conversión: ", int, 1, len(tabla))
        nombre, funcion = tabla[eleccion]
        valor = entrada.leer_numero("Valor: ")
        print(f"{nombre}: {conversores_funciones.convertir(valor, funcion)}")
    elif op == 2:
        segundos = entrada.leer_numero("Segundos: ", int, 0)
        horas, minutos, segs = conversores_funciones.segundos_a_hms(segundos)
        print(f"{segundos} s = {horas} h {minutos} min {segs} s")
