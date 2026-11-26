#registrar y calcular información financiera básica

#creo el contador y acumulador
mes = 1
total_ingresos = 0.0

#pido el dato y valido si es positivo
while mes <= 6:
    ingreso = float(input(f"Ingrese el ingreso del mes {mes}: "))

    if ingreso < 0:
        print("El valor no es válido. Ingrese un número positivo.")
    else:
        total_ingresos += ingreso
        mes += 1

promedio = total_ingresos/6

# Lista de ingresos mensuales (en pesos)
ingresos = [45000, 52000, 61000, 48000, 53000, 47000]

# Inicializamos índice, acumulador y contador
indice = 0
total = 0
cantidad = 0

# Recorremos la lista con un bucle while
while indice < len(ingresos):
    ingreso_actual = ingresos[indice]
    print(f"Ingreso del mes {indice + 1}: ${ingreso_actual}")

    total += ingreso_actual  # Acumulamos
    cantidad += 1            # Contamos
    indice += 1              # Avanzamos al siguiente elemento

# Mostramos resultados
print("\n-------------- Resumen -------------")
print(f"El total acumulado de los 6 meses es: ${total_ingresos:.2f}") #:2f indica a Python que muestre el valor formateado como número 
                                                                      #flotante con solo 2 decimales.
print(f"El promedio mensual es: ${promedio:.2f}")
