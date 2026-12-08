from funciones import entrada, productos as productos_funciones
from .common import pedir_opcion


def menu(productos):
    op = pedir_opcion(
        "PRODUCTOS",
        ["Registrar", "Buscar", "Entrada/salida de stock", "Listar todo"],
    )
    if op == 1:
        codigo = entrada.leer_texto("Código: ").upper()
        nombre = entrada.leer_texto("Nombre: ")
        precio = entrada.leer_numero("Precio: ", float, 0)
        stock = entrada.leer_numero("Stock inicial: ", int, 0)
        registrado = productos_funciones.registrar_producto(
            productos, codigo, nombre, precio, stock
        )
        print(
            "Registrado."
            if registrado
            else "Ese código ya existe"
        )
    elif op == 2:
        texto = entrada.leer_texto("Buscar: ")
        for codigo, datos in productos_funciones.buscar_productos(productos, texto):
            print(
                f"  {codigo}: {datos['nombre']} - "
                f"{datos['precio']} € - stock {datos['stock']}"
            )
    elif op == 3:
        codigo = entrada.leer_texto("Código: ").upper()
        cantidad = entrada.leer_numero(
            "Cantidad (negativa = salida): ", int
        )
        _, mensaje = productos_funciones.modificar_stock(
            productos, codigo, cantidad
        )
        print(mensaje)
    elif op == 4:
        if not productos:
            print("(sin productos)")
        for codigo, datos in productos.items():
            print(
                f"  {codigo}: {datos['nombre']} - "
                f"{datos['precio']} € - stock {datos['stock']}"
            )
