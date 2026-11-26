#creo el diccionarios de productos

productos = {}

while True:
    nombre = input("Ingresá el nombre del producto (o 'fin' para terminar): ").strip().title()
    #Si escribimos 'fin', salimos
    if nombre.lower() == "fin":
        print("\n*Carga finalizada*")
        break
        
    #Si no pusimos 'fin', pedimos el precio
    precio = float(input(f"Ingresá el precio de '{nombre}': $").replace(".", "")) #replace hace que no importe si el usuario pone punto,lo quita(.) antes de convertir el texto en núm
    
    #Guardamos en el diccionario
    productos[nombre] = precio
    
    #Mostramos el estado actual
    print("\n--- Estado actual de productos ---")
    for prod, valor in productos.items():
        print(f"• {prod}: ${valor:,.0f}".replace(",", ".")) #reemplaza las comas por puntos, muestra el precio con puntos 
    print("---------------------------------")



