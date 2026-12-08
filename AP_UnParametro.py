"""Funciones con un parámetro."""
def calcular_iva(precio):
    return precio * 0.21

def es_par(numero):
    return numero % 2 == 0

if __name__ == "__main__":
    print("IVA de 100 €:", calcular_iva(100))
    print("¿7 es par?", es_par(7))
