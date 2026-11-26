from colorama import init, Fore, Back
import json
# autoseret=True hace que el color se apague solo al terminar cada print
init(autoreset=True)

def cargar_productos():
    try:
        with open("datos.json", "r") as archivo:
            productos = json.load(archivo)

    except FileNotFoundError:
        productos = []
        with open("datos.json", "w") as archivo:
            json.dump(productos, archivo)

    return productos

def guardar_productos(productos):
    try:
        with open("datos.json", "w") as archivo:
            json.dump(productos, archivo)

    except OSError:
        print(Fore.RED + "Error al guardar los productos.")

def agregar(productos):
    nombre = input("\nIngrese producto a agregar: ").strip()
    if nombre:
        cantidad = input("Cantidad: ").strip()
        productos.append([nombre, cantidad])
        guardar_productos(productos)
        print(Fore.GREEN + f"\n**Producto agregado con éxito**\n")
    else:
        print(Fore.RED + "\n[ERROR] El nombre no puede estar vacío.\n")
        
def buscar(productos):
   buscado = input("\nIngrese producto a buscar: ").strip().lower()
   encontrado = False
   for prod in productos:
        if prod[0].lower() == buscado:
            print(Fore.GREEN + f"En Stock - Producto: {prod[0]} | Cantidad: {prod[1]}\n")
            encontrado = True
            break
   if not encontrado:
    print(Fore.MAGENTA + "Sin Stock\n")

def eliminar(productos):
    elim_producto = input("\nProducto a eliminar: ").strip().lower()
    for prod in productos:
        if prod[0].lower() == elim_producto:
            productos.remove(prod)
            guardar_productos(productos)
            print(Fore.GREEN + "\nProducto eliminado\n")
            return
    print(Fore.RED + "\nEse producto no está en la lista\n")
    
def listar(productos):
        if productos:
            print(Fore.GREEN + "\n--- Productos en Stock ---")
            for prod in productos:
               print(f"- {prod[0]} (Cantidad: {prod[1]})")
            print()
        else:
            print(Fore.MAGENTA + "\nLa lista está vacía\n") 
            

productos = cargar_productos()

    
while True:
    opciones = input(
        "\n\033[35m******** MENU ********\033[0m\n\n"
        "A - Agregar\nB - Buscar\nE - Eliminar\nL - Listar\nS - Salir\n------------\n"
    ).strip().upper()

    match opciones:
        case "A":
           agregar(productos)

        case "B":
            buscar(productos)

        case "E":
            eliminar(productos)
        
        case "L":
            listar(productos)
        case "S":
            print(Fore.YELLOW +"\n--- Programa finalizado ---\n")
            break

        case _:
            print(Fore.RED + "\nOpción no válida. Elegí A, B, E, L o S.\n")
