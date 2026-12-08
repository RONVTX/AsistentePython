"""Funciones de análisis de información."""


def estadisticas(lista):
    """Devuelve (mínimo, máximo, media, mediana)."""
    ordenada = sorted(lista)
    n = len(ordenada)
    media = sum(ordenada) / n
    mitad = n // 2
    mediana = ordenada[mitad] if n % 2 else (
        ordenada[mitad - 1] + ordenada[mitad]
    ) / 2
    return ordenada[0], ordenada[-1], round(media, 2), mediana


def filtrar_lista(lista, condicion):
    """Filtra una lista con una función-condición."""
    return list(filter(condicion, lista))


FILTROS = {
    1: ("Pares", lambda x: x % 2 == 0),
    2: ("Impares", lambda x: x % 2 != 0),
    3: ("Positivos", lambda x: x > 0),
}
