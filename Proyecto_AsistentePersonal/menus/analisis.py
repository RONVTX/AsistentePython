from funciones import analisis as analisis_funciones, entrada
from .common import pedir_opcion


def menu():
    op = pedir_opcion("ANÁLISIS", ["Estadísticas", "Filtrar lista"])
    if op == 0:
        return
    datos = entrada.leer_lista_numeros("Números separados por espacios: ")
    if op == 1:
        minimo, maximo, media, mediana = analisis_funciones.estadisticas(datos)
        print(
            f"Mín: {minimo} | Máx: {maximo} "
            f"| Media: {media} | Mediana: {mediana}"
        )
    else:
        for clave, (nombre, _) in analisis_funciones.FILTROS.items():
            print(f"  {clave}. {nombre}")
        print(
            f"  {len(analisis_funciones.FILTROS) + 1}. "
            "Mayores que un umbral"
        )
        eleccion = entrada.leer_numero(
            "Filtro: ",
            int,
            1,
            len(analisis_funciones.FILTROS) + 1,
        )
        if eleccion in analisis_funciones.FILTROS:
            condicion = analisis_funciones.FILTROS[eleccion][1]
        else:
            umbral = entrada.leer_numero("Umbral: ")
            condicion = lambda valor: valor > umbral
        print(
            "Resultado:",
            analisis_funciones.filtrar_lista(datos, condicion),
        )
