#Solicitud de nombre
nombre = ""  #variable vacía para almacenar el nombre

#Usamos un bucle while para seguir pidiendo un nombre hasta que
# el usuario ingrese algo válido
while nombre == "":
    nombre = input("Ingresá tu nombre: ").strip()

 # Solicitamos al usuario que ingrese su nombre. y eliminamos 
 # espacios al principio y al final
    if nombre == "":   # Verificamos si el nombre está vacío
        print("El nombre no puede estar vacío. Por favor vuelve a intentar.")
        
# Si el bucle termina, mostramos un mensaje con el nombre ingresado
print(f"¡Hola {nombre}! Gracias por ingresar tu nombre")