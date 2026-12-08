"""Funciones con listas y diccionarios."""
def media(lista):
    return sum(lista) / len(lista) if lista else 0

def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo

def buscar_contacto(agenda, nombre):
    return agenda.get(nombre, "No encontrado")

if __name__ == "__main__":
    print(media([4, 8, 6]))
    print(contar_palabras("hola mundo hola"))
    print(buscar_contacto({"Ana": "600111222"}, "Ana"))
