from funciones import entrada
from menus import agenda as menu_agenda
from menus import analisis, compras, conversores
from menus import economia, matematicas
from menus import productos as menu_productos

def main():
    agenda = [{"nombre": "Ana", "telefono": "600111222", "email": "ana@mail.com"},
              {"nombre": "Luis", "telefono": "600333444", "email": ""}]
    productos = {"P001": {"nombre": "Teclado", "precio": 25.0, "stock": 10}}
    while True:
        entrada.mostrar_menu_principal()
        opcion = entrada.leer_numero("Elige una opción: ", int, 1, 8)
        if opcion == 8:
            print("Adios")
            break
        if opcion == 1:
            compras.menu()
        elif opcion == 2:
            economia.menu()
        elif opcion == 3:
            conversores.menu()
        elif opcion == 4:
            menu_agenda.menu(agenda)
        elif opcion == 5:
            menu_productos.menu(productos)
        elif opcion == 6:
            matematicas.menu()
        elif opcion == 7:
            analisis.menu()


if __name__ == "__main__":
    main()
