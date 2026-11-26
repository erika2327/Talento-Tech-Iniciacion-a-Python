# Programa que pidas datos, que no esten en blanco, la edad y mostrar en terminal
nombre = input("ingrese su nombre: ")
apellido = input("ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
correo_electronico = input("Ingrese su e-mail: ")

# Compruebo que el nombre, apellido y correo no queden en blanco y sea mayor a 18 años
if nombre != "" and apellido != ""and correo_electronico != "" and edad >=18:
    print(nombre)
    print(apellido)
    print(edad)
    print(correo_electronico)
else:
    print("ERROR!")
    
    