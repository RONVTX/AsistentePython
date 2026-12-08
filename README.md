# Mi Asistente Personal (UD02 - Funciones en Python)

Proyecto de consola para practicar funciones de Python. Incluye un asistente
con opciones de compras, economía, conversión de unidades, contactos,
productos, matemáticas y análisis de listas. También contiene ejercicios
independientes sobre distintos tipos de funciones.

## Ejecución

Abre una terminal en la carpeta del proyecto y ejecuta:

```text
cd Proyecto_AsistentePersonal
python main.py
```

No se necesitan paquetes externos.

## Uso del asistente

El programa muestra un menú principal y permite volver a él desde cada
submenú:

1. **Gestión de compras:** calcula el precio con descuento e IVA o suma varios
   precios para calcular el total.
2. **Gestión económica:** calcula gastos y saldo de un presupuesto, o reparte
   una cuenta incluyendo propina.
3. **Conversores:** convierte temperaturas, distancias y segundos a horas,
   minutos y segundos.
4. **Agenda de contactos:** añade contactos, busca por nombre o teléfono y
   muestra contactos ordenados.
5. **Gestión de productos:** registra productos, los busca y permite consultar
   o modificar el stock.
6. **Utilidades matemáticas:** calcula factorial, términos de Fibonacci y el
   máximo común divisor (MCD).
7. **Análisis de información:** calcula estadísticas de una lista o la filtra
   por una condición.
8. **Salir:** termina el programa.

La agenda y los productos de ejemplo se crean al iniciar `main.py` y se
mantienen en memoria durante esa ejecución. No se guardan en archivos, por lo
que los cambios se pierden al cerrar el programa.

## Organización del proyecto

### Programa principal

- `Proyecto_AsistentePersonal/main.py`: crea los datos iniciales, presenta el
  menú principal y dirige cada opción al submenú correspondiente.

### Lógica reutilizable: `funciones/`

Estos módulos contienen operaciones que se pueden llamar desde los menús o
reutilizar desde otros programas:

- `funciones/entrada.py`: lectura y validación de números, textos y listas de
  números; también muestra el menú principal.
- `funciones/compras.py`:
  - `calcular_precio(precio, descuento=0, iva=21)` devuelve la base con
    descuento, el importe del IVA y el total.
  - `total_compra(*precios, **opciones)` suma precios y acepta las opciones
    `descuento` e `iva`.
- `funciones/economia.py`:
  - `analizar_presupuesto(presupuesto, *gastos)` devuelve el gasto total, el
    saldo restante y el porcentaje gastado.
  - `repartir_cuenta(total, personas, propina=0)` devuelve el total con
    propina y la cantidad por persona.
- `funciones/conversores.py`: contiene las tablas de conversión
  `TEMPERATURAS` y `DISTANCIAS`, y las funciones `convertir`,
  `segundos_a_hms` y `hms_a_segundos`.
- `funciones/agenda.py`: permite añadir contactos, buscar coincidencias por
  nombre o teléfono y ordenar por nombre o teléfono. La estructura de los
  contactos y ejemplos de uso están en la sección [Módulo de agenda](#módulo-de-agenda).
- `funciones/productos.py`:
  - `registrar_producto(...)` registra un producto si el código no existe.
  - `buscar_productos(productos, texto)` busca por nombre o código.
  - `modificar_stock(productos, codigo, cantidad)` ajusta el stock y no permite
    que quede en negativo.
- `funciones/matematicas.py`: contiene `factorial`, `fibonacci` y `mcd`,
  implementadas mediante recursividad; Fibonacci usa memoria para reutilizar
  resultados calculados.
- `funciones/analisis.py`: `estadisticas(lista)` devuelve mínimo, máximo,
  media y mediana; `filtrar_lista(lista, condicion)` aplica una condición.
  `FILTROS` contiene ejemplos de filtros definidos con lambdas.
- `funciones/__init__.py`: identifica `funciones` como un paquete de Python.

### Interacción por consola: `menus/`

Cada módulo de esta carpeta implementa el submenú de una sección y utiliza la
lógica correspondiente de `funciones/`:

- `menus/compras.py`
- `menus/economia.py`
- `menus/conversores.py`
- `menus/agenda.py`
- `menus/productos.py`
- `menus/matematicas.py`
- `menus/analisis.py`
- `menus/common.py`: contiene la función compartida para mostrar un submenú y
  leer la opción elegida.
- `menus/__init__.py`: identifica `menus` como un paquete de Python.

## Módulo de agenda

El módulo `Proyecto_AsistentePersonal/funciones/agenda.py` trabaja con una
lista de diccionarios. Cada contacto tiene las claves `nombre`, `telefono` y
`email`:

```python
contactos = [
    {"nombre": "Ana", "telefono": "600111222", "email": "ana@mail.com"}
]
```

Desde la carpeta `Proyecto_AsistentePersonal`, importa el módulo así:

```python
from funciones import agenda
```

### Añadir contactos

`anadir_contacto(agenda, nombre, telefono, email="")` añade el contacto a la
lista. No permite nombres repetidos, sin distinguir entre mayúsculas y
minúsculas. Devuelve `True` si lo añadió o `False` si ya existía:

```python
agregado = agenda.anadir_contacto(
    contactos, "Luis", "600333444", "luis@mail.com"
)
```

### Buscar contactos

`buscar_contactos(agenda, texto)` busca coincidencias parciales en el nombre o
el teléfono y devuelve una nueva lista con los resultados:

```python
resultados = agenda.buscar_contactos(contactos, "ana")
```

### Ordenar contactos

`ordenar_contactos(agenda, campo="nombre", descendente=False)` devuelve una
nueva lista ordenada por nombre o teléfono. No modifica la lista original:

```python
ordenados = agenda.ordenar_contactos(
    contactos, campo="nombre", descendente=True
)
```

## Ejercicios independientes

Los siguientes archivos de la raíz tienen ejemplos ejecutables propios. Se
puede ejecutar cualquiera con `python nombre_del_archivo.py`:

- `AP_SinParametros.py`: funciones que no reciben argumentos, como saludar y
  mostrar opciones.
- `AP_UnParametro.py`: funciones con un argumento, como calcular el IVA y
  comprobar si un número es par.
- `AP_VariosParametros.py`: parámetros opcionales, `*args`, `**kwargs` y
  funciones que devuelven varios resultados.
- `AP_Recursividad.py`: ejemplos recursivos de factorial, Fibonacci y MCD.
- `AP_ListasDiccionarios.py`: operaciones con listas y diccionarios, como
  calcular una media, contar palabras y buscar un contacto.
- `APLambda.py`: funciones lambda usadas directamente y con `filter`, `map` y
  `sorted`.
