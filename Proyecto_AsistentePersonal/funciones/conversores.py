"""Funciones de conversión y tablas de lambdas."""

TEMPERATURAS = {
    1: ("Celsius -> Fahrenheit", lambda c: c * 9 / 5 + 32),
    2: ("Fahrenheit -> Celsius", lambda f: (f - 32) * 5 / 9),
    3: ("Celsius -> Kelvin", lambda c: c + 273.15),
    4: ("Kelvin -> Celsius", lambda k: k - 273.15),
}

DISTANCIAS = {
    1: ("Kilómetros -> Millas", lambda km: km * 0.621371),
    2: ("Millas -> Kilómetros", lambda mi: mi / 0.621371),
    3: ("Metros -> Pies", lambda m: m * 3.28084),
    4: ("Pies -> Metros", lambda p: p / 3.28084),
}


def convertir(valor, conversion):
    """Aplica una lambda de conversión."""
    return round(conversion(valor), 2)


def segundos_a_hms(segundos):
    """Devuelve (horas, minutos, segundos)."""
    horas, resto = divmod(int(segundos), 3600)
    minutos, segs = divmod(resto, 60)
    return horas, minutos, segs


def hms_a_segundos(horas=0, minutos=0, segundos=0):
    """Convierte horas, minutos y segundos a segundos."""
    return horas * 3600 + minutos * 60 + segundos
