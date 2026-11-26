# creamos la lista
clientes = ["ana", "juan", "", "marta"]

# recorrer la lista y mostrar cada cliente con su posición.
#for i in range(len(clientes)):
   # print("Cliente:", i + 1, clientes[i].capitalize())

# Si el nombre esta vacio...
  #  if clientes[i] == "":
 #      print("[ALERTA] Nombre no valido")

for i in range(len(clientes)):
    if clientes[i].strip() == "":
        print("Cliente:", i + 1, "[ALERTA] Nombre no válido")
        continue

    print("Cliente:", i + 1, clientes[i].capitalize())