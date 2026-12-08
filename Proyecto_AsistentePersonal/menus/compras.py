from funciones import entrada, compras as compras_funciones
from .common import pedir_opcion


def menu():
    op = pedir_opcion("COMPRAS", ["Precio con descuento e IVA", "Total de varios artículos"])
    if op == 1:
        precio = entrada.leer_numero("Precio: ", float, 0)
        descuento = entrada.leer_numero("Descuento % (0-100): ", float, 0, 100)
        iva = entrada.leer_numero("IVA % (ej. 21): ", float, 0, 100)
        base, importe, total = compras_funciones.calcular_precio(precio, descuento, iva)
        print(f"Base: {base} € | IVA: {importe} € | TOTAL: {total} €")
    elif op == 2:
        precios = entrada.leer_lista_numeros("Precios separados por espacios: ")
        descuento = entrada.leer_numero("Descuento % (0-100): ", float, 0, 100)
        base, importe, total = compras_funciones.total_compra(
            *precios, descuento=descuento
        )
        print(f"Base: {base} € | IVA 21%: {importe} € | TOTAL: {total} €")
