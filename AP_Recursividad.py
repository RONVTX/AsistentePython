"""Funciones recursivas."""
def factorial(n):
    if n <= 1:          
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n < 2:             
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def mcd(a, b):
    if b == 0:               
        return abs(a)
    return mcd(b, a % b)

if __name__ == "__main__":
    print(factorial(5), fibonacci(10), mcd(48, 18))
