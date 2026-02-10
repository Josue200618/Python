# Ejercicio 20 
precio = float(input("Ingresa el precio del producto: "))
cantidad = float (input("ingresa la cantidad a comprar: "))
descuento = float (input("Ingresa el descuento "))

subtotal = (precio * cantidad)
descuento = (subtotal * (descuento / 100)) 
subdescuento = (subtotal - descuento)

iva = (subdescuento * 0.19)
total = (subdescuento + iva)

print ("Subtotal es de: ", subtotal)
print ("Descuento equivale a:  ", descuento)
print ("IVA es de: ", iva)
print ("total: ", total)
