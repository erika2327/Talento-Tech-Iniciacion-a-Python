productos = [["naranja",300,"frutas"],["limon",230,"frutas"]]



while True:
    opcion_menu = input(
        "A - Agregar\n"
        "L - Listar\n"
        "S - Salir\n"
        "B - Borrar\n"
    ).upper()
    
    match opcion_menu:
        case "S":
            break
        
        case "A":
            producto_agregar = input("Producto a agregar: \n") #pera
            precio = float(input("Precio del producto: \n")) #100
            categoria = input("Categoria: \n")

            items = [producto_agregar,precio,categoria] # sublista
            
            productos.append(items)
            
            
        case "L":
            for producto in productos:
                print(f"Producto: {producto[0]} | Precio: {producto[1]} $ | Categoria: {producto[2]}")