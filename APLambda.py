"""Funciones lambda."""
cuadrado = lambda x: x ** 2
con_iva = lambda precio: round(precio * 1.21, 2)

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6]
    print(cuadrado(4), con_iva(100))
    print(list(filter(lambda n: n % 2 == 0, nums)))          
    print(list(map(lambda n: n * 10, nums)))                 
    personas = [("Luis", 30), ("Ana", 22)]
    print(sorted(personas, key=lambda p: p[1]))              
