# Creo la lista vacía 
clientes = []

print("\n**** Ingresa el nombre del cliente o 'fin' para salir **** \n")

while True:
    nombre = input("Nombre del cliente: ").strip()

    if nombre == "":
        print("Advertencia: El nombre no puede quedar vacío.")
        continue
    elif nombre.lower() == "fin":
        break
    else:
        clientes.append(nombre.title())
        
        #Opcion con match:
  # match nombre.lower():
      # case "":
         # print("Advertencia: El espacio no puede quedar vacío.")
      # case "fin":
           #break
     # case _:
           # clientes.append(nombre.title())

clientes.sort()

print("\nLista de clientes en orden alfabetico:")

for cliente in clientes:
    print(f"{cliente}")
