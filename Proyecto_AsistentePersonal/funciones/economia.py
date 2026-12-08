"""Funciones de gestión económica."""


def analizar_presupuesto(presupuesto, *gastos):
    """Devuelve (total gastado, dinero restante, porcentaje gastado)."""
    total = sum(gastos)
    porcentaje = total / presupuesto * 100 if presupuesto > 0 else 0
    return round(total, 2), round(presupuesto - total, 2), round(porcentaje, 1)


def repartir_cuenta(total, personas, propina=0):
    """Devuelve (total con propina, cantidad por persona)."""
    total_final = total * (1 + propina / 100)
    return round(total_final, 2), round(total_final / personas, 2)
