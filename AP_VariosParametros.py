"""Varios parámetros, opcionales, *args/**kwargs y varios resultados."""
def precio_final(precio, descuento=0, iva=21):      
    base = precio * (1 - descuento / 100)
    return round(base * (1 + iva / 100), 2)
def sumar_todo(*numeros):                           
    return sum(numeros)
def ficha(**datos):                              
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")
def division(a, b):                                
    return a // b, a % b
if __name__ == "__main__":
    print(precio_final(100), precio_final(100, 10), precio_final(100, iva=10))
    print(sumar_todo(1, 2, 3, 4))
    ficha(nombre="Ana", edad=20)
    cociente, resto = division(17, 5)
    print(cociente, resto)
