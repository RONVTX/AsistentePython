"""Funciones de gestión de contactos."""


def anadir_contacto(agenda, nombre, telefono, email=""):
    """Añade un contacto. Devuelve False si el nombre ya existe."""
    if any(c["nombre"].lower() == nombre.lower() for c in agenda):
        return False
    agenda.append({"nombre": nombre, "telefono": telefono, "email": email})
    return True


def buscar_contactos(agenda, texto):
    """Busca por coincidencia parcial en nombre o teléfono."""
    texto = texto.lower()
    return [
        c for c in agenda
        if texto in c["nombre"].lower() or texto in c["telefono"]
    ]


def ordenar_contactos(agenda, campo="nombre", descendente=False):
    """Ordena por el campo indicado usando una lambda como clave."""
    return sorted(
        agenda,
        key=lambda c: c[campo].lower(),
        reverse=descendente,
    )
