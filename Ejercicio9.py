# Ejercicio 9
sueldo_base = float(input("¿Cual es su sueldo base?: "))
venta_1 = float(input("Ingresa el valor de la primera venta: "))
venta_2 = float(input("Ingresa el valor de la segunda venta: "))
venta_3 = float(input("Ingresa el valor de la tercera venta: "))

sumven=((venta_1 + venta_2 + venta_3) * 0.10)
total= (sueldo_base  +sumven)

print("En el mes recibira: ", total)
