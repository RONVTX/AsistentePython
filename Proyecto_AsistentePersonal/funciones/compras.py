"""Funciones de gestión de compras."""


def calcular_precio(precio, descuento=0, iva=21):
    """Devuelve (base con descuento, importe del IVA, total)."""
    base = precio * (1 - descuento / 100)
    importe_iva = base * iva / 100
    return round(base, 2), round(importe_iva, 2), round(base + importe_iva, 2)


def total_compra(*precios, **opciones):
    """Acepta precios sueltos y las opciones descuento e iva."""
    return calcular_precio(
        sum(precios),
        opciones.get("descuento", 0),
        opciones.get("iva", 21),
    )
