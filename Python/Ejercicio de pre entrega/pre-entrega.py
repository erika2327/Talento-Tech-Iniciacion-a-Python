productos = ["pantalon", "falda"]

while True:
    opciones = input(
        "\n\033[35m******** MENU ********\033[0m\n\n"
        "A - Agregar\nB - Buscar\nR - Remover\nL - Listar\nS - Salir\n------------\n"
    ).strip().upper()

    match opciones:
        case "A":
            agregar = input("\nIngrese producto a agregar: ").strip().title()
            if agregar:
                productos.append(agregar)
                print("\nProducto agregado\n")
            else:
                print("\nNo ingresaste ningún producto\n")

        case "B":
            buscar = input("\nIngrese producto a buscar: ").strip().lower()
            if buscar in [producto.lower() for producto in productos]:
                print("En Stock\n")
            else:
                print("Sin Stock\n")

        case "R":
            remover = input("\nProducto a remover: ").strip().lower()
            for producto in productos:
                if producto.lower() == remover:
                    productos.remove(producto)
                    print("\nProducto eliminado\n")
                    break
            else:
                print("\nEse producto no está en la lista\n")

        case "L":
            #Opcion mas limpia, muestra en forma de lista real
            if productos:                        
                print("\n--- Productos en Stock ---")
                for producto in productos:
                    print(f"- {producto}")
                print()
            else:
                print("\nLa lista está vacía\n")

        case "S":
            print("\nPrograma finalizado\n")
            break

        case _:
            print("\nOpción no válida. Elegí A, B, R, L o S.\n")
