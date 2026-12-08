"""Funciones de gestión de productos."""


def registrar_producto(productos, codigo, nombre, precio, stock=0):
    """Registra un producto nuevo. Devuelve False si el código ya existe."""
    if codigo in productos:
        return False
    productos[codigo] = {"nombre": nombre, "precio": precio, "stock": stock}
    return True


def buscar_productos(productos, texto):
    """Devuelve productos cuyo nombre o código contenga el texto."""
    texto = texto.lower()
    return [
        (codigo, datos) for codigo, datos in productos.items()
        if texto in datos["nombre"].lower() or texto in codigo.lower()
    ]


def modificar_stock(productos, codigo, cantidad):
    """Suma o resta existencias sin permitir stock negativo."""
    if codigo not in productos:
        return False, "El producto no existe."
    nuevo = productos[codigo]["stock"] + cantidad
    if nuevo < 0:
        return False, f"Stock insuficiente (hay {productos[codigo]['stock']})."
    productos[codigo]["stock"] = nuevo
    return True, f"Stock actualizado: {nuevo} unidades."
