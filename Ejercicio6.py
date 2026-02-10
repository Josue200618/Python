# Ejercicio 6
valor = float(input("Ingresa el valor de la compra: "))
iva = float(0.19)
descuento = float(0.90)

desc = (valor*descuento)
siva = (descuento*iva)

total = (desc+siva)

print ("El valor de la compra con descuento seria ", desc)
print ("El valor a pagar del IVA es: ", siva)
print ("El valor total de la compra seria: ", total)
