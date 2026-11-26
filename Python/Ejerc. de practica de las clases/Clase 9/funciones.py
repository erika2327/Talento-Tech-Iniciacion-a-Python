productos = ["papas"]
#creo las funciones
def agregar():
    #En el caso de querer agregar varios productos de una sola vez, usando (,) y se convierte en una lista
     #nuevos = input("\nProductos a agregar, separados por comas:\n")
     #productos_nuevos = [producto.strip().lower() for producto in nuevos.split(",")]
     #for producto in productos_nuevos:
         #if producto:  # evita agregar elementos vacíos
             #productos.append(producto)
    producto = input("\nProducto a agregar:\n").lower()      #este caso los agrega uno por vez
    productos.append(producto)

def listar():
    for prod in productos:
        print(prod)

def eliminar():
    prod_eliminar = input("\nProducto a eliminar:\n").lower()
    if prod_eliminar in productos:
        productos.remove(prod_eliminar)
        print(f"\n{prod_eliminar} se ah removido con exito\n")
    else:
        print(f"\n{prod_eliminar} no está en la lista\n")    
    
#el menu de opciones 

while True:
    opciones = input ("A - Agregar\nL - Listar\nE - Eliminar\nS - Salir\n").upper()

    match opciones:
        case "A":
            agregar()
        case "L":
            listar()
        case "E":
            eliminar()
        case "S":
             print("Ah salido")
             break 
       
            
