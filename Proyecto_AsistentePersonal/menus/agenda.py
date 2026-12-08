from funciones import agenda as agenda_funciones, entrada
from .common import pedir_opcion


def mostrar_contactos(lista):
    if not lista:
        print("  (sin resultados)")
    for contacto in lista:
        print(
            f"  {contacto['nombre']:<15} "
            f"{contacto['telefono']:<12} {contacto['email']}"
        )


def menu(agenda):
    op = pedir_opcion("AGENDA", ["Añadir contacto", "Buscar", "Ordenar y listar"])
    if op == 1:
        nombre = entrada.leer_texto("Nombre: ")
        telefono = entrada.leer_texto("Teléfono: ")
        email = input("Email (opcional): ").strip()
        agregado = agenda_funciones.anadir_contacto(
            agenda, nombre, telefono, email
        )
        print(
            "Contacto añadido."
            if agregado
            else "Ya existe un contacto con ese nombre."
        )
    elif op == 2:
        texto = entrada.leer_texto("Buscar: ")
        mostrar_contactos(agenda_funciones.buscar_contactos(agenda, texto))
    elif op == 3:
        campo = (
            "nombre"
            if entrada.leer_numero(
                "1=por nombre, 2=por teléfono: ", int, 1, 2
            ) == 1
            else "telefono"
        )
        descendente = entrada.leer_numero(
            "1=ascendente, 2=descendente: ", int, 1, 2
        ) == 2
        mostrar_contactos(
            agenda_funciones.ordenar_contactos(agenda, campo, descendente)
        )
