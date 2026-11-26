#pedimos datos a los clientes 
apellido = input("Ingresa tu apellido: ").strip().title()
print(apellido)#Formateamos nombre 
nombre = input("Ingresa tu nombre: ").strip().title()
print(nombre)#Formateamos apellido

#Formateamos nombre y apellido
#apellido = apellido.title()
#nombre = nombre.title()

correo = input("Ingresa tu e-mail: ").strip()

#validar correo: eliminar espacios y asegurarnos de que tenga solo una “@”
if correo.count("@") != 1 or " " in correo:
    print('Correo invalido. Debe contener un solo @ y sin espacios.')
else:
    print('Correo valido.')
    
edad = int(input("Ingresa tu edad: "))


#clasificacion por edad
if edad <15:
    rango = 'Niño/a' 
elif edad <=18: #(edad >= 15 and edad <= 18)/ (15 <= edad <=18:)
    rango = 'Adolescente'
else:
    rango = 'Adulto/a'
    
# Mostramos resultados
    print("\n--- Datos del cliente ---")
    print(f"Apellido: {apellido}")
    print(f"Nombre: {nombre}")
    print(f"Correo: {correo}")
    print(f"Rango etario: {rango}")
    






