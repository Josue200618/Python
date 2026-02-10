# Ejercicio 14 
print("Factura electronica")
total = 0 

for i in range(1,5):
    precio= float(input("Ingresa el valor del producto: "))
    cantidad= int(input ("Ingresa la cantidad de la compra: "))

    total +=(precio * cantidad)
iva = (total * 0.19)
totpag =(total + iva)

print ("Subtotal: ", total)
print ("IVA a pagar: ", iva)
print ("Total a pagar: ", totpag)