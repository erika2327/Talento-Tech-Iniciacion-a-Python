#Solicitar y almacenar los datos de los clientes
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su  apellido: ")
edad = input ("Ingrese su edad: ")
correo_electronico = input("Ingrese su email: ")

#muestra de manera organizada en forma de tarjeta de presentacion
print("\n========================================")
print("        TARJETA DE PRESENTACION        ")
print("========================================")
print(f"Nombre completo : {nombre} {apellido}")
print(f"Edad            : {edad} años")
print(f"Email           : {correo_electronico}")
print("========================================")