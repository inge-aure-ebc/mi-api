# Menú de productos de una tienda (sesión 13).
# Las opciones 1, 4 y 5 ya funcionan. Completa la 2 y la 3.
productos = []
opcion = ""

while opcion != "5":
    print("1. Agregar  2. Editar  3. Eliminar  4. Consultar  5. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        productos.append(input("Nombre del producto: "))

    elif opcion == "2":
        # Pide el nombre actual. Si está en la lista, pide el nombre nuevo y cámbialo.
        print("Falta completar esta opción")

    elif opcion == "3":
        # Pide el nombre. Si está en la lista, elimínalo; si no, avisa que no existe.
        print("Falta completar esta opción")

    elif opcion == "4":
        for producto in productos:
            print("-", producto)
