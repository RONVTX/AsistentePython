"""Funciones matemáticas."""


def factorial(n):
    """Calcula el factorial de forma recursiva."""
    if n < 0:
        raise ValueError("El factorial no existe para negativos.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n, memo=None):
    """Calcula el término n de Fibonacci con memoria."""
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


def mcd(a, b):
    """Calcula el máximo común divisor mediante recursividad."""
    if b == 0:
        return abs(a)
    return mcd(b, a % b)
